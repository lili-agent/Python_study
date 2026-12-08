# 多态: 是指同一个方法,具有不同的形态、行为、表现
class Car:
    def __init__(self, brand, model, color,owner):
        self.brand = brand      # 品牌
        self.model = model      # 型号
        self.color = color      # 颜色
        self.__owner = owner    # 所有者(私有属性)

    def start(self): #启动
        print(f"{self.brand} {self.model} 正在启动...")

    def run(self): #行驶
        print(f"{self.__owner}驾驶的 {self.brand} {self.model} 正在行驶...")

    def stop(self): #停止
        print(f"{self.brand} {self.model} 停止行驶...")

    def get_owner(self): #可以定义对外的公共方法来获取私有属性、私有方法
        return f"车主: {self.__owner[0:1]+ '**'}"

    def charge(self):
        print(f"{self.brand} {self.model} 正在补充能量...")

# 燃油车
class FuelCar(Car):
    def charge(self):
        print(f"{self.brand} {self.model} 正在加油...")

# 电车
class ElectricCar(Car):
    def charge(self):
        print(f"{self.brand} {self.model} 正在充电...")

#补充燃料函数
def handle_charge(car: Car): #函数参数类型声明,表示car参数的类型是Car类或Car类的子类,即多态
    car.charge()

#测试
if __name__ == "__main__":
    handle_charge(FuelCar("宝马","X5","红色","张三"))
    handle_charge(ElectricCar("特斯拉","Model S","白色","李四"))
