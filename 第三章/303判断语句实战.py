import random

num = random.randint(1,10)

guess_num = int(input("输入你要猜的数字："))
if guess_num == num:
    print("恭喜你，猜对了")
else:
    if guess_num > num:
        print("你猜大了")
    else:
        print("你猜小了")
        guess_num = int(input("请重新输入你要猜的数字："))
        if guess_num == num:
            print("恭喜你，猜对了")
        else:
            if guess_num > num:
                print("你猜大了")
            else:
                print("你猜小了")
                guess_num = int(input("请重新输入你要猜的数字："))
                if guess_num == num:
                    print("恭喜你，猜对了")
                else:
                    if guess_num > num:
                        print("你猜大了")
                    else:
                        print("你猜小了")