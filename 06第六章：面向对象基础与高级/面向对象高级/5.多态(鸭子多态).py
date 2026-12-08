# 鸭子类型: 如果它走起路来像鸭子,叫起来也像鸭子,那么它就是一只鸭子
# 在鸭子类型中,我们关注的是对象的行为(它有什么方法),而不是对象的类型(它是什么类)
class Duck:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def swimming(self):
        print(f"Duck: {self.age} 岁的 {self.name} 正在游泳")

class Dog:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def swimming(self):
        print(f"Dog: {self.age} 岁的 {self.name} 正在游泳")


class Pig:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def swimming(self):
        print(f"Pig: {self.age} 岁的 {self.name} 正在游泳")

def go_swimming(animal):
    animal.swimming()

#测试     Python中的多态不依赖于继承体系
if __name__ == "__main__":
    go_swimming(Duck("唐老鸭", 1))
    go_swimming(Dog("大黄", 2))
    go_swimming(Pig("佩奇", 3))
