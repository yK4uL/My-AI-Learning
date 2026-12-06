import numpy as np

scores = np.array([
    [85, 90, 88],
    [92, 86, 95],
    [78, 89, 82]
])

print('小红的Python成绩：',scores[1,1])
print('小红的全部成绩：',scores[1,:])
print('所有学生的数学成绩：',scores[:,0])
print('整个数组的形状：',scores.shape)

print('所有学生的英语成绩：',scores[:,2])
print('小明的全部成绩：',scores[0,:])
print('小张的数学成绩：',scores[2,0])