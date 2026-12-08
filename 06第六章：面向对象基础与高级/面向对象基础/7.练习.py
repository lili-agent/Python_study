"""
采用面向对象的编程思想,开发一个购物车管理系统,实现商品信息的添加、修改、删除、查询功能。
系统使用自定义对象存储商品数据，通过控制台菜单与用户交互。具体功能如下：
    1.添加购物车:用户根据提示录入商品名称、以及该商品的价格、数量，保存该商品信息到购物车。
    2.修改购物车:要求用户输入要求改的购物车商品名称,然后再提示输入该商品的价格、数量，输入完成后修改该商品信息
    3.删除购物车：要求用户输入要删除购物车的名称，根据名称删除购物车中的商品
    4.查询购物车：将购物车中的商品信息展示出来，格式为："商品名称：xxx，商品价格：xxx，商品数量：xxx"
    5.退出购物车
"""
#商品类
class Goods:
    def __init__(self,name,price,num):
        self.name = name
        self.price = price
        self.num = num

    def __str__(self):
        return f"商品名称：{self.name}，商品价格：{self.price}，商品数量：{self.num}"

    def update(self,price = None,num = None):
        if price is not None:
            self.price = price
        if num is not None:
            self.num = num

#购物车系统类
class ShoppingCart:
    def __init__(self):
        self.goods_list = [] #空列表,接收商品类对象
    #1.添加购物车:用户根据提示录入商品名称、以及该商品的价格、数量，保存该商品信息到购物车。
    def add_goods(self):
        name = input("请输入要添加的商品名称: ")
        for s in self.goods_list:
            if s.name == name:
                print("该商品已存在")
                return
        price = float(input("请输入商品价格: "))
        num = int(input("请输入商品数量: "))
        self.goods_list.append(Goods(name,price,num))
        print("商品添加成功")
    #2.修改购物车:要求用户输入要求改的购物车商品名称,然后再提示输入该商品的价格、数量，输入完成后修改该商品信息
    def update_goods(self):
        name = input("请输入要修改的商品名称: ")
        for s in self.goods_list:
            if s.name == name:
                print(f"该商品信息为: {s}")
                price = float(input("请输入修改后的商品价格: "))
                num = int(input("请输入修改后的商品数量: "))
                s.update(price,num)
                print("商品修改成功")
                print(f"修改后的商品信息: {s}")
                return
        print("该商品不存在,修改失败")
    #3.删除购物车：要求用户输入要删除购物车的名称，根据名称删除购物车中的商品
    def delete_goods(self):
        name = input("请输入要删除的商品名称: ")
        for s in self.goods_list:
            if s.name == name:
                self.goods_list.remove(s)
                return
        print("该商品不存在,删除失败")
    #4.查询购物车：将购物车中的商品信息展示出来，格式为："商品名称：xxx，商品价格：xxx，商品数量：xxx"
    def show(self):
        for s in self.goods_list:
            print(s)
    #运行系统
    def run(self):
        print("欢迎使用购物车管理系统~")
        while True:
            print()
            print("# # # # # # # # # # # # # # # # # # # # # # # # # # # # # #")
            print("1.添加购物车  2.修改购物车  3.删除购物车  4.查询购物车 5.退出购物车")
            print("# # # # # # # # # # # # # # # # # # # # # # # # # # # # # #")
            print()
            choice = int(input("请输入功能编号(1-5): "))
            match choice:
                case 1:
                    self.add_goods()
                case 2:
                    self.update_goods()
                case 3:
                    self.delete_goods()
                case 4:
                    self.show()
                case 5:
                    print("BYE~BYE~")
                    break
                case _:
                    print("请输入正确指令(1-5) !")

#测试
if __name__ == "__main__":
    shop = ShoppingCart()
    shop.run()
