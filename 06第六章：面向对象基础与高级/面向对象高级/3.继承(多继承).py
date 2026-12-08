#3.多继承指的是一个子类,同时继承了多个父类的情况(会将多个父类中的非私有属性和方法都继承下来).
class Car:
    def __init__(self, brand, model, color,owner):
        self.brand = brand      # 品牌
        self.model = model      # 型号
        self.color = color      # 颜色
        self.__owner = owner      # 所有者(私有属性)

    def start(self): #启动
        print(f"{self.__owner} {self.brand} {self.model} 正在启动...")

    def run(self): #行驶
        print(f"{self.__owner} 驾驶的 {self.brand} {self.model} 正在行驶...")

    def stop(self): #停止
        print(f"{self.brand} {self.model} 停止行驶...")

    def get_owner(self): #可以定义对外的公共方法来获取私有属性、私有方法
        return f"车主: {self.__owner[0:1]+ '**'}"

    def charge(self):
        print(f"{self.brand} {self.model} 正在补充能量...")

class HuaweiAiDriving:
    #华为AI智能驾驶
    def __init__(self,version="v1.0"):
        self.version = version

    def run(self):
        print(f"使用华为AI智能驾驶系统{self.version}正在行驶...")

#问界汽车
class WenJieCar(Car, HuaweiAiDriving):
    def __init__(self, brand, model, color, owner,version="v1.0"):
        Car.__init__(self,brand, model, color, owner)
        HuaweiAiDriving.__init__(self, version)

    def run(self):
        Car.run(self)
        HuaweiAiDriving.run(self)


#当一个类继承了多个父类时,默认优先使用第一个父类中的同名属性或方法,可以使用 类名.__mro__属性 或 类名.mro() 方法来查看调用顺序
if __name__ == "__main__":
    c = WenJieCar("华为","Model 3","白色","张三","v2.3")
    print(c.__dict__)
    # print(WenJieCar.__mro__) #查看类的继承顺序
    # print(WenJieCar.mro())

    c.run()