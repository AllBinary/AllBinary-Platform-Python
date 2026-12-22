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
# package org.allbinary.business.user.role

from __future__ import annotations

from java.lang.JavaRuntimeStatic import java_inherited_overloads
from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from java.lang.JavaRuntimeStatic import lazy_static
from org.allbinary.business.user.role.UserRole import UserRole


@java_inherited_overloads
class UserRoleB(UserRole):
    roleVector: BasicArrayList = None
    _lock = threading.RLock()
    

    def __init__(self, aBasicUserRole: BasicUserRole, aUserFactoryInterface: UserFactoryInterface) -> None:
        from org.allbinary.business.user.UserFactoryInterface import UserFactoryInterface
        super().__init__(aBasicUserRole, aUserFactoryInterface)
        UserRoleB.roleVector.add(self)
    

    # throws Exception
    @staticmethod
    def getRole(role: str) -> UserRole:
        with UserRoleB._lock:
            return UserRoleB._getRole_unlocked(role)

    @staticmethod
    def _getRole_unlocked(role: str) -> UserRole:
        from org.allbinary.business.user.role.UserRoleFactory import UserRoleFactory
        from org.allbinary.util.BasicArrayList import BasicArrayList
        from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        UserRoleFactory.getInstance()
        if not (StringValidationUtil.getInstance().isEmpty(role)):
            roleVector: BasicArrayList = UserRoleB.getAll()
            size: int = roleVector.size()
            for index in range(0, size):
                userRole: UserRole = roleVector.get(index)
                if java_compare_to(role, str(userRole)) == 0:
                    return userRole
        raise Exception("Unable to get role - Unknown Role = " + (role if role is not None else "null"))
    

    @staticmethod
    def getAll() -> BasicArrayList:
        from org.allbinary.business.user.role.UserRoleFactory import UserRoleFactory
        from org.allbinary.util.BasicArrayList import BasicArrayList
        UserRoleFactory.getInstance()
        return UserRoleB.roleVector
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.user.UserFactoryInterface import UserFactoryInterface
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil


def _UserRoleB_roleVector() -> object:
    from org.allbinary.util.BasicArrayList import BasicArrayList
    from org.allbinary.util.BasicArrayListD import BasicArrayListD
    return BasicArrayListD()

lazy_static(UserRoleB, "roleVector", _UserRoleB_roleVector)

