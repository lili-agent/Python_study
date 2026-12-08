"""
1.定义:
    装饰器是一种特殊的函数,用于修改其他函数的行为. 他们可以用来扩展或增强原有功能,无需修改原始函数的代码.
2.装饰器的优势:
    在不改变原函数代码的情况下增加功能. 提供了一种可扩展性和模块化的编程方式.
"""
#装饰器语法
def decorator(func):
    def x(*args, **kwargs):
        #在执行原函数前触发
        value = func(*args, **kwargs) #value接收原函数的返回值,并返回给装饰器
        #在执行原函数后触发
        return value
    return x

@decorator    # send_wechat = decorator(send_wechat)
def send_wechat(body):
        print("微信",body)
        return 100

@decorator
def send_email(body1, body2):
        print("邮件",body1, body2)

@decorator
def send_sms(body1, body2, body3):
        print("短信",body1, body2, body3)


if __name__ == '__main__':
    res = send_wechat("你好") # 相当于执行x(),如果send_wechat有参数,则需要在x()和func()中添加参数
    print(res)
    send_email("2331906@qq.com", "hello")
    send_sms("17745624562", "hello", "byebye")



