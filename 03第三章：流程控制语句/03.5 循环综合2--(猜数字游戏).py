"""
案例: 猜数字游戏
1. 系统随机生成一个随机数
2. 用户根据提示数字,并将所猜的数字输入系统
3. 如果猜错,系统给出提示是猜大了,还是猜小了,然后继续输入猜的数字
4. 如果猜对,系统自动退出,游戏结束
"""
import random
random_number = random.randint(1,100) #生成随机数1-100之间,包含1-100
while True:
    num = int(input("请输入所猜的数字: "))
    if num == "":
        continue
    if num > random_number:
        print("猜大了")
    elif num < random_number:
        print("猜小了")
    else:
        print("猜对了")
        break

# 练习: 需求1: 将1-1000之间(含1000)所有的5的倍数的数字累加起来.
#      需求2: 统计字符串"akiwksjakdiklowiqaamnvbamvaxnsjdsjkaaxkjd"字符串中有多少个a和k
# 需求1:
sum = 0
for i in range(1,1001):
    if i % 5 == 0:
        sum += i
print(f"1-1000之间所有的5的倍数的数字的累加和为: {sum}")
# 需求2:
num = "akiwksjakdiklowiqaamnvbamvaxnsjdsjkaaxkjd"
sum1 = sum2 = 0
for i in num:
    if i == "a":
        sum1 += 1
    if i == "k":
        sum2 += 1
print(f"此字符串中有{sum1}个a")
print(f"此字符串中有{sum2}个k")