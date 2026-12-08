"""
案例1:根据提供的班级学生的选课情况完成如下要求:
1.找出同时选修了法语和艺术的学生
2.找出同时选修了所有四门课程的学生
3.找出选修了足球,但是没有选修篮球的学生
4.统计每一个学生选修的课程数量
"""
#选修足球学生名单
football_set = {"王林", "曾牛", "徐立国", "遁天", "天运子", "韩立", "历飞雨", "乌丑", "紫灵"}
#选修篮球学生名单
basketball_set = {"张轶", "墨居仁", "王林", "姜老道", "曾牛", "王蝉", "韩立", "天运子", "李化元", "历飞雨", "云露"}
#选修法语学生名单
french_set = {"许木", "王卓", "十三", "虎咆", "姜老道", "天运子", "红蝶", "历飞雨", "韩立", "曾牛"}
#选修艺术学生名单
art_set = {"遁天", "天运子", "韩立", "虎咆", "姜老道", "紫灵"}

#1.找出同时选修了法语和艺术的学生(intersection)
  #方式一:
print(f"同时时选修了法语和艺术的学生为 :{french_set.intersection(art_set)}")
  #方式二: "&" --> 交集
print(f"同时时选修了法语和艺术的学生为 :{french_set & art_set}")
#2.找出同时选修了所有四门课程的学生(intersection)
  #方式一:
same1 = football_set.intersection(basketball_set).intersection(french_set).intersection(art_set)
print(f"同时选修了所有四门课程的学生为: {same1}")
  #方式二:
same2 = football_set & basketball_set & french_set & art_set
print(f"同时选修了所有四门课程的学生为: {same2}")
#3.找出选修了足球,但是没有选修篮球的学生(football_set.difference(basketball_set))
  #方式一:
print(f"选修了足球,但是没有选修篮球的学生为: {football_set.difference(basketball_set)}")
  #方式二: "-" ---> 差集
print(f"选修了足球,但是没有选修篮球的学生为: {football_set - basketball_set}")
  #方式三:集合推导式 ---> 快速构建集合  语法: {要往集合中添加的数据 for s in set1 if 条件}
fb_set = { s for s in football_set if s not in basketball_set }
print(f"选修了足球,但是没有选修篮球的学生为: {fb_set}")
#4.统计每一个学生选修的课程数量
#4.1 获取到学生名单
  #方式一:
student_set1 =  football_set.union(basketball_set).union(french_set).union(art_set)
print(f"学生名单为: {student_set1}")
  #方式二:  "|" ---> 并集
student_set2 = football_set | basketball_set | french_set | art_set
print(f"学生名单为: {student_set2}")
#4.2 获取每一个学生选修的课程数量
student_list = [*football_set, *basketball_set, *french_set, *art_set]
for s in student_set1:
    print(f"{s} 选修了 {student_list.count(s)} 门课程")
