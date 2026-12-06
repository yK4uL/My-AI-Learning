# 学生成绩管理系统（函数版）

students = {
    '01': {'name': 'Tom', 'score': 90},
    '02': {'name': 'Amy', 'score': 98}
}


# 1. 添加学生
def add_student(students):
    s_id = input('请输入学号：')
    name = input('请输入姓名：')
    score = float(input('请输入成绩：'))

    students[s_id] = {
        'name': name,
        'score': score
    }

    print('添加成功！')

def query_student(students):
    s_id=input('请输入要查询的学号：')

    if s_id in students:
        print('学号：',s_id)
        print('姓名：',students[s_id]['name'])
        print('成绩：',students[s_id]['score'])
    else:
        print('查询失败，该学生不存在！')

def update_score(students):
    s_id=input('请输入需要修改成绩的学号：')

    if s_id in students:
        score=float(input('请输入新的成绩：'))
        students[s_id]['score']=score
        print('修改成功！')
    else:
        print('修改失败，该学生不存在！')

def delete_student(students):
    s_id=input('请输入要删除的学号：')

    if s_id in students:
        del students[s_id]
        print('删除成功！')
    else:
        print('删除失败，该学生不存在')

def calculate_average(students):
    if len(students)==0:
        print('当前没有学生数据！')

    total=0
    for student in students.values():
        total+=student['score']

    average=total/len(students)

    print('当前学生人数：',len(students))
    print('平均成绩：',average)

# 主程序
while True:
    print('\n===== 学生成绩管理系统 =====')
    print('1. 添加学生')
    print('2. 查询学生')
    print('3. 修改成绩')
    print('4. 删除学生')
    print('5. 统计平均分')
    print('6. 退出程序')

    choice = input('请输入你的选择：')

    if choice == '1':
        add_student(students)

    elif choice == '2':
        query_student(students)

    elif choice == '3':
        update_score(students)

    elif choice == '4':
        delete_student(students)

    elif choice == '5':
        calculate_average(students)

    elif choice == '6':
        print('程序已退出')
        break

    else:
        print('其他功能暂未完成')