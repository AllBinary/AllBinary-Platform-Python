"""Compile generated Python and verify imports with local Maven dependencies.

Usage: python build.py SourceDir OutputDir ImportCheck FailOnError [DependencySourceDir...]
"""

import importlib
import os
import py_compile
import sys
import traceback
import xml.etree.ElementTree as ElementTree
from pathlib import Path


PROJECT_ROOTS = (
    Path("G:/mnt/bc/mydev/workingpython"),
    Path("G:/mnt/bc/mydev/workpython"),
    Path("G:/mnt/bc/mydev/working_thirdpartypython"),
    Path("G:/mnt/bc/mydev/AllBinary-Platform-Integrationpython"),
)

# Hand written java.util runtime the generated Python imports (like J2SEForGoLibraryGoM for Go)
RUNTIME_SOURCE = Path("G:/mnt/bc/mydev/workpython/j2me/J2SEForPythonLibraryPyM/src/main/java")


def find_sources(source_dir):
    return sorted(path for path in source_dir.rglob("*.py") if "__pycache__" not in path.parts)


def module_name(source_dir, source):
    return ".".join(source.relative_to(source_dir).with_suffix("").parts)


def compile_sources(source_dir, output_dir, sources):
    failures = []
    for source in sources:
        compiled = output_dir / source.relative_to(source_dir).with_suffix(".pyc")
        try:
            py_compile.compile(str(source), cfile=str(compiled), doraise=True)
        except py_compile.PyCompileError as error:
            print(error.msg, file=sys.stderr)
            failures.append(f"compile {source}")
    return failures


def child_text(element, name):
    for child in element:
        if child.tag.rsplit("}", 1)[-1] == name:
            return (child.text or "").strip()
    return ""


def dependency_artifacts(pom):
    try:
        project = ElementTree.parse(pom).getroot()
    except (ElementTree.ParseError, OSError):
        return []
    artifacts = []
    for dependencies in project:
        if dependencies.tag.rsplit("}", 1)[-1] != "dependencies":
            continue
        for dependency in dependencies:
            if dependency.tag.rsplit("}", 1)[-1] != "dependency":
                continue
            artifact = child_text(dependency, "artifactId")
            scope = child_text(dependency, "scope")
            if artifact.endswith("Py") and scope != "test":
                artifacts.append(artifact)
    return artifacts


# Folders whose poms are never used: root.rglob("pom.xml") went through every target folder of the four roots and the
# filter dropped their poms afterwards, which took most of the build.
PRUNED_DIRECTORIES = ("target", "archetype-resources")


# The poms root.rglob("pom.xml") finds, in its order (Python 3.14 glob: a folder's pom.xml when the folder is found,
# folders taken from a stack), without going into the pruned folders. The order matters: the first pom of an artifactId
# wins (ImageHTMLJavaLibraryPy has a 1_1 and a 2_0 project).
def project_poms(root):
    if os.path.lexists(root / "pom.xml"):
        yield root / "pom.xml"
    stack = [root]
    while stack:
        path = stack.pop()
        try:
            with os.scandir(path) as scandir_it:
                entries = list(scandir_it)
        except OSError:
            continue
        for entry in entries:
            try:
                is_dir = entry.is_dir(follow_symlinks=False)
            except OSError:
                is_dir = False
            if not is_dir or entry.name in PRUNED_DIRECTORIES:
                continue
            directory = path / entry.name
            if os.path.lexists(directory / "pom.xml"):
                yield directory / "pom.xml"
            stack.append(directory)


def project_index():
    index = {}
    for root in PROJECT_ROOTS:
        if not root.is_dir():
            continue
        for pom in project_poms(root):
            if "target" in pom.parts or "archetype-resources" in pom.parts:
                continue
            try:
                project = ElementTree.parse(pom).getroot()
            except (ElementTree.ParseError, OSError):
                continue
            artifact = child_text(project, "artifactId")
            source = pom.parent / "src" / "main" / "java"
            if artifact and source.is_dir() and artifact not in index:
                index[artifact] = (pom, source)
    return index


def local_dependency_dirs(project_dir):
    index = project_index()
    result = []
    visited = set()

    def add_dependencies(pom):
        for artifact in dependency_artifacts(pom):
            if artifact in visited:
                continue
            visited.add(artifact)
            project = index.get(artifact)
            if project is None:
                continue
            dependency_pom, source = project
            result.append(source)
            add_dependencies(dependency_pom)

    add_dependencies(project_dir / "pom.xml")
    return result


def import_modules(source_dir, dependency_dirs, sources):
    sys.dont_write_bytecode = True
    paths = [source_dir] + dependency_dirs
    sys.path[0:0] = [str(path) for index, path in enumerate(paths) if path not in paths[:index]]
    failures = []
    for source in sources:
        name = module_name(source_dir, source)
        try:
            importlib.import_module(name)
        except Exception:
            print(f"{name}: {traceback.format_exc().strip().splitlines()[-1]}", file=sys.stderr)
            failures.append(f"import {name}")
    return failures


def main(arguments):
    if len(arguments) < 4:
        print(__doc__, file=sys.stderr)
        return 2
    source_dir = Path(arguments[0]).resolve()
    output_dir = Path(arguments[1]).resolve()
    import_check = arguments[2] == "true"
    fail_on_error = arguments[3] == "true"
    dependency_dirs = []
    for dependency in arguments[4:]:
        dependency_dir = Path(dependency).resolve()
        if dependency_dir.is_dir():
            dependency_dirs.append(dependency_dir)
        else:
            print(f"Warning: Python dependency source directory does not exist: {dependency_dir}", file=sys.stderr)
    dependency_dirs.extend(local_dependency_dirs(Path(__file__).resolve().parent))
    if RUNTIME_SOURCE.is_dir() and RUNTIME_SOURCE != source_dir:
        dependency_dirs.append(RUNTIME_SOURCE)

    sources = find_sources(source_dir)
    failures = compile_sources(source_dir, output_dir, sources)
    print(f"Python modules compiled: {len(sources) - len(failures)} of {len(sources)}")

    if import_check:
        import_failures = import_modules(source_dir, dependency_dirs, sources)
        print(f"Python modules imported: {len(sources) - len(import_failures)} of {len(sources)}")
        failures += import_failures

    if failures:
        print(f"Python build failures: {len(failures)}", file=sys.stderr)
        for failure in failures:
            print(f"  {failure}", file=sys.stderr)
        if fail_on_error:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
