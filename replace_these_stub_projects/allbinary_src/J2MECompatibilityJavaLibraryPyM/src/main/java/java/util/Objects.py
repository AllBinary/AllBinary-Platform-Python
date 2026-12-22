# Generated Code Do Not Modify
# package java.util

from __future__ import annotations

from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


#J2SE to J2ME compatibility
class Objects:
    

    @staticmethod
    def requireNonNull_j1(value: T) -> T:
        if value is None:
            raise AttributeError()
        else:
            return value
    

    @staticmethod
    def requireNonNull_j2(value: T, message: str) -> T:
        if value is None:
            raise AttributeError(message)
        else:
            return value

    @staticmethod
    def requireNonNull(*args):
        return getattr(Objects, "requireNonNull_j" + str(len(args)))(*args)


