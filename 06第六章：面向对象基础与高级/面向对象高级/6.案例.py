"""
某社区图书馆需要开发一个简单的图书管理系统。系统支持会员登录、图书借阅、图书归还等功能。系统中有两种类型的会员：
普通会员和vip会员，他们的结束权限不同。你需要使用面向对象编程的思想，设计并实现这个图书管理系统。
核心功能：
    1.会员登录：会员通过卡号和密码登录系统
    2.借书：会员可以借阅库存中有余量的图书
    3.还书：会员可以归还自己借阅的图书
    4.查看我的借阅：展示当前会员已经借阅的图书列表
    5.退出系统
借阅规则：
    1.普通会员最多可借3本
    2.vip会员最多可借 6+vip等级本  （vip等级，默认为1）
注意：
    1. 登陆成功（卡号和密码正确）后，才可以访问系统
    2. 图书库存不足，或当前会员借书数量达到最大借书量，不能再借新书
"""
from abc import ABC,abstractmethod
import json

#书籍类
class Book:
    def __init__(self,book_id,title,author,total_num):
        self.book_id = book_id      # 图书编号
        self.title = title          # 图书标题
        self.author = author        # 图书作者
        self.total_num = total_num  # 总数量
        self.__available_num = total_num    #可用数量

    def borrow_book(self): # 借书
        if self.__available_num > 0:
            self.__available_num -= 1
            return True
        else:
            return False

    def return_book(self): # 还书
        self.__available_num += 1
        return True

    def get_available_num(self): # 获取可用数量
        return self.__available_num


#抽象类: 是一种只能被继承,不能被直接实例化的类,作用就是规定了子类必须实现的方法,子类必须实现这些方法,才能被实例化
# Python中的抽象类,需要继承abc模块中的ABC类 ---> ABC : Abstract Base Class
#会员类
class Member(ABC):
    def __init__(self,member_id,name,password):
        self.member_id = member_id      # 会员编号
        self.name = name                # 会员姓名
        self.__password = password      # 会员密码
        self.__borrowed_books = []      # 已借阅的图书列表

    def borrow_book(self,book: Book): # 借书
        #判断当前会员借阅数量是否达到最大限制
        if len(self.__borrowed_books) >= self.get_max_books():
            print("借阅失败,您的借阅数量已达最大限制")
            return False

        #判断书籍是否可借阅
        if book.borrow_book():
            self.__borrowed_books.append(book)
            print(f"{self.name}已成功借阅{book.title}")
            return True
        else:
            print(f"借阅失败,图书{book.title}库存不足")
            return False

    def return_book(self,book: Book): # 还书
        #判断会员是否借阅过该图书
        if book in self.__borrowed_books:
            #还书
            book.return_book()
            self.__borrowed_books.remove(book)
            print(f"{self.name}已成功归还{book.title}")
        else:
            print(f"{self.name}未借阅过图书{book.title}")

    def get_password(self):
        return self.__password

    def get_borrowed_books(self):
        return self.__borrowed_books

    #获取会员最大借书量(需要在子类中实现)
    @abstractmethod
    def get_max_books(self) -> int: # 获取最大借书量
        pass

#普通会员类
class NormalMember(Member):
    def get_max_books(self): # 获取最大借书量
        return 3

#vip会员类
class VipMember(Member):
    def __init__(self,member_id,name,password,vip_level):
        super().__init__(member_id,name,password)
        self.vip_level = vip_level

    def get_max_books(self):
        return 6 + self.vip_level


#图书馆管理系统
class LibrarySystem:
    def __init__(self):
        self.books = {}  # 图书字典 ---> {"AI001": Book对象, "AI002": Book对象, ...}
        self.members = {} # 会员字典 ---> {"N001": Member对象, "N002": Member对象, ...}
        self.current_member: Member|None = None # 当前登录会员对象
        #加载数据(书籍,会员)
        self.load_books_data()
        self.load_members_data()

    def load_books_data(self):
        #加载data/books.json中的数据
        with open("data/books.json","r",encoding="utf-8") as f:
            books_data = json.load(f)
            for book in books_data:
                self.books[book["编号"]] = Book(book["编号"],book["标题"],book["作者"],book["数量"])
            print("加载书籍数据成功")

    def load_members_data(self):
        # 加载data/members.json中的数据
        with open("data/members.json", "r", encoding="utf-8") as f:
            members_data = json.load(f)
            for member in members_data:
                if member.get("会员等级"):
                    self.members[member["卡号"]] = VipMember(member["卡号"], member["姓名"], member["密码"],member["会员等级"])
                else:
                    self.members[member["卡号"]] = NormalMember(member["卡号"], member["姓名"], member["密码"])
            print("加载会员数据成功")

    def login(self):    # 登录
        while True:
            print("\n【登录】")
            member_id = input("请输入会员卡号: ")
            password = input("请输入会员密码: ")
            # 判断会员是否存在
            if member_id not in self.members:
                print("登录失败,会员不存在")
                continue
            else:
                member = self.members[member_id]
                if member.get_password() == password:
                    self.current_member = member
                    print(f"登陆成功,欢迎您,{member.name}!")
                    return True
                else:
                    print("登录失败,密码错误")
                    continue

    def borrow_book(self):
        #1.展示出当前图书馆的图书列表
        for book in self.books.values():
            print(f"编号:{book.book_id}, 标题:{book.title}, 作者:{book.author}, 总数:{book.total_num},可用:{book.get_available_num()}")
        #2.获取用户输入的图书编号,执行借书操作
        book_id = input("请输入要借阅的图书编号: ")
        if book_id in self.books.keys():
            book = self.books[book_id]
            if self.current_member.borrow_book(book):
                return
            else:
                print(f"借阅失败,图书{book.title}库存不足")
        else:
            print(f"图书{book_id}不存在")


    def return_book(self):
        #1.展示出当前会员的借阅列表
        borrowed_books_list = self.current_member.get_borrowed_books()
        print("【已借阅的图书列表：】")
        for book in borrowed_books_list:
            print(f"编号:{book.book_id}, 标题:{book.title}, 作者:{book.author}")
        #2.获取用户输入的图书编号,执行还书操作
        book_id = input("请输入要归还的图书编号: ")
        # 在已借阅列表中查找对应的 Book 对象
        for book in borrowed_books_list:
            if book.book_id == book_id:
                self.current_member.return_book(book)
                return
        print("还书失败,您未借阅过该图书")
        return


    def show_borrowed_books(self):
        borrowed_books_list = self.current_member.get_borrowed_books()
        if len(borrowed_books_list) > 0:
            print("【已借阅的图书列表：】")
            for book in borrowed_books_list:
                print(f"编号:{book.book_id}, 标题:{book.title}, 作者:{book.author}")
        else:
            print("您当前没有借阅任何图书")



    def run(self):
     if self.login():
         while True:
             print("\n1. 借阅图书")
             print("2. 还书图书")
             print("3. 查看借阅")
             print("4. 退出系统")

             choice = int(input("请选择操作(1-4): "))
             match choice:
                 case 1:
                    self.borrow_book()
                 case 2:
                    self.return_book()
                 case 3:
                    self.show_borrowed_books()
                 case 4:
                    print("谢谢使用,再见!")
                    break
                 case _:
                    print("无效操作,请重新选择")





if __name__ == "__main__":
    ls = LibrarySystem()
    ls.run()


