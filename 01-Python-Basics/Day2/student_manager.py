# 学生成绩管理系统

students = {
    '01':{
        'name':'Tom',
        'score':90
    },
    '02':{
        'name':'Amy',
        'score':98
    }
}

while True:
    print("\n===== 学生成绩管理系统 =====")
    print("1. 添加学生")
    print("2. 查询学生")
    print("3. 修改成绩")
    print("4. 删除学生")
    print("5. 统计平均分")
    print("6. 退出程序")

    choice = input("请输入你的选择：")

    if choice == "1":
        print("你选择了添加学生")
        s_id=input('请输入学号：')
        name=input('请输入姓名：')
        score=float(input('请输入成绩：'))
        students[s_id]={
            'name':name,
            'score':score
        }
        print('添加成功！')
        print('当前学生数据：',students)

    elif choice == "2":
        print("你选择了查询学生")
        s_id=input('请输入你所查询的学号：')
        if s_id in students:
            print('学号：',s_id)
            print('姓名：',students[s_id]['name'])
            print('成绩：',students[s_id]['score'])
        else:
            print('查询失败')

    elif choice == "3":
        print("你选择了修改成绩")
        s_id=input('请输入需要修改成绩的学号：')
        score=float(input('请输入需要修改的分数：'))
        if s_id in students:
            students[s_id]['score']=float(score)
            print('修改成功！')
            print('当前学生数据：',students)
        else:
            print('修改失败')

    elif choice == "4":
        print("你选择了删除学生")
        s_id=input('请输入你要删除的学号：')
        if s_id in students:
            students.pop(s_id)
            print('删除成功！')
            print('当前学生数据：',students)
        else:
            print('删除失败')

    elif choice == "5":
        print("你选择了统计平均分")
        if len(students)>0:
            avg=sum(s['score'] for s in students.values())/len(students)
            print('所有学生的平均分：',avg)
        else:
            print('统计失败')

    elif choice == "6":
        print("程序已退出")
        break

    else:
        print("输入错误，请重新选择")