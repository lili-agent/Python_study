# if...elif...else  案例: 根据用户输入的数字,判断是正数,负数,还是0
num = float(input("请输入一个数字: "))
if num > 0:
    print(f"{num}这个数字是正数")
elif num <0:
    print(f"{num}这个数字是负数")
else:
    print(f"{num}这个数字是0")

# 案例: 根据用户名和密码进行登录系统.
# 用户名和密码为 admin/666888 或 root/547527 或 zhangsan/123456 ,则输出登录成功
# 否则提示用户名或密码错误
account1 = "admin"
password1 = "666888"
account2 = "root"
password2 = "547527"
account3 = "zhangsan"
password3 = "123456"
a = input("请输入用户名: ")
p = input("请输入密码: ")
if (a == account1 and p == password1) or (a == account2 and p == password2) or (a == account3 and p == password3):
    print ("登陆成功")
else:
    print("用户名或密码错误")\

# 练习1: 根据输入的考试成绩,判断成绩等级. 大于等于85分为优秀,60-85分为及格,否则就是不及格
score = float(input("请输入考试成绩: "))
if score >= 85:
    print ("该成绩优秀")
elif score >= 60:
    print("该成绩及格")
else:
    print("该成绩不及格")

# 练习2: 购物车折扣计算: 根据输入的购物车商品总额,以及如下的折扣规则,计算实际应付的金额.
# 金额>= 500: 8折 ; 300 <= 金额 <500: 9折 ; 100 <= 金额 < 300: 95折 ; 金额 < 100: 无折扣
money = float(input("请输入您的购物车金额: "))
if money >= 500:
    money *= 0.8
    print (f"实际应付的金额为: {money}")
elif  money >= 300:
    money *= 0.9
    print(f"实际应付的金额为: {money}")
elif  money >= 100:
    money *= 0.95
    print(f"实际应付的金额为: {money}")
else:
    print(f"实际应付金额为{money}")