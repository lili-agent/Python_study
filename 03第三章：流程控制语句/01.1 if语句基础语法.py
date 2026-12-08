# 演示1:
score = float(input("请输入您的高考分数: "))
if score > 680:
    print("欢迎你,来清华读书")
    print("也恭喜你即将踏入精彩的大学生活")
if score <= 680:
    print("看看别的学校吧")
print("--------------------") #此行代码不属于if代码块中的代码,if代码块中的代码必须有4个空格的缩进,多一个少一个都不行

# 案例1: 结合前面学习的输入输出及if条件判断的知识,完成B站登录功能的实现(正确账号和密码为17751028625/666888)
account = "17751028625"
password = "666888"
a1 = input("请输入账号: ")
p1 = input("请输入密码: ")
if a1 == account and p1 == password:
    print("登录成功")
    print("进入B站首页")
else:
    print("账号或密码错误")

# 案例2: 根据用户输入的年份,判断这一年是闰年还是平年.
# 非整百年份,且能被4整除的是闰年
# 整百年份(如1900,2000年)必须能被400整除才是闰年
year = int(input("请输入年份: "))
if (year % 100 != 0 and year % 4 == 0) or year % 400 == 0:
    print(f"{year}年是闰年")
else:
    print(f"{year}年是平年")

# 练习1: 根据用户输入的数字,判断该数字是奇数还是偶数.
num = int(input("请输入数字: "))
if num % 2 == 0:
    print(f"{num}是偶数")
else:
    print(f"{num}是奇数")

# 练习2: 根据用户输入的年龄判断该用户是否已成年.
age = int(input("请输入您的年龄: "))
if age >= 18:
    print("您已成年")
else:
    print("您未成年")

# 练习3: 根据用户输入的数字,判断该数字是正数还是负数(不考虑0)
num1 = float(input("请输入一个数字: "))
if num1 > 0:
    print("该数字是正数")
else:
    print("该数字是负数")

# 练习4: 根据用户输入的考试分数,判断该分数是否及格了(大于等于60为及格)
score1 = float(input("请输入您的考试分数: "))
if score1 >= 60:
    print("该分数及格")
else:
    print("该分数不及格")





