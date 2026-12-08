"""
1.继承描述的是两个类之间的关系,子类继承父类,就可以获取到父类的属性和方法.(非私有)
2.重写是指子类继承父类后,如果父类中的方法不满足需求,可以在子类中重新定义父类中已有的方法(方法名相同),
    从而用子类的实现替换父类的实现.
3.多继承指的是一个子类,同时继承了多个父类的情况(会将多个父类中的非私有属性和方法都继承下来).
"""
class Car:
    def __init__(self, brand, model, color,owner):
        self.brand = brand      # 品牌
        self.model = model      # 型号
        self.color = color      # 颜色
        self.__owner = owner    # 所有者(私有属性)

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

    def charge(self):
        print(f"{self.brand} {self.model} 正在补充能量...")

#燃油车
class FuelCar(Car):
    def charge(self):
        #如果在子类中需要调用父类的方法,可以使用 super().方法名() 或 父类名.方法名(self)
        # super().charge()
        # Car.charge(self)
        print(f"{self.brand} {self.model} 正在补充燃油...")

#电车
class ElectricCar(Car):
    def charge(self):
        print(f"{self.brand} {self.model} 正在充电...")

if __name__ == "__main__":
    c1 = FuelCar("宝马","X5","红色","张三")
    c1.charge()

