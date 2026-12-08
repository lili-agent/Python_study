# 异常处理
# try:
#     print("================================")
#     print(my_name)
#     print("================================")
# except NameError as e: #捕获的是 NameError 类型的异常
#     print("程序运行出错,请联系管理员~, 异常信息: ", e)

try:
    print("================================")
    # print(my_name)
    # print(1 / 0)
    print("ABC"[10])
    print("================================")
except NameError as e: #捕获的是 NameError 类型的异常
    print("名字不存在,请检查变量或函数名, 异常信息: ", e)
except ZeroDivisionError as c: #捕获的是 ZeroDivisionError 类型的异常
    print("0不能作为被除数, 异常信息: ", c)
except Exception as m: #捕获所有异常
    print("程序运行出错,请联系管理员: ", m)
finally: #无论程序是否正常运行,finally代码块中的代码都会运行
    print("资源释放~")