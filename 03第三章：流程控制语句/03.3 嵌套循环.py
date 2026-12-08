# 打印一个长度为m,宽度为n的长方形(长宽用*代替)
m = int(input("请输入长方形的长度(几列): "))# 快捷键Shift + Enter快速换行
n = int(input("请输入长方形的宽度(几行): "))
for i in range(n):
    for j in range(m):
        print("*", end="") # print("*")自带换行效果,每次输出都会到新的一行中
    print() #或者可以写成print("",end="\n")
                           # print("*", end="\n"): end表示的是每一次输出以什么结束; 默认的是 \n, 表示换行
                           # print("*", end="")这样写可以不换行,每次以一个空字符串结束

# 案例1: 打印99乘法表
for i in range(1,10):
    for j in range(1,i+1):
        print(f"{j} × {i} = {i * j}", end="\t")
    print()

"""
练习1: 需求1: 根据输入的直角边的边长,打印等腰直角三角形.
      需求2: 根据输入的数字,打印对应的数字金字塔.
      需求3: 打印国际象棋棋盘.
"""
# 需求1:
l = int(input("请输入直角边的边长: "))
for i in range(1,l+1):
    for j in range(1,i+1):
        print("*",end="  ")
    print()
# 需求2:
num = int(input("请输入数字: "))
for i in range(1,num+1):
    for j in range(1,i+1):
        print(f"{j}",end ="  ")
    print()
# 需求3:
for i in range(1,9):
    for j in range(1,9):
        if i % 2 ==1 and j % 2 ==1:  #奇数行
            print("■",end="\t")
        elif i % 2 == 0 and j % 2 == 0: #偶数行
            print("■",end="\t")
        else:
            print("□",end="\t")
    print()
# for i in range(8):
#     for j in range(8):
#         if (i + j) % 2 == 0:
#             print("■", end="  ")
#         else:
#             print("□", end="  ")
#     print()    #更简化版本



