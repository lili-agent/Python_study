"""
魔法方法指的是Python中提供的以双下划线开头和结尾的特殊方法,用于定义类的特殊行为,比如: __init__.
魔法方法是不需要我们手动调用的,Python会在合适的时机自动调用.
__init__    初始化方法
__str__     字符串表示的方法
__eq__      比较两个对象是否相等(equal)
__lt__ , __le__ , __gt__ , __ge__    支持比较两个对象的大小[小于(less than),小于等于(less than or equal),
                                     大于(greater than),大于等于(greater than or equal)]
"""
class Car:
    def __init__(self,c_color,c_brand,c_name,c_price):
        self.color = c_color
        self.brand = c_brand
        self.name = c_name
        self.price = c_price
        print("Car 类型的对象初始化完毕,对象属性已经添加完毕")
    #定义实例方法
    def running(self):
        print(f"{self.brand} {self.name} 正在高速行驶中...")

    def total_cost(self,discount,rate):
        total_cost = self.price * discount + rate * self.price
        return total_cost
    # 魔法方法
    def __str__(self):
        return f"{self.color} {self.brand} {self.name} {self.price}"
    def __eq__(self, other):
        return self.color == other.color and self.brand == other.brand and self.name == other.name and self.price == other.price
    def __lt__(self, other):
        return self.price < other.price
#测试
c1 = Car(c_color="白色",c_brand="比亚迪",c_name="汉",c_price=160000)
print(c1)

c2 = Car(c_color="白色",c_brand="比亚迪",c_name="秦",c_price=160001)
print(c2)

print(c1 == c2)
print(c1 < c2)
