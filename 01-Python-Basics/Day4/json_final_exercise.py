import json

students = {
    '01': {'name': '小明', 'score': 95},
    '02': {'name': '小红', 'score': 88}
}

#保存数据
with open('students_1','w',encoding='utf-8') as f:
    json.dump(students,f,ensure_ascii=False,indent=4)

#读取数据
with open('students_1','r',encoding='utf-8') as f:
    new_students_1=json.load(f)

print(new_students_1)

for student_id,student in new_students_1.items():
    print('学号：',student_id)
    print('学生姓名：',student['name'])
    print('学生成绩：',student['score'])