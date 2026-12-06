scores = [45, 60, 75, 90, 55, 88]

# 定义及格人数，初始值为0
pass_nums=0

# 使用for循环遍历成绩
for score in scores:
    # 判断成绩是否及格
    if score>=60:
        print(score,'及格')
        # 及格人数加1
        pass_nums+=1
    else:
        print(score,'不及格')

# 输出及格人数
print('及格人数：',pass_nums)