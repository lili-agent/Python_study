# 案例1: 根据用户输入的用户名密码执行登录操作,具体要求如下:
"""
1. 正确的用户名和密码为admin/666888  zhangsan/123456 taoge/888666
2. 输入用户名和密码进行登陆,直到登陆成功,程序结束运行;如果登录失败,则继续登录用户名和密码进行登陆
3. 输入的用户名和密码不能为空!
4. 登陆成功: 输出"登陆成功,进入B站首页~"
5. 登录失败: 输出"用户名或密码错误请重新输入!"

关键字:
    break: 只能够出现在循环中,表示结束或跳出循环.
    continue: 只能出现在循环中,表示中断本次循环,直接进入下一次循环
"""
while True:
    # 1.接收输入的用户名和密码:
    username = input("请输入用户名: ")
    password = input("请输入密码: ")

    # 2.校验: 输入的用户名和密码不能为空!
    if username == "" or password == "":
        print("输入的用户名和密码不能为空!请重新输入!")
        continue #结束当前循环,直接进入下一次循环

    # 3.判断用户名和密码的正确性,执行登录操作
    if (username == "admin" and password == "666888") or (username == "zhangsan" and password == "123456") or (username == "taoge" and password == "888666"):
        print("登陆成功,进入B站首页~")
        break  #跳出循环
    else:
        print("用户名或密码错误,请重新输入!")

# 练习: 用户名密码登录,正确的用户名密码为admin/666888 zhangsan/123456 taoge/888666,5次登录机会,输入错误5次,不允许再操作了.
i = 1
while i <= 5:
    username = input("请输入用户名: ")
    password = input("请输入密码: ")
    if username == "" or password == "":
        print("输入的用户名和密码不能为空!请重新输入!")
        print(f"已错误{i}次,共5次机会")
        i += 1
        continue
    if (username == "admin" and password == "666888") or (username == "zhangsan" and password == "123456") or (username == "taoge" and password == "888666"):
        print("登陆成功,进入B站首页~")
        break
    else:
        print("用户名或密码错误,请重新输入!")
        print(f"已错误{i}次,共5次机会")
        i += 1
    if i == 6:
        print("您已错误登录5次,登录页面已锁定")
