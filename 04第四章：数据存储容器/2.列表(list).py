"""
列表介绍:
1. 列表是数据容器中的一类,是一次性可以存储多个数据(元素)的.
2. 定义: 列表名称 = [元素1,元素2,元素3,元素4,元素5...]   例如: s = [54,15.5,True,75,None,"Hello",75,80]
3. 特点: (1)可以存储不同类型的元素
        (2)元素有序,可以重复,元素可以修改

        s = [54, 15.5, True, 75, None, "Hello", 75, 80]
  下标索引   s[0]  s[1]  s[2]  s[3]  s[4]  s[5]  s[6]  s[7]
           s[-8] s[-7] s[-6] s[-5] s[-4] s[-3] s[-2] s[-1]
4. 序列类型:容器中的元素按特定顺序排列的、可通过索引访问的容器类型称之为序列。
5. 注意: 从前向后(正向索引),下标从0开始; 从后向前(反向索引),下标从-1开始.
"""

# 列表操作:
# 定义列表 - list
s = [56,90,88,65,90,"A","Hello",True]
print(type(s))

# 访问列表元素:
# 获取:
print(s[0])
print(s[-8])

print(s[2])
print(s[-6])

# 修改:
s[5] = "ABC"
print(s)
# 注意: 如果指定的索引超出范围,将会报错  list assignment index out of range
# s[10] = "DEF"
# print(s[10])

# 删除:
del s[6]  #delete的简写
print(s)

# 遍历输出
for i in s:
    print(i, end="  ")
print()
# 列表-切片: 切片是指对操作的数据截取其中一部分操作。列表、字符串、元组都支持切片操作。
"""
语法: 序列数据[开始索引:结束索引:步长]
1. 不包含结束索引位置对应的元素(开始索引未指定默认为0;结束索引未指定默认为列表长度;步长未指定默认为1)
2. 索引采用正向、反向索引都可以
3. 步长是选取间隔，默认步长为1
"""
# 定义列表
s1 = ["A", "C", "H", "K", "L", "B", "D", "X", "C", "U"]
# 切片
print(s1[0:5:1])
print(type(s1[0:5:1]))
print(s1[:5:])
print(s1[:5])
print(s1[0:])

print(s1[0:5:2])
print(s1[-1:-7:-1])
print("-----------------")
print(s1[-7:-1:1])
print(s1[-7:])#不管最开始是正数还是负数,只要指定结束索引,则默认到列表末尾  ['K', 'L', 'B', 'D', 'X', 'C', 'U']
print("-----------------")
print(s1[0:-2:1]) #混用也可以

"""
列表的常见方法:
append()                在列表的尾部追加元素              s.append(10086)
insert()                在指定索引之前,插入该元素          s.insert(0,92)
remove()                移除列表中第一个匹配到的值         s.remove(75)
pop()       删除列表中指定索引位置的元素(如果未指定索引,默认删除最后一个)    s.pop(2)/s.pop()
sort()           对列表进行排序(列表元素的数据类型一致才可以排序)   s.sort()
reverse()                   反转列表元素                  s.reverse()
"""
#------------------------------列表list常用方法------------------------
# 列表定义
s = [56, 90, 88, 65, 90, 100, 209, 72, 145]
print(s)

# append(): 在列表尾部追加元素
s.append(188)
print(s)

# insert(): 在指定索引之前插入元素
s.insert(2,80)
print(s)

# remove(): 移除列表中第一个匹配到的元素
s.remove(90)
print(s)

# pop(): 删除列表中指定索引位置的元素并返回(如果未指定,默认删除最后一个)
e = s.pop(1)
print(e)

e = s.pop()
print(e)
print(s)

# sort(): 排序
s.sort()
print(s)

# reverse(): 反转列表元素
s.reverse()
print(s)

# 案例1: 将用户输入的10个数字,存储到一个列表中,并将列表中的数字进行排序,输出其中的最小值 , 最大值和 平均值.
s = []
for i in range(1,11):
    num = float(input(f"请输入第{i}个数字: "))
    s.append(num)
print(f"数字列表: {s}")
#排序
s.sort()
print("排序后的数字列表: ", s)
#最小值
print("最小值为: ",s[0]) # min()函数: 获取最小值
#最大值
print(f"最大值为: {s[9]}") # max()函数: 获取最大值
#平均值
print("平均值为: ",sum(s)/len(s))  # sum()函数: 求和 ; len()函数: 获取列表长度(元素个数),length的缩写

# 案例2: 合并两个列表中的元素,并对核定的结果进行去重处理(去除列表中的重复元素).
num_list1 = [19, 23, 54, 64, 875, 20, 109, 232, 123, 54]
num_list2 = [55, 80 , 72, 35, 60, 123, 54, 29, 91]

# 1.合并列表
for i in num_list2:
    num_list1.append(i)
print("合并后的列表为: ", num_list1)
# 2.去重复记录
new_list = [] # 去除重复记录后的列表

for num in num_list1:
    # 判断new_list中是否存在num元素,如果不存在再添加
    if num not in new_list: # 判断元素是否存在于列表中,如果存在,则返回True; 不存在返回False
        new_list.append(num)
print("去重后的列表为: ", new_list)

# 案例2(简化版本): 合并两个列表中的元素,并对核定的结果进行去重处理(去除列表中的重复元素).
num_list1 = [19, 23, 54, 64, 875, 20, 109, 232, 123, 54]
num_list2 = [55, 80 , 72, 35, 60, 123, 54, 29, 91]

# 1.合并列表
# 解包: 将列表这一类容器解开成一个一个独立的元素
# 组包: 将多个值合并到一个容器
num_list = [*num_list1, *num_list2]  # 更简化: num_list = num_list1 + num_list2
print("合并后的列表为: ", num_list)
# 2.去重复记录
new_list = [] # 去除重复记录后的列表

for num in num_list:
    # 判断new_list中是否存在num元素,如果不存在再添加
    if num not in new_list: # 判断元素是否存在于列表中,如果存在,则返回True; 不存在返回False
        new_list.append(num)
print("去重后的列表为: ", new_list)

# 案例3: 完成如下需求:
# 1. 生成1-20的平方列表.
  # 方式一: 传统方式
num_list1 = []
for i in range(1,21):
    num_list1.append(i**2)
print("1-20的平方列表为: ", num_list1)
  #方式二: 列表推导式----->就是按照一定的规则快速生成一个列表的方法--->语法格式1: [要往列表中插入的值 for i in 序列/列表]
num_list2 = [i**2 for i in range(1,21)]
print("1-20的平方列表为: ", num_list2)
# 2.从如下数字列表中提取所有偶数,并计算其平方,组成新的列表.
  #列表推导式----->就是按照一定的规则快速生成一个列表的方法--->语法格式2: [要往列表中插入的值 for i in 序列/列表 if 条件]
num_list3 = [12, 32, 45, 77, 80, 92, 33, 57, 97, 98, 110, 111, 122]
num_list4 = [i**2 for i in num_list3 if i % 2 == 0]
print(num_list4)

