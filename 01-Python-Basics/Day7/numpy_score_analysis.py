import numpy as np

scores = np.array([
    [85, 90, 88],
    [92, 86, 95],
    [78, 89, 82],
    [90, 95, 91]
])

# 输出数组形状
print(scores)
print('数组形状：',scores.shape)

# 计算每名学生的总分
print('每名学生的总分：',np.sum(scores,axis=1))

# 计算每名学生的平均分
print('每名学生的平均分：',np.mean(scores,axis=1))

#计算每门课程的总分
print('每门课程的总分：',np.sum(scores,axis=0))

#计算每门课程的平均分
print('每门课程的平均分：',np.mean(scores,axis=0))

#找出所有课程中最高的成绩
print('所有课程中最高的成绩：',np.max(scores))

#找出所有课程中最低的成绩
print('所有课程最低的成绩：',np.min(scores))

names = ['小明', '小红', '小张', '小李']

totals=np.sum(scores,axis=1)
averages=np.mean(scores,axis=1)

for i in range(len(names)):
    print(
        names[i],
        '总分：',totals[i],
        '平均分：',f'{averages[i]:.2f}'
    )

#这是我的第一次Git版本更新训练