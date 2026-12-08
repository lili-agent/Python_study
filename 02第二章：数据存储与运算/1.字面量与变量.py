# 字面量的写法
print(100) #整数(int)
print(3.14) #浮点数/小数(float)
print(True) #布尔(bool)
print(False) #布尔(bool)
print("Hello Python") #字符串(str) 要加引号"
print(None) #空值(NoneType)

print(True + 1) #布尔类型本质属于整型,算术运算时True--1,False---0
print(False - 1)

# 变量:存储单个数据的容器 --->Python是动态类型语言,一个变量可以存放不同类似你给的数据(但是在项目文件中,推荐变量只存储一种类型的数据)
num = 1114.1
print(num)

num = num+1
print(num)

num = "OK"
print(num)

num = True
print(num)

a = False
print(a)

# 案例1
basis = 20.7 #基础播放量20.7万
incr = 50 #每一个月新增的播放量50万
print("未来第一个月的播放总量:",basis + incr)
print("未来第二个月的播放总量:",basis + incr + incr)

# 案例1升级 -- 一次性定义多个变量
basic, incr = 20.7,50
print("未来第一个月的播放总量:",basic + incr)
print("未来第二个月的播放总量:",basic + incr + incr)

# 案例2:现有2个变量,分别为:a = 10, b = 20,现在需要将两个变量值交换,然后输出到控制台.
a = 10
b = 20
c = a
a = b
b = c
print(a,b)

# 练习,现给3个变量: a = 100,b = 200,c = 300,现需要将3个值交换,将a,b,c的值分别赋给c,a,b,并输出
# 法1
a = 100
b = 200
c = 300
d = a #d = 100
a = b #a = 200
b = c #b = 300
c = d #c = 100
print(a,b,c)

# 法2
a,b,c = 100,200,300
c,a,b = a,b,c
print(a,b,c)

