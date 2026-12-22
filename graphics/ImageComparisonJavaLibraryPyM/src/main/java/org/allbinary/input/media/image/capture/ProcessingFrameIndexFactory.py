#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.input.media.image.capture

from __future__ import annotations

from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading


class ProcessingFrameIndexFactory:
    currentFrame: int = 0
    _lock = threading.RLock()
    

    def __init__(self) -> None:
        pass
    

    @staticmethod
    def next() -> int:
        with ProcessingFrameIndexFactory._lock:
            return ProcessingFrameIndexFactory._next_unlocked()

    @staticmethod
    def _next_unlocked() -> int:
        return (setattr(ProcessingFrameIndexFactory, "currentFrame", _jo0 + 1 if (_jo0 := ProcessingFrameIndexFactory.currentFrame) < 1073741823 else (_jo0 + 1 if _jo0 != 9223372036854775807 else -9223372036854775808)) or _jo0)


