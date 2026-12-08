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
        """
        计算提车的总费用(包含车价 + 税费)
        :param discount: 折扣
        :param rate: 税率
        :return: 提车的总费用
        """
        total_cost = self.price * discount + rate * self.price
        return total_cost

#测试
c1 = Car(c_color="红色",c_brand="宝马",c_name="X5",c_price=400000)
#调用对象中的方法
c1.running()
total = c1.total_cost(0.9,0.2)
print("提车的总费用为: ",total)