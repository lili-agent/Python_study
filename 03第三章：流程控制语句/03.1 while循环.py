# while循环: 打印10遍 "人生苦短,我用Python~"
i = 0
while i < 10:
    print("人生苦短,我用Python~")
    i += 1
else:                  # (else可有可无) 可以判断循环是否异常结束,如果异常结束,else里面的语句不会执行
    print("循环正常结束")

# 案例1: 计算1-100之间所有偶数的累加的和
num = 2
sum = 0
while num<=100:
    sum += num
    num += 2
print(f"1-100之间所有偶数累加的和为: {sum}")


