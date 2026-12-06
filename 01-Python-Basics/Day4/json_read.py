import json

with open('students.json','r',encoding='utf-8') as f:
    students=json.load(f)

print(students)

print('Tom的成绩：',students['01']['score'])
print('Amy的成绩：',students['02']['score'])