"""
根据提供的学生成绩单,完成如下要求:
1.计算每个学生的总分、各科平均分，然后一并输出出来
2.统计各科成绩的最低分、最高分、平均分，并输出
3.查找成绩优秀（平均分大于90）的学生，并输出
成绩单如下:
学号          姓名          语文          数学          英语
S001         王林          85            92           78
S002         李慕婉        92            88           95
S003         十三          78            85           82
S004         曾牛          88            79           91
S005         周轶          95            96           89
S006         王卓          76            82           77
S007         红蝶          89            91           94
S008         许立国        75            69           82
S009         许木          86            89           98
S010         遁天          66            59           72
"""
students = (                  #元组嵌套,每一行数据相当于一个小元组
    ("S001","王林",85,92,78),
    ("S002","李慕婉",92,88,95),
    ("S003","十三",78,85,82),
    ("S004","曾牛",88,79,91),
    ("S005","周轶",95,96,89),
    ("S006","王卓",76,82,77),
    ("S007","红蝶",89,91,94),
    ("S008","许立国",75,69,82),
    ("S009","许木",86,89,98),
    ("S010","遁天",66,59,72)
)
# 1.计算每个学生的总分、平均分，然后一并输出出来 -----> {avg:.1f} :表示保留1位小数
print("学号\t\t姓名\t\t语文\t\t数学\t\t英语\t\t总分\t\t平均分")
#方式一:
# for s in students:  # students中的每一个小元组存储到变量s中
#     total = s[2] + s[3] + s[4]
#     avg = total / 3
#     print(f"{s[0]} \t {s[1]} \t {s[2]} \t {s[3]} \t {s[4]} \t {total} \t {avg:.1f}")
#方式二:元组解包 ----> id,name,chinese,math,english = s
for id,name,chinese,math,english in students:  #把小元组s解包赋值为5个变量
    total = chinese + math + english
    avg = total / 3
    print(f"{id} \t {name} \t {chinese} \t {math} \t {english} \t {total} \t {avg:.1f}")
print()
# 2.统计各科成绩的最低分、最高分、平均分，并输出
chinese = []
math = []
english = []
for i in students:
    a,b,*c = i   # 第一次: c = [85, 92, 78]
    chinese.append(c[0])
    math.append(c[1])
    english.append(c[2])
"""
  上面可以用列表推导式简化:
  chinese = [i[2] for i in students]
  math = [i[3] for i in students]
  english = [i[4] for i in students]
"""
print(f"语文成绩的最高分为: {max(chinese)} 最低分为: {min(chinese)} 平均分为: {sum(chinese)/len(chinese)}")
print(f"数学成绩的最高分为: {max(math)} 最低分为: {min(math)} 平均分为: {sum(math)/len(math)}")
print(f"英语成绩的最高分为: {max(english)} 最低分为: {min(english)} 平均分为: {sum(english)/len(english)}")

print()
# 3.查找成绩优秀（平均分大于90）的学生，并输出
print("优秀学生(平均分大于90)的成绩单如下:")
#方式一:
# for s in students:
#     total = s[2] + s[3] + s[4]
#     avg = total / 3
#     if avg > 90:
#         print(f"学号: {s[0]}, 姓名: {s[1]}, 平均分: {avg:.1f}")
#方式二:元组解包
for id,name,chinese,math,english in students:
    total = chinese + math + english
    avg = total / 3
    if avg > 90:
        print(f"学号: {id}, 姓名: {name}, 平均分: {avg:.1f}")

