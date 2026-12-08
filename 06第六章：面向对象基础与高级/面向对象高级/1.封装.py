"""
封装: 封装就是把数据(属性)和操作数据的函数(方法)捆绑在一起,形成一个独立的单元(类),
      并隐藏内部的实现细节(私有属性、私有方法),只对外暴露必要的功能(方法)(公共属性、公共方法).
    1.私有属性: 在属性名前加双下划线__
    2.私有方法: 在方法名前加双下划线__
注意事项: Python中是没有真正的私有机制的,只是通过名称改写来实现私有
"""
class Car:
    def __init__(self, brand, model, color,owner):
        self.brand = brand      # 品牌
        self.model = model      # 型号
        self.color = color      # 颜色
        self.__owner = owner      # 所有者(私有属性)

    def start(self): #启动
        print(f"{self.__owner} {self.brand} {self.model} 正在启动...")

    def run(self): #行驶
        print(f"{self.brand} {self.model} 正在行驶...")
        self.__control_fuel()

    def stop(self): #停止
        print(f"{self.brand} {self.model} 停止行驶...")

    def __control_fuel(self): #私有方法
        print(f"{self.brand} {self.model} 正在控制油门...")

    def get_owner(self): #可以定义对外的公共方法来获取私有属性、私有方法
        return f"车主: {self.__owner[0:1]+ '**'}"

if __name__ == "__main__":
    car = Car("Audi","A8","黑色","李四")
    # print(car.brand)
    # print(car.model)
    # print(car.color)

    print(car._Car__owner)#这样也能访问私有属性和私有方法
    car._Car__control_fuel()

    # car.start()
    # car.run()
    # car.stop()
    # print(car.get_owner())

