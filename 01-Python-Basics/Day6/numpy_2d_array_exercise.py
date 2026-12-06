import numpy as np
scores = np.array([
    [85, 90, 88],
    [92, 86, 95],
    [78, 89, 82]
])

#获取前两名学生的全部成绩。
print(scores[0:2,:])
#获取所有学生的数学和 Python 成绩（前两列）。
print(scores[:,0:2])
#获取小红和小张的 Python、英语成绩（后两行、后两列）
print(scores[1:3,1:3])