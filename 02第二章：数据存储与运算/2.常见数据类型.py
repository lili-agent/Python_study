# 1.通过type()语句来得到数据的类型
print(type("Hello"))
print(type(10))
print(type(3.14))
print(type(None))
print(type(True))
print(type(False))

# 变量本身是没有类型的,type(变量)输出的类型是变量中存储的数据的类型
num = 5.0
print(num)
print(type(num))

# 2.通过isinstance()检查数据是否属于指定的类型,返回是一个bool值,具体语法为:isinstance(数据,类型)
num2 = 3.14
print(num2)
print(isinstance(num2,int))
print(isinstance(num2,float))