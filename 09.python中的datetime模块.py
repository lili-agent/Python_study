from datetime import datetime, timedelta #从datetime模块中导入datetime和timedelta类

#1.获取当前日期和时间
current_time = datetime.now()
print(type(current_time))
print(f"当前时间是：{current_time}")

#2.格式化日期和时间: 使用strftime()方法可以将datetime对象格式化为字符串的时间格式
date_time = current_time.strftime("%Y年%m月%d日-%H时%M分%S秒")
print(f"格式化后的当前时间是：{date_time}")

#3.解析日期和时间: 使用strptime()方法可以将字符串解析为datetime对象
date="2026-01-01 12:28:01"
print(type(date))
result = datetime.strptime(date, "%Y-%m-%d %H:%M:%S")
print(f"解析后的日期时间是：{result}")
print(type(result))

#4.使用timedelta类: timedelta类可以进行日期间隔的计算
date1 = datetime(2020, 1, 1, 12, 28, 1)
date2 = datetime(2020, 12, 28, 12, 29, 1)
date_diff = date2 - date1
print(f"日期间隔是：{date_diff}")

current_datetime = datetime.now()
future_datetime = current_datetime + timedelta(days=60)
print(f"60天后的日期是：{future_datetime}")

#5.比较日期: 可以直接比较datetime对象来判断日期的先后顺序
date3 = datetime(2026,9,1)
date4 = datetime(2026,9,10)
if date3 > date4:
    print(f"{date3}晚于{date4}")
elif date3 < date4:
    print(f"{date3}早于{date4}")
else:
    print(f"{date3}等于{date4}")

#6.获取日期和时间的部分信息: 可以使用datetime对象的属性来获取日期和时间的各个部分
cdt = datetime.now()
print(f"年: {cdt.year}年")
print(f"月: {cdt.month}月")
print(f"日: {cdt.day}日")
print(f"时: {cdt.hour}时")
print(f"分: {cdt.minute}分")
print(f"秒: {cdt.second}秒")
