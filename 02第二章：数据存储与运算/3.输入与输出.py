# input语句(函数)的功能就是获取键盘输入的数据,具体用法为: s = input(提示信息)
# print语句(函数)的功能就是将数据输出到控制台,具体语法为: print(数据...)
#无论键盘输入什么类型的数据,获取到的数据永远都是字符串类型

name = input("请输入您的姓名: ")
age = input("请输入您的年龄: ")

print(f"您的姓名是: {name},年龄为: {age}")

# 案例:小智的银行卡中有10000元,现在到ATM进行取钱操作,请根据输入的金额执行取钱操作,取钱完毕后,展示银行卡余额
sum = 10000.0
password = "222333"
while True:
    userpassword = input("请输入银行卡密码: ")
    if userpassword == password:
        print(f"当前银行卡余额为: {sum}")
        num = float(input("请输入取款金额: "))
        if num > sum:
            print("余额不足")
            continue
        else:
            print(f"取款后的余额为: {sum - num}")
            break
    else:
        print("密码错误,请重新输入")

#练习:根据用户输入的两个数字,计算两个数之和,并将其输出到控制台。
num1 = input("请输入第一个数字: ")
num2 = input("请输入第二个数字: ")
print(f"两数的和为:{float(num1) + float(num2)}")


