# 案例1: 邮箱格式验证:用户输入一个邮箱,验证邮箱格式是否正确(包含一个@和至少一个.),如果输入正确,
#                  输出"邮箱格式正确",否则输出"邮箱格式错误".(目前简化校验,后面会学正则表达式校验)
email = input("请输入邮箱: ")
if email.count('@') == 1 and email.count('.') >= 1:
    print("邮箱格式正确")
else:
    print("邮箱格式错误")
#方式二: in运算符---->判断指定子串是否存在字符串中,存在返回True,否则返回False
email = input("请输入邮箱: ")
if email.count('@') == 1 and "." in email:
    print("邮箱格式正确")
else:
    print("邮箱格式错误")

"""
练习1: 输入一个字符串,判断字符串是否是回文(两边对称).
    黄山落叶松叶落山黄
    上海自来水来自海上
"""
s = input("请输入字符串: ")
s1 = s[0::1]
print(f"正序字符串: {s1}")
s2 = s[-1::-1]
print(f"逆序字符串: {s2}")
if s1 == s2:
    print(f"'{s}'是回文")
else:
    print(f"'{s}'不是回文")

#练习2: 将用户输入的10个字符串,反转后全部转换为大写,然后记录在列表中,最后将列表内容,遍历输出出来.
num_list = []#空列表
for i in range(1,11):
    s = input(f"请输入第{i}个字符串: ")
    s_reverse = s[-1::-1]#字符串切片反转
    su = s_reverse.upper()#转大写赋给新的字符串
    num_list.append(su)
print(f"列表为: {num_list}")
for m in num_list:
    print(m)


