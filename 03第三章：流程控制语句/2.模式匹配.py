# 模式匹配: match...case
"""
执行流程:
1. 首先计算match指定的表达式的值.
2. 从上到下依次和case后面的值进行匹配,匹配正确就执行对应的语句.
3. 如果前面所有的case都没有匹配上,就会执行默认的case _.
"""

#工作日程安排
day = input("请输入星期几(1-7): ")
match day:
    case "1":
        print("周一: 工作会议日")
    case "2":
        print("周二: 学习培训日")
    case "3":
        print("周三: 项目开发日")
    case "4":
        print("周四: 代码审查日")
    case "5":
        print("周五: 总结规划日")
    case "6" | "7":               #其中的 | 表示或的关系,匹配多个模式中的任意一个
        print("周末: 休息放松")
    case _:                       #匹配其他所有情况
        print("输入错误")

# 案例1: 实现一个计算器,可以实现 + - * / 运算,用户输入需要计算的两个数以及运算符之后,就可以进行计算.
num1 = float(input("请输入第一个数: "))
num2 = float(input("请输入第二个数: "))
operator = input("请输入运算方式(+ - * /) : ")
match operator:
    case "+":
        print(f"{num1} + {num2} = {num1 + num2}")
    case "-":
        print(f"{num1} - {num2} = {num1 - num2}")
    case "*":
        print(f"{num1} * {num2} = {num1 * num2}")
    case "/" if num2 != 0:      # if条件成立,才匹配这个case
        print(f"{num1} / {num2} = {num1 / num2}")
    case _:
        print("操作不支持!!!")

# 练习: 简单游戏指令系统: 编写一个游戏角色移动控制系统,根据玩家输入不同的指令,控制游戏角色执行相应的动作(输出控制台)
order = input("请输入指令: ")
match order:
    case "上" | "w" | "W":
        print("角色向上移动")
    case "下" | "s" | "S":
        print("角色向下移动")
    case "左" | "a" | "A":
        print("角色向左移动")
    case "右" | "d" | "D":
        print("角色向右移动")
    case "跳" | " ":
        print("角色跳跃")
    case "攻击" | "j" | "J":
        print("角色发动攻击")
    case "退出" | "esc" | "ESC":
        print("角色退出游戏")
    case _:
        print("指令错误!!!")
