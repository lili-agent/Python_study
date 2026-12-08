#函数是组织好的、可重复使用的、用来实现特定功能的代码片段。
"""
函数定义与调用:
#定义函数                           #定义函数
def 函数名(参数列表):                def out_line():
    函数体                              print("-----------------------")
    .......
    return 返回值                   #调用函数
                                   out_line()
注意: 函数定义是的参数列表与返回值语句是可有可无的(由需求确定),函数必须先定义后调用执行(函数定义时,内部代码并未执行,在调用时才执行).
"""
#定义函数
def out_line():
    print("----------------------------")
    print("第一个写的函数")
#函数调用
out_line()
#函数的参数与返回值
#计算圆的面积
import math
def circle_area(r): # r:形参(形式参数): 函数定义时括号里的参数,只能在函数内使用(局部变量)
    area = math.pi * r**2
    return area
#调用函数
c_area = circle_area(10) # 10:实参(实际参数): 函数在实际调用时传入的参数
print(c_area)

#计算长方形的面积
def rectangle_area(l,w):
    """             #函数说明文档
    根据长方形的长度和宽度,计算长方形的面积
    :param l: 长度
    :param w: 宽度
    :return: 长方形的面积
    """
    area = l * w
    return area

# help(rectangle_area)   #查看函数的说明文档
print(rectangle_area(20,10))

#计算圆的面积,周长 ---半径 ----> 如果返回值有多个,多个返回值之间逗号分隔 ---> 多个返回值封装到元组之中
def circle_area_len(r):
    """
    根据圆的半径计算圆的面积和周长
    :param r: 半径
    :return: 圆的面积,圆的周长
    """
    return round(math.pi * r**2, 1), round(2 * math.pi * r, 1)

al = circle_area_len(10)
print(al)
print(type(al))

area,length = circle_area_len(10) #解包
print(area)
print(len)


# -------------------------------------函数的嵌套调用---------------------------------------------
# 嵌套调用指的是在一个函数中,又调用了另外一个函数
# 函数调用遵循栈结构,最后被调用的函数最先返回LIFO(Last In First Out, 后进先出)也就是先进后出
def function_a():
    print("a ... before")
    function_b()
    print("a ... after")

def function_b():
    print("b ... before")
    function_c()
    print("b ... after")

def function_c():
    print("c ...")

function_a()

print("函数调用完毕")

"""
案例:
1.定义一个函数: 根据传入的底和高计算三角形面积的函数 (三角形面积 = 底 * 高 / 2)
2.定义一个函数: 计算传入的字符串中元音字母的个数(元音字母为 aeiouAEIOU)
3.定义一个函数: 计算传入的班级学员高考成绩列表中的成绩的最高分,最低分和平均分(保留1位小数)并返回
"""
def triangle_area(b,h):
    """
    根据传入的三角形的底和高计算三角形的面积
    :param b: 底长
    :param h: 高
    :return: 三角形的面积
    """
    return b * h / 2

print("底长为 30, 高度为 20三角形的面积为: ",triangle_area(30,20))

def count_aeiou(s):
    """
    统计字符串中元音字母的个数(元音字母为 aeiouAEIOU)
    :param s: 字符串
    :return: 元音字母的个数
    """
    num = 0
    for i in s:
        if i in "aeiouAEIOU":
            num += 1
    return num

print("元音字母的个数为: ",count_aeiou("Hello Python Hello  World OK"))

#计算传入的班级学员高考成绩列表中的成绩的最高分,最低分和平均分(保留1位小数)并返回
def grade(score_list):
    """
    根据成绩列表计算成绩的最高分,最低分,平均分
    :param score_list: 成绩列表
    :return: 返回最高分,最低分,平均分
    """
    max_score = max(score_list)
    min_score = min(score_list)
    avg_score = sum(score_list) / len(score_list)
    return max_score, min_score, round(avg_score,1)

s_list = [589, 609, 605, 643, 677, 455, 477, 489, 503]
s = grade(s_list)  #(677, 455, 560.8)
print(s)
high,low,avg = grade(s_list) #三个返回值会定义到一个元组中,解包
print(f"最高分为: {high}, 最低分为: {low}, 平均分为: {avg}")




