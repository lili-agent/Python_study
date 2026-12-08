"""
开发一个教务管理系统,在该系统中可以维护和管理学员的成绩信息,具体要求如下:
1. 添加学生信息: 根据提示录入学生姓名、语文、数学、英语成绩，录入完整保存到系统中。
2. 修改学生信息: 要求输入要修改的学生姓名，然后再提示输入语文、数学、英语成绩，输入完成后修改学员信息。
3. 删除学生信息: 要求输入要删除的学生姓名，根据姓名删除学生信息。
4. 查询学生信息: 要求输入要查询的学生姓名，根据姓名查询学生信息并输出。
5. 列出所有学生: 遍历所有学生信息并输出。
6. 统计班级成绩: 统计班级语文、数学、英语成绩的最高分、最低分、平均分，以及语文、数学、英语最高分和最低分的学员姓名。
7. 退出系统。
"""
# 结构: system_dict = { "name1" : {"语文" : 60 , "数学" : 78.9 ,"英语" : 90.1} , "name2" : {...}}
system_dict = {}
print("欢迎进入教务管理系统")
while True:
    print("""
########教务管理系统########
#      1.添加学生信息      #
#      2.修改学生信息      #
#      3.删除学生信息      #
#      4.查询学生信息      #
#      5.列出所有学生      #
#      6.统计班级成绩      #
#      7.退出系统         #
#########################
    """)
    choice = int(input("请输入要选择的操作(1-7): "))
    match choice:
        case 1:  #添加学生信息: 根据提示录入学生姓名、语文、数学、英语成绩，录入完整保存到系统中。
            while True:
                name = input("请输入学生的姓名: ")
                if name in system_dict:
                    print("该学生已存在于该系统中,请重新输入")
                    continue
                else:
                    c_score = float(input("请输入该学生的语文成绩: "))
                    m_score = float(input("请输入该学生的数学成绩: "))
                    e_score = float(input("请输入该学生的英语成绩: "))
                    system_dict[name] = {"语文" : c_score, "数学" : m_score, "英语" : e_score }
                    print(system_dict)
                while True:
                    choice1 = int(input("请输入是否继续录入学生信息,是请输入1,否请输入2: "))
                    if choice1 != 1 and choice1 != 2:
                        print("输入错误,请输入1或2")
                        continue
                    else:
                        break
                if choice1 == 1:
                    continue
                else:
                    break
        case 2:  #修改学生信息: 要求输入要修改的学生姓名，然后再提示输入语文、数学、英语成绩，输入完成后修改学员信息。
            while True:
                new_name = input("请输入要修改的学生的姓名: ")
                if new_name not in system_dict:
                    print("该学生不存在于该系统中,请重新输入")
                    continue
                else:
                    new_c_score = float(input("请输入该学生的新的语文成绩: "))
                    new_m_score = float(input("请输入该学生的新的数学成绩: "))
                    new_e_score = float(input("请输入该学生的新的英语成绩: "))
                    system_dict[new_name] = {"语文" : new_c_score, "数学" : new_m_score, "英语" : new_e_score }
                    print(f"修改后的学生信息为: {system_dict}")
                    while True:
                        choice2 = int(input("请输入是否继续修改学生信息,是请输入1,否请输入2: "))
                        if choice2 != 1 and choice2 != 2:
                            print("输入错误,请输入1或2")
                            continue
                        else:
                            break
                    if choice2 == 1:
                        continue
                    else:
                        break
        case 3:  #删除学生信息: 要求输入要删除的学生姓名，根据姓名删除学生信息。
            while True:
                del_name = input("请输入要删除的学生的姓名: ")
                if del_name not in system_dict:
                    print("该学生不存在于该系统中,请重新输入")
                    continue
                else:
                    del system_dict[del_name]
                    print(f"删除后的学生信息为: {system_dict}")
                    break
        case 4:  #查询学生信息: 要求输入要查询的学生姓名，根据姓名查询学生信息并输出。
            while True:
                name = input("请输入要查询的学生的姓名: ")
                if name not in system_dict:
                    print("该学生不存在于该系统中,请重新输入")
                    continue
                else:
                    score = system_dict[name]
                    print(f"学生姓名: {name}, 语文: {score["语文"]}, 数学: {score["数学"]}, 英语: {score["英语"]}")
                    break
        case 5:  #列出所有学生: 遍历所有学生信息并输出。
            for name,score in system_dict.items():
                print(f"学生姓名: {name}, 语文: {score.get("语文")}, 数学: {score.get("数学")}, 英语: {score.get("英语")}")
        case 6:  #统计班级成绩: 统计班级语文、数学、英语成绩的最高分、最低分、平均分，以及语文、数学、英语最高分和最低分的学员姓名。
            if not system_dict:
                print("系统中暂无学生信息，请先添加学生 ~")
                continue
            #初始化统计变量
            chinese_score = []
            math_score = []
            english_score = []
            #收集成绩,计算语文数学英语的最高分和平均分
            for name,score in system_dict.items():
                chinese_score.append(score["语文"])
                math_score.append(score["数学"])
                english_score.append(score["英语"])
            print(f"语文最高分:{max(chinese_score)},数学最高分:{max(math_score)},英语最高分:{max(english_score)}")
            print(f"语文最低分:{min(chinese_score)},数学最低分:{min(math_score)},英语最低分:{min(english_score)}")
            print(f"语文平均分:{sum(chinese_score)/len(chinese_score)},数学平均分:{sum(math_score)/len(math_score)},英语平均分:{sum(english_score)/len(english_score)}")
            #找出最高分,最低分的学生
            max_chinese_score_student = [name for name,score in system_dict.items() if score["语文"] == max(chinese_score)]
            max_math_score_student = [name for name,score in system_dict.items() if score["数学"] == max(math_score)]
            max_english_score_student = [name for name,score in system_dict.items() if score["英语"] == max(english_score)]
            min_chinese_score_student = [name for name,score in system_dict.items() if score["语文"] == min(chinese_score)]
            min_math_score_student = [name for name,score in system_dict.items() if score["数学"] == min(math_score)]
            min_english_score_student = [name for name,score in system_dict.items() if score["英语"] == min(english_score)]
            print(f"获得语文最高分的学生为: {max_chinese_score_student}, 语文最低分的学生为: {min_chinese_score_student}")
            print(f"获得数学最高分的学生为: {max_math_score_student}, 数学最低分的学生为: {min_math_score_student}")
            print(f"获得英语最高分的学生为: {max_english_score_student}, 英语最低分的学生为: {min_english_score_student}")
        case 7:
            print("BYE~BYE~")
            break
        case _:
            print("操作错误,请重新输入")


