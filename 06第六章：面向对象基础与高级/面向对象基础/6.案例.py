"""
采用面向对象的编程思想,完成教务管理系统的开发.教务管理系统可以管理在校学生的成绩信息,通过控制台菜单与用户交互,具体功能如下:
1. 添加学生成绩: 根据输入的学生姓名、语文成绩、数学成绩、英语成绩，记录在系统中。
    1.1 输入学生的姓名、语文成绩、数学成绩、英语成绩
    1.2 检查学生姓名是否已经存在，如果学生不存在，再添加（存在则不添加）
    1.3 验证成绩范围（0-100分）
    1.4 创建学生对象并添加到系统
2. 修改学生成绩：根据输入的学生姓名，修改对应的学生成绩。
    2.1 输入要修改的学生姓名
    2.2 根据姓名查找该学生，显示该生当前成绩信息
    2.3 输入新的语文、数学、英语成绩
    2.4 更新学生成绩数据
3. 删除学生成绩：根据输入的学生姓名，删除对应的学生成绩
4. 查询指定学生成绩：根据输入的学生姓名，查找对应的学生成绩，并输出
    4.1 输出格式为："姓名：张三 | 语文：85 | 数学：90 | 英语：88 | 总分： 263"
5. 展示全部学生成绩：展示出系统中所有学生的成绩。
"""
#根据分析有两个类：学生类和教务系统类
#学生类
class Student:
    def __init__(self,name,chinese,math,english): #构建Student对象时传入的四个参数
        self.name = name
        self.chinese = chinese
        self.math = math
        self.english = english

    #"姓名：张三 | 语文：85 | 数学：90 | 英语：88 | 总分：263"
    def __str__(self):
        return f"姓名: {self.name} | 语文: {self.chinese} | 数学: {self.math} | 英语: {self.english} | 总分: {self.chinese + self.math + self.english}"

    #修改学生的成绩
    def update_score(self,chinese=None,math=None,english=None):
        if chinese is not None:
            self.chinese = chinese
        if math is not None:
            self.math = math
        if english is not None:
            self.english = english

#教务管理系统类
class EduManagement:
    #类属性
    system_version = "1.0"
    system_name = "教务管理系统"

    def __init__(self):
        self.student_list = []  #列表,记录的是[Student类的实例对象]  例: student_list = [ Student("张三",88,99,77), Student("李四",66,55,88) ]
                                #不是存["张三", 80, 90, 85]这种列表数据
                                #存的是完整学生对象，对象内部封装好了姓名和三科成绩
    #1.添加学生成绩
    def add_student(self):
        name = input("请输入学生姓名: ")
        #判断学生姓名是否存在,不存在则添加
        for s in self.student_list:
            # s 依次代表列表中每一个学生对象, 例: s = Student("张三",88,99,77)
            # s.name 访问该对象保存的姓名属性
            if s.name == name:
                print("该学生已存在,添加失败!")
                return

        chinese = float(input("请输入学生语文成绩: "))
        math = float(input("请输入学生数学成绩: "))
        english = float(input("请输入学生英语成绩: "))
        #判断分数是否在 0-100 之间
        if 0 <= chinese <= 100 and 0 <= math <= 100 and 0 <= english <= 100:
            stu = Student(name, chinese, math, english) # stu是临时变量，变量里保存着刚刚创建的 Student 实例对象的引用
            self.student_list.append(stu) #append(stu)作用：把这个 Student 实例对象，添加进 self.student_list 列表；
                                          #self.student_list 是 EduManagement 实例对象 的实例属性（列表容器）。
            #总结: 将 Student 的实例对象，存入【EduManagement类的实例】身上的 student_list 属性（列表）里。
            print("学生信息添加成功~")
        else:
            print("各科成绩必须在 0-100 之间!")

    #2.修改学生成绩
    def update_student(self):
        name = input("请输入要修改的学生姓名: ")
        #根据学生姓名找到该学生信息
        for s in self.student_list:
            if s.name == name:
                #显示该生当前成绩信息
                print(f"该生当前学生信息: {s}") #自动调用Student类中__str__魔法方法
                #输入新的语文、数学、英语成绩
                chinese = float(input("请输入修改后的语文成绩: "))
                math = float(input("请输入修改后的数学成绩: "))
                english = float(input("请输入修改后的英语成绩: "))
                #更新学生成绩数据
                # 判断分数是否在 0-100 之间
                if 0 <= chinese <= 100 and 0 <= math <= 100 and 0 <= english <= 100:
                    s.update_score(chinese,math,english)  #s是Student类的实例对象,可以调用其类中的方法
                    print("学生成绩修改成功~")
                    print(f"修改后的学生信息: {s}")
                    return  #return直接跳出 update_student() 整个方法
                            #如果不写这个 return：修改完学生之后，for循环还会继续遍历剩下的学生，毫无意义，浪费资源。
                else:
                    print("各科成绩必须在 0-100 之间!")
                    return
        print("未找到该学生,修改失败!")

    #3.删除学生成绩
    def delete_student(self):
        name = input("请输入要删除的学生姓名: ")
        for s in self.student_list:
            if s.name == name:
                self.student_list.remove(s)
                print("学生信息删除成功")
                return
        print("未找到该学生,删除失败!")
    #4.查询指定学生成绩
    def query_student(self):
        name = input("请输入要查询的学生姓名: ")
        for s in self.student_list:
            if s.name == name:
                print(f"该学生信息: {s}")
                return
        print("未找到该学生,查询失败!")
    #5.展示全部学生成绩
    def show_student(self):
        for s in self.student_list:
            print(s)

    # 运行系统(制作控制台菜单与用户交互)
    def run(self):
        print(f"欢迎使用教务管理系统,版本为: {EduManagement.system_version}")

        while True:
            print()
            print("# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #")
            print("1.添加学生成绩  2.修改学生成绩  3.删除学生成绩  4.查询指定学生成绩  5.展示全部学生成绩  6.退出系统")
            print("# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #")
            print()
            choice = int(input("请输入功能编号(1-6): "))
            match choice:
                case 1:
                    self.add_student()
                case 2:
                    self.update_student()
                case 3:
                    self.delete_student()
                case 4:
                    self.query_student()
                case 5:
                    self.show_student()
                case 6:
                    print("BYE~BYE~")
                    break
                case _:
                    print("操作错误,请重新输入")


#测试
if __name__ == "__main__":
    edu_management = EduManagement() #创建EduManagement()类的实例对象
    edu_management.run()

