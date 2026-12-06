scores = [80, 85, 90, 95, 88]

# 计算成绩数量
print('成绩数量：',len(scores))

# 计算总成绩
print('总成绩：',sum(scores))

# 计算平均成绩
avg=sum(scores)/len(scores)
print('平均成绩：',avg)

# 判断是否合格
print('是否合格:',end='')
if avg>=60:
    print('成绩合格')
else:
    print('需要继续努力')