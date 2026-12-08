#------------------------------函数变量的作用域-----------------------------
"""
1.变量的作用域指的是变量的作用范围(标识这个变量在哪里可以使用,在哪不可以使用)
2.全局变量: 在函数外定义的变量,称之为全局变量,在整个文件中(包括函数内)都可以使用(通常定义在函数的顶部).
3.局部变量: 在函数内部定义的变量,称之为局部变量,只能在函数内部使用,外部无法访问(函数执行完毕后,会自动销毁其内部局部变量)
4.global关键字用于明确的告诉Python解释器,在函数中要使用全局变量,使得可以在函数内部修改全局变量的值.
    注意事项:
        尽量避免在函数内部使用全局变量,因为会使代码难以维护和调试
        考虑使用函数参数和返回值来传递数据,而不是依赖全局变量
        global主要用在程序的状态、配置和计数器等场景中
"""
#全局变量
num = 100

def circle_area(r):
    #局部变量
    pi = 3.14
    area = pi * r * r

    global num  #global先声明,后修改
    num = 10000
    print("num = ",num) #10000
    return area
#调用函数
c_area = circle_area(10)
print(c_area)

print("num = ",num) #10000

#---------------------------------函数 - 传参方式--------------------------------
#定义函数
def reg_stu(name, age, gender, city):
    print(f"注册成功, 姓名: {name}, 年龄: {age}, 性别: {gender}, 城市: {city}")
    return {"name": name, "age": age, "gender" : gender, "city": city}

#传参方式一: 位置参数  --->简洁,但是可读性差,易出错,维护难  适用于参数少,顺序自然的场景
stu = reg_stu("张三",18,"男","北京")
print(stu)

#传参方式二: 关键字参数 ---> 可读性强,易维护和扩展,但是代码繁琐  适用于参数较多,或已混淆的场景
stu = reg_stu(name = "王林", age = 28, gender = "男", city = "北京")
print(stu)

stu = reg_stu(age = 28, gender = "女", city = "北京", name = "李慕婉")
print(stu)

#传参方式三: 位置参数 + 关键字参数   ---> 位置参数必须在关键字参数前面
stu = reg_stu("李慕婉", 28, city = "北京", gender = "女")
print(stu)

#---------------------------------函数 - 默认参数--------------------------------------
#默认参数也称为缺省参数,用于在函数定义时,为默认参数提供默认值,调用函数时,可以不传递有默认值的参数.
#默认参数必须放在没有默认值的参数列表的后面,一个函数在定义时是可以设置多个默认参数的
def reg_stu(name, age, gender="男", city="北京"):
    print(f"注册成功, 姓名: {name}, 年龄: {age}, 性别: {gender}, 城市: {city}")
    return {"name": name, "age": age, "gender" : gender, "city": city}

stu = reg_stu("张三",18)
print(stu)

stu = reg_stu("李慕婉",22,"女", "深圳") #如果指定参数,默认参数就不生效了
print(stu)

stu = reg_stu("韩立",22,city="上海")
print(stu)

#-----------------------------------不定长参数-------------------------------------
"""
1.不定长参数也叫可变参数,用于函数定义及调用时参数个数不确定(0个或多个)的场景.
2.类型:
    位置传递(*形参)
    关键字传递
"""
#需求: 定义函数,根据传入的数,计算这批数据中的最大值,最小值和平均值
#方法一: 通过列表[num1,num2,...]或元组(num1,num2,...)
def calc_data(s):
    return max(s),min(s),round(sum(s)/len(s),1)

mac_v,min_v,avg_v = calc_data((100,45,78,15,183,96,27,89,35))
print(f"最大值: {mac_v},最小值: {min_v},平均值: {avg_v}")
#方法二: 通过不定长参数 - 位置传递(*args) ---> 元组
#注意:传递的所有匹配的位置参数都会被args变量收集,这些参数会合并封装为一个元组,args是元组类型(注意并不会封装关键字参数)
#注意:args只是约定俗成的的变量名,并不是关键字,这里可以用任何合法的变量名(如 *data、*a、*c、*s等等)都可以
def calc_data(*args):
    return max(args),min(args),round(sum(args)/len(args),1)

#调用函数
data = calc_data(10,20,30,40,50,60,70,80,90,100)
print(data)

data = calc_data(100,200,300,400)
print(data)

#方法三: 通过不定长参数 - 关键字传递(**kwargs) ---> 字典
#注意:参数是以"键=值"形式传递的关键字参数,这些"键=值"参数都会被kwargs接收,并合并封装为一个字典类型
#注意:kwargs知识约定俗成的变量名,并不是关键字,这里可以用任何合法的变量名(如**options等等)
def calc_data(*args,**kwargs): #*args装数字(要算的样本数据),**kwargs装配置(例如怎么算,打不打印,保留几位小数)
    """
    根据传入的数,计算这批数据中的最大值,最小值和平均值
    :param args:不定长位置参数,需要计算的这批数据
    :param kwargs: 不定长关键字参数
    :return: 最大值,最小值和平均值
        round: 保留的小数位个数
        print: 是否打印输出
    """
    max_data = max(args)
    min_data = min(args)
    avg_data = sum(args)/len(args)

    print(kwargs)  #{'round': 3, 'print': True}字典
    if kwargs.get("round") is not None:
        avg_data = round(avg_data,kwargs.get("round"))
    if kwargs.get("print"):
        print(f"最大值: {max_data},最小值: {min_data},平均值: {avg_data}")
    return max_data,min_data,avg_data

#调用函数
print(calc_data(2,7,9,10,45,round=3,print=True))

print(calc_data(2,7,9,10,45,73,37,93,92,111,222,round=3,print=False))
