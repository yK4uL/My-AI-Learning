import json

students={
    '01':{'name':'Tom','score':90},
    '02':{'name':'Amy','score':98}
}

with open('students.json','w',encoding='utf-8') as f:
    json.dump(students,f,ensure_ascii=False,indent=4)

print('学生数据保存成功！')

#最后输出的文件结果可以看到
#JSON 使用双引号表示字符串。
#Python 字典可以使用单引号或双引号。