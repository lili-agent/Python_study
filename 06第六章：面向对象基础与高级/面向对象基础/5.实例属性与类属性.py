"""
属性分为:
    实例属性: 实例属性属于每个具体对象的属性,每个对象都是独立的.(各个对象特有的数据)
    类属性: 类属性是属于类本身的属性,所有实例共享的.(所有对象共享的数据或配置)
"""
class Car:
    #类属性(所有实例对象共享的)
    wheel = 4  #轮胎数量
    tax_rate = 0.1  #购置税
    def __init__(self,c_color,c_brand,c_name,c_price):
        #实例属性
        self.color = c_color
        self.brand = c_brand
        self.name = c_name
        self.price = c_price
        self.wheel = 2

    def running(self):
        print(f"{self.brand} {self.name} 正在高速行驶中...")

    def total_cost(self,discount,rate):
        total_cost = self.price * discount + rate * self.price
        return total_cost

#测试
c1 = Car("白色","比亚迪","汉",160000)
print(c1.brand)
print(c1.wheel) #通过实例对象,查找属性时,会先查找实例属性;实例属性不存在,再查找类属性

#通过类名访问类属性
print(Car.wheel)

# c2 = Car("黑色","特斯拉","Model Y",260000)
# print(c2)