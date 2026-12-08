#案例1: 定义一个函数,根据传入的数字,计算该数字阶乘的结果  阶乘公式: f(n) = n * f(n-1)
#方式一:循环
def factorial(n):
    result = 1
    for i in range(1,n+1):
        result *= i
    return result
print(factorial(5))
#方式二:递归调用(先层层递进,再逐层递归):指的是自己调用自己的情况 ---->一定要有终结点
# factorial(6) = 6 * factorial(5) = 6 * 5 * factorial(4) = 6 * 5 * 4 * factorial(3) = 6 * 5 * 4 * 3 * factorial(2) = 6 * 5 * 4 * 3 * 2 * factorial(1) = 6 * 5 * 4 * 3 * 2 * 1
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)
print(factorial(6))
#方式三:直接调用内置模块
import math
print(math.factorial(4))

"""
案例2: 电商订单计算器
定义一个函数,用于根据传入的一批商品信息(商品名、价格、数量)、优惠(优惠卷、积分抵扣)、运费信息计算订单的总金额。
具体规则如下:
    优惠卷需要商品金额满5000才可以使用,且优惠卷金额不能超过商品总价.
    积分抵扣需要商品总金额满5000才可以使用,100积分抵扣1元(且抵扣金额不能超过商品总价,积分只能整百抵扣).
""" #goods_dict[name] = {"price":price,"counts":counts,"coupon":coupon,"points":points,"freight":freight}
def goods_amount(*args: tuple[str, float, int],coupon: float,points: int,freight: float) ->  float:
    """
    根据传入的一批商品信息(商品名、价格、数量)、优惠(优惠卷、积分抵扣)、运费信息计算订单的总金额。
    :param args: 商品信息(商品名、价格、数量)  ---->如:("鼠标",188,2)("键盘",388,1)
    :param coupon:优惠卷
    :param points:积分
    :param freight:运费
    :return: 订单总金额
    """
    #订单总金额 = 商品总金额 - 优惠卷 - 积分抵扣 + 运费
    #1.计算商品总金额
    total_price = [goods[1] * goods[2] for goods in args]
    total_cost = sum(total_price)
    #2.扣减优惠卷
    if coupon <= 5000 <= total_cost:
        total_cost -= coupon
    #3.扣减积分抵扣
    if points // 100 <= 5000 <= total_cost:
        total_cost -= points // 100
    #4.添加运费
    total_cost += freight
    return total_cost

#测试     *args不定长参数,后面的参数传参时用关键字传参
total = goods_amount(("鼠标",188,2),("键盘",388,1),("手机",3999,1),coupon=10,points=4000,freight=9.9)
print(total)

total = goods_amount(("鼠标",188,2),("键盘",388,1),("手机",6999,1),coupon=10,points=4000,freight=9.9)
print(total)


