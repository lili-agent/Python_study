"""
1.定义一个函数,根据传入的分数,计算对应的分数等级并返回.
    分数 >= 90: A
    分数 >= 75: B
    分数 >= 60: C
    分数 < 60: D
"""
def grade_level(score):
    """
    根据传入的分数,计算对应的分数等级并返回
    :param score: 分数
    :return: 分数等级
    """
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 60:
        return "C"
    else:
        return "D"

print("分数等级为: ",grade_level(70))

"""
2.定义一个函数,用于判断一个字符串是否是回文串,返回bool值.
    把字符串反转,如果和原字符串相同就是回文串.(如:"level", "radar", "黄山落叶松叶落山黄")
"""
def hwc_judge(s):
    """
    判断一个字符串是否是回文串,返回bool值
    :param s: 字符串
    :return: bool值
    """
    if s[0::1] == s[-1::-1]:
        return True
    else:
        return False

print("'abcdef' 是不是回文串: ",hwc_judge("abcdef"))
print("'黄山落叶松叶落山黄' 是不是回文串: ",hwc_judge("黄山落叶松叶落山黄"))
print("'level' 是不是回文串: ",hwc_judge("level"))

#3.定义一个函数:完成时间转换功能,将传入的秒换转换为小时、分钟、秒 (1小时 = 60分钟 = 3600 秒)
def time_change(s):
    """
    完成时间转换功能,将传入的秒换转换为小时、分钟、秒
    :param s: 秒
    :return: 小时、分钟、秒
    """
    hour = 0
    minute = 0
    second = 0
    hour += s // 3600
    minute += s % 3600 // 60
    second += s % 60
    return hour, minute, second

hour,minute,second = time_change(7890)
print(f"7890秒转换后为: {hour}小时{minute}分钟{second}秒")

#4.定义一个函数: 根据传入的三角形三个边的边长,判定三角形的类型(等边,等腰,普通,或者不能构成三角形)
def triangle_type(a,b,c):
    if a + b > c and b + c > a and c + a > b:
        if a == b == c:
            return "该三条边构成的三角形是等边三角形"
        elif a == b or b == c or a == c:
            return "该三条边构成的三角形是等腰三角形"
        else:
            return "该三条边构成的三角形是普通三角形"
    else:
        return "该三条边构不成三角形"

print("3,4,5:",triangle_type(3,4,5))
print("5,5,9:",triangle_type(5,5,9))
print("3,3,3:",triangle_type(3,3,3))
print("4,8,20:",triangle_type(4,8,20))
