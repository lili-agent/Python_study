# 字符:文本世界的基本单位,一个字母、一个数字、一个标点符号、一个汉字等都是一个字符
# 定义字符串的三种方式
s1 = "Hello" #双引号定义
s2 = 'Python' #单引号定义
s3 = """
    Hello:
        欢迎大家进入Python
        !!!
""" #三引号定义多行字符串
print(s1)
print(s2)
print(s3)

print(type(s1))
print(type(s2))
print(type(s3))
print(isinstance(s1,str))
print(isinstance(s2,str))
print(isinstance(s3,str))

# 定义字符串 ---->It's very good
# 转义字符\'  \"  \n换行  \t按了Tab缩进
msg1 = 'It\'s very good'
print(msg1)
msg2 = "It's very good"
print(msg2)

print("\tHello:\n\t欢迎大家进入Python的学习!!!")