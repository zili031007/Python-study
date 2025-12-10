import random

num = random.randint(1, 100)

in_num = int(input("请输入你要才的数字："))
i = 1
while in_num != num:
    if in_num > num:
        print("你猜大了")
    else:
        print("你猜小了")
    i += 1
    in_num = int(input("请输入你要才的数字："))
print("你猜对了,你一共猜了%d次" % i)
print(f"你猜对了,你一共猜了{i}次")