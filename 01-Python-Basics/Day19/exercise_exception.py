name=input('请输入学生姓名：')

try:
    score=float(input('请输入学生成绩：'))

    if score < 0 or score > 100:
        raise ValueError('成绩必须在0到100之间！')

except ValueError as e:
    if str(e) == '成绩必须在0到100之间！':
        print('成绩错误：',e)
    else:
        print('输入错误：请输入有效数字！')

else:
    print('录入成功！')
    print('学生姓名：',name)
    print('学生成绩：',score)

finally:
    print('学生成绩录入程序结束')