"""
for循环结构:
for 元素 in 待处理的数据集:
    循环体代码(对元素进行处理)
else:                     # 可有可无
    循环结束时,执行的代码
"""

# for循环: 遍历输入的字符串
s = input("请输入要遍历的字符串: ")
for i in s:  # i表示遍历出来的元素 ; s表示需要遍历的数据
    print(i,end=" ")
else:
    print("字符串遍历完成")

# 案例1: 计算1-100之间所有的奇数和
"""
 需要range语句: 生成指定规则的数字序列
 用法1: range(end) --> 获取一个从0开始,到end结束的数字序列(不含end本身)
        range(5)获取的数据就是 0,1,2,3,4
 用法2: range(start,end) --> 获取一个从start开始,到end结束的数字序列(不含end本身)
        range(2,8)获取的数据就是 2,3,4,5,6,7
 用法3: range(start,end,step) --> 获取一个从start开始,到end结束的数字序列,step步长(不含end本身)
        range(0,10,2)获取的数据就是 0,2,4,6,8
"""
total = 0
for i in range(1,101,2):
    total += i
print(f"1-100之内所有的奇数和为: {total}")

# 案例2: 计算100-500之间所有的3的倍数的数字之和.
sum = 0
for i in range(100,501):
    if i % 3 == 0:
        sum += i
print(f"100-500之间所有的3的倍数的数字之和为: {sum}")




