import numpy as np
scores = np.array([75, 82, 90, 68, 95, 88])
#1
print(scores[2])
print(scores[4])

scores[-1]=100
print('修改后：',scores)
#2
print(scores[1:3])
print(scores[3:6])
print(scores[:4])
print(scores[-1])