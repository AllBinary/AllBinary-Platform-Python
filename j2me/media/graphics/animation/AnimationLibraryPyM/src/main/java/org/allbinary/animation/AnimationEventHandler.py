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
# package org.allbinary.animation

from __future__ import annotations

from java.lang.JavaRuntimeStatic import java_inherited_overloads
from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from java.lang.JavaRuntimeStatic import lazy_static
from org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class AnimationEventHandler(BasicEventHandler):
    eventHandler: AnimationEventHandler = None
    _lock = threading.RLock()
    

    def __init__(self) -> None:
        super().__init__()
    

    @staticmethod
    def getInstance() -> AnimationEventHandler:
        with AnimationEventHandler._lock:
            return AnimationEventHandler._getInstance_unlocked()

    @staticmethod
    def _getInstance_unlocked() -> AnimationEventHandler:
        return AnimationEventHandler.eventHandler


def _AnimationEventHandler_eventHandler() -> object:
    return AnimationEventHandler()

lazy_static(AnimationEventHandler, "eventHandler", _AnimationEventHandler_eventHandler)

