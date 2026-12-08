#导入模块
import my_fun
import my_fun as mf
from my_fun import log_separator4
from my_fun import *  #只会导入这些功能:'log_separator1','log_separator3','PI'
#使用模块功能
print(my_fun.NAME)
my_fun.log_separator1()
mf.log_separator2()
log_separator3()
log_separator4()
print(PI)