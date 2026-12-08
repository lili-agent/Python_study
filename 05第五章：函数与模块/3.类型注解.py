#类型注解是Python中的一种语法特性,用于标识变量、函数参数和返回值的数据类型，从而使代码更清晰、更安全、更易维护。
#类型推断指的是Python解释器自动推断出变量、表达式或函数返回值的数据类型的能力,而无需开发者显式声明.
#注意: 在对变量进行直接赋值，或者涉及到变量的运算、容器的推导等场景是时，解释器会自动推导出变量的类型
#变量定义 - 未指定类型注解   --->  类型推断
a = 596
score = 98.5
hobby = "python"

names = ["A","C","E"]
phones = {"13309091111","15209101902","18809019201"}
options = {"count":2, "total":10}
goods = ("手机",6999,1)

names.append("X")
names.append(10010)

#变量定义 - 未指定类型注解
a2: int = 596
score2: float = 98.5
hobby2: str = "python"
flag2: bool = True
pic2: None = None

names2: list[str] = ["A","C","E"]  #names2: list[str | int] = ["A","C","E"] 改成这样10010就不提示了
phones2: set[str] = {"13309091111","15209101902","18809019201"}
options2: dict[str, int] = {"count":2, "total":10}
goods2: tuple[str, int, int] = ("手机",6999,1)

names2.append("X")
names2.append(10010)

#函数类型注解
def circle_area_len(r: float) -> tuple[float, float]:
    return round(3.14 * r * r, 1), round(2 * 3.14 * r, 1)

al = circle_area_len(10)
print(al)