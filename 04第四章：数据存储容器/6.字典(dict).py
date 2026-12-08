"""
现实中的字典:
    通过[字/词语],找到对应的[解释]
    每个[字/词语]对应一个解释,[字/词语]是不能重复的
Python中的字典(dict),里面存储的是键值对(key: value)类型的数据,可以根据键(key)找到对应的值(value),
相当于根据[字/词语]找到对应的解释
"""
"""
字典: 使用键值对(key:value)来存数数据,每一个键都对应一个值,通过键(key)可以快速找到对应的值(value)
特点: 键值对(key:value)存储、键（key）不能重复、可修改
#定义字典
字典名称 = {key:value, key:value, key:value,...}
#定义空字典
字典名称 = {}
字典名称 = dict()

#根据key值获取value
变量 = 字典名称[key]

注意: 字典(dict)中的value可以是任意类型的数据,而key不能为可变类型(如: 不能为 列表list、集合set、字典dict)
"""
# 字典(dict)---->key不能重复(如果重复,后面的值会覆盖前面的值)
dict1 = {"王林":680, "李慕婉":608, "徐立国":580, "韩立":688}
print(dict1)
print(type(dict1))

# key必须得是不可变类型(str,int,float,tuple),不能是 list、set、dict
dict2 = {0:680, 1.5:608, (1,2):580, "韩立":688}
print(dict2)

#访问
v = dict1["李慕婉"] #获取值
print(v)
dict1["李慕婉"] = 670 #修改值
print(dict1)
#------------------------------字典dict 常用操作----------------------------------
"""
类型:                    操作:                                 含义:                               样例:
添加              字典名称[key] = value               往指定字典中添加key-value键值对            dict1["涛哥"] = 688
删除              字典名称.pop(key)               删除字典中指定的key,并返回key对应的value值       score = dict1.pop("涛哥")
                  del 字典名称[key]                      删除字典中指定的键值对                 del dict1["涛哥"]
修改              字典名称[key] = value                修改字典中指定的key对应的值               dict1["小智"] = 658
查询              字典名称[key]                             根据key获取value                  dict1["涛哥"]
                　字典名称.get(key)                         根据key获取value                  dict1.get("涛哥")
                  字典名称.keys()                           获取所有的key                     dict1.keys()
                  字典名称.values()                         获取所有的value                   dict1.values()
                  字典名称.items()                      获取所有的key-value键值对              dict1.items()
"""
dict1 = {"王林":670, "李慕婉":608, "许立国":580, "韩立":688}
print(dict1)

#添加 - key不存在就是添加
dict1["涛哥"] = 550
print(dict1)

#修改 - key存在就是修改
dict1["涛哥"] = 620
print(dict1)

#查询
print(dict1["涛哥"]) #根据key获取value        key不存在时抛出 KeyError
print(dict1.get("涛哥")) #根据key获取value    key不存在时返回 None

print(dict1.keys()) #获取所有的key
print(dict1.values()) #获取所有的value
print(dict1.items()) #获取所有的键值对 key:value

#删除
score = dict1.pop("许立国")
print(score)
print(dict1)

del dict1["韩立"]
print(dict1)

#遍历
for k in dict1.keys():
    print(f"{k} : {dict1[k]}")

for k,v in dict1.items(): #在items里面一个小的item就是一个元组
    print(f"{k} : {v}")
