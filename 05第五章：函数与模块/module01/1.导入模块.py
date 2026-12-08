"""
Python模块(module): 一个.py文件就是一个模块,模块是Python程序的基本组织单位。
                    在模块中可以定义变量、函数、类，以及可执行的代码。
Python模块分为自定义模块和内置模块，内置模块包括：
            math(数学运算)      random(随机数)
            os(操作系统)        sys(系统参数)
            datetime(日期时间)  time(时间访问)
            re(正则)            csv(csv文件操作)
Python项目分模块编写可以提高代码复用性、降低开发门槛、避免命名冲突
"""
"""
模块导入形式:
导入形式                          代码样例                            调用方式
import 模块名                  import random,os                   模块名.功能名      random.randint(10,100)
import 模块名 as 别名           mport random as rd                别名.功能名        rd.random(10,100)
from 模块名 import 功能名        om random import randint,choice     功能名          randint(10,100)
from 模块名 import 功能名 as 别名 from random import randint as rint  别名           rint(10,100)
from 模块名 import *           from random import *(这个是导入所有功能) 功能名         randint(10,100)              
"""
#导入模块(通常全都写在文件的开头)
import random #import random as rd
for i in range(10):
    print(random.randint(1,100)) # rd.randint(1,100)

#导入模块特定功能
from random import randint # from random import randint as rint
for i in range(10):
    print(randint(1,100)) # rint(1,100)