"""
案例:开发一个购物车管理系统,实现商品信息的添加、修改、删除、查询功能。系统使用字典结构存储商品数据，
     通过控制台菜单与用户交互。具体功能如下：
        1.添加购物车:用户根据提示录入商品名称、以及该商品的价格、数量，保存该商品信息到购物车。
        2.修改购物车:要求用户输入要求改的购物车商品名称,然后再提示输入该商品的价格、数量，输入完成后修改该商品信息
        3.删除购物车：要求用户输入要删除购物车的名称，根据名称删除购物车中的商品
        4.查询购物车：将购物车中的商品信息展示出来，格式为："商品名称：xxx，商品价格：xxx，商品数量：xxx"
        5.退出购物车
结构: shop_dict = {"Meta80": {"price: 6999, "num": 2), "鼠标": {...}}
"""
shop_dict = {}  # 空字典
print("欢迎使用购物车管理系统!")
while True:

    print("""########## 购物车系统 ##########
    #        1. 添加购物车          #
    #        2. 修改购物车          #
    #        3. 删除购物车          #
    #        4. 查询购物车          #
    #        5. 退出购物车          #
    ###############################
            """)
    num = int(input("请选择要执行的操作(1-5): "))
    match num:
        case 1: #添加购物车
            while True:
                goods_name = input("请输入商品名称: ")
                goods_price = float(input("请输入商品价格(元/个): "))
                goods_num = int(input("请输入商品数量(个): "))
                #如果商品存在,则不执行添加,提示信息
                if goods_name  in shop_dict:
                    print("该商品存在,请重新输入")
                else:
                    shop_dict[goods_name] = {"price": goods_price, "num": goods_num} #字典添加键值对
                    print(shop_dict)
                while True:
                   operaction = int(input("请输入要执行的操作:1.继续添加商品/2.退出至menu: "))
                   if operaction != 1 and operaction != 2:
                       print("请输入正确的指令1或2")
                   else:
                       break
                if operaction == 1:
                    continue
                else:
                    break
            print("-------------------------------------------------")
        case 2: #修改购物车
            new_name = input("请输入要修改的商品名称: ")
            if new_name not in shop_dict:
                print("购物车内无该商品")
            else:
                new_price = float(input("新价格(元/个): "))
                new_num = int(input("新数量(个): "))
                shop_dict[new_name] = {"price": new_price, "num": new_num}
                print("商品修改完毕")
                print(f"修改后的购物车为: {shop_dict}")
            print("-------------------------------------------------")
        case 3: #删除购物车
            del_name = input("请输入要删除的商品的名称: ")
            #如果商品不存在,则提示错误信息,去重新选择
            if del_name not in shop_dict:
                print("购物车内无该商品")
            else:
                del shop_dict[del_name]
                print("商品删除完毕")
                print(f"删除后的购物车为: {shop_dict}")
            print("-------------------------------------------------")
        case 4: #查询购物车shop_dict = {goods_name : {"price" : goods_price , "num": goods_num}}
            for k,v in shop_dict.items():  # k : goods_name     v : {"price": goods_price, "num": goods_num}
                print(f"商品名称: {k}, 商品价格: {v["price"]}, 商品数量: {v["num"]}")
            print("-------------------------------------------------")
        case 5: #退出购物车
            print("Bye~Bye~")
            break
        case _:
            print("请输入1-5的正确指令")

