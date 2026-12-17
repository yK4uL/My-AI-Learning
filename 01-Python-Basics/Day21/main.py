from student_tools import student_utils
from student_tools.student_utils import calculate_average, get_level,get_max_score

student_name='小明'
scores=[85,90,95]

average=calculate_average(scores)
level=get_level(average)
max_score=get_max_score(scores)

print('学生姓名：',student_name)
print('各科成绩',scores)
print('平均成绩：',average)
print('成绩等级：',level)
print('最高成绩：',max_score)

print(dir(student_utils))
help(student_utils.calculate_average)