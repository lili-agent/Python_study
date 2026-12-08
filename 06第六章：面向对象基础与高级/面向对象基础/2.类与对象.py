"""
类的定义语法:
#定义类:
class 类名:
    def __init__(self,参数列表):
        self.属性名 = 参数值
        self.属性名 = 参数值
#创建对象
对象名 = 类名(参数列表)
"""
"""
说明: 类名的命名规范,遵循大驼峰命名法,每个单词的首字母都是大写,单词之间没有分隔符,比如: UserInfo, UserAccount .
说明: __dict__是Python中用户自定义类实例的一个特殊属性,用于以字典形式存储对象的属性.
说明: __init__: 初始化方法,对象创建后自动调用,主要用于设置对象的初始状态(设置对象属性)
说明: self: 方法的第一个参数,表示当前创建的实例对象
"""
# #定义类  ---> 不推荐动态的为对象添加属性
# class Car:
#     pass
# #创建对象
# c1 = Car()
# #动态的为对象添加属性
# c1.color = "red"
# c1.brand = "BMW"
# c1.name = "X5"
# c1.price = 400000
#
# print(c1)
# print(c1.color)
# print(c1.__dict__) #会将对象中的所有属性以字典的形式输出出来

#定义类
class Car:
    # __init__: 初始化方法, 对象创建时自动调用, 可以在该方法中为对象设置对应的属性.
    # self: 方法的第一个参数,表示当前创建的实例对象
    def __init__(self,c_brand,c_color,c_name,c_price):
        self.brand = c_brand
        self.color = c_color
        self.name = c_name
        self.price = c_price
        print("Car 类型的对象初始化完毕,对象属性已经添加完毕")
#创建对象
c1 = Car("宝马","黑色","X5",400000)
print(c1.__dict__)
c2 = Car("奔驰","白色","E300",420000)
print(c2.__dict__)

