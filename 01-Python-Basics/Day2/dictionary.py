student = {
    "name": "Tom",
    "age": 20,
    "major": "计算机科学",
    "score": 90
}

#输出学生姓名
print(student['name'])

#将学生年龄修改为 21
student['age']=21

#添加一个新字段 "city"，值为 "Tokyo"
student['city']='Tokyo'

#删除 "major" 字段
del student['major'] #或者用student.pop('major')

#判断 "score" 是否存在，如果存在，输出 "成绩信息存在"
if 'score' in student:
    print('成绩信息存在')