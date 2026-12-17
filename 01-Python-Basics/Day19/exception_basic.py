#异常处理
try:
    num1=float(input('请输入第一个数字：'))
    num2=float(input('请输入第二个数字：'))

    result=num1/num2


except ZeroDivisionError:
    print('错误：除数不能为0') 

except ValueError:
    print('错误：请输入有效的数字')

#以下写法可以捕获多个异常
except (ValueError,ZeroDivisionError):
    print('输入不合法，请重新输入')

else:
    print('计算成功！')
    print('计算结果：',result)

finally:
    print('程序执行结束')

#主动抛出异常
score = float(input("请输入学生成绩："))

if score<0 or score>100:
    raise ValueError('成绩必须在0到100之间')

print('成绩录入成功！')

#捕获自己主动抛出的异常
try:
    score = float(input('请输入学生成绩：'))

    if score<0 or score>100:
        raise ValueError('成绩必须在0到100之间')

    print('成绩录入成功！')

except ValueError as e:
    print('输入错误：',e)
#这里的 e 就像一个容器，接收具体的异常信息。不同原因产生的异常，里面的信息也不同

print('程序执行结束！')