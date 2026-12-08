#-------------------------------函数作为参数---------------------------
"""
函数的参数类型:
    普通参数: 数字、布尔、字符串、列表、元组、集合、字典等
    特殊参数:函数
"""
#加
def add(x,y):
    return x+y
#减
def subtract(x,y):
    return x-y
#乘
def multiply(x,y):
    return x*y
# 除
def divide(x,y):
    return x/y

# 计算
def calc(x,y,oper):
    return oper(x,y) #oper()是函数

print(calc(10,20,add))
print(calc(10,20,subtract))
print(calc(10,20,multiply))
print(calc(10,20,divide))

#-------------------------------匿名函数(lambda表达式)------------------------------
"""
匿名函数指的是没有名称的函数,需要通过lambda表达式来声明函数,可以简化简单函数的编写(单行表达式).
#定义匿名函数:
lambda 参数列表 : 函数体
"""
#需求1: 打印一个分割线
# def out_line():
#     print("----------------------------")

out_line = lambda : print("------------------------")
out_line()

#需求2: 计算两个数之和
# def add(x,y):
#     return x + y

add = lambda x, y : x + y  #lambda函数不用return
print(add(111,222))

#需求3: 完成如下列表的排序操作,按照每一个元素的字符个数,从小到大排序:
data_list = ["C++", "C", "Python", "Jack", "Go", "JavaScript", "Rust"]
print(data_list)

data_list.sort(key=lambda item : len(item)) #匿名函数典型的应用场景,常作为高阶函数的参数
print(data_list)
data_list.sort(key=lambda item : len(item), reverse=True)#逆序排序
print(data_list)