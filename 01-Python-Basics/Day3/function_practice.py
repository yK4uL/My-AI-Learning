scores = [40, 50, 55, 60, 45]
#定义函数 calculate_average(scores)
#参数 scores 接收一个成绩列表
#使用 sum() 和 len() 计算平均分
#使用 return 返回平均分
#在函数外调用函数，并打印结果
def calculate_average(scores):
    average=sum(scores)/len(scores)
    return average

avg=calculate_average(scores)
print('平均分：',avg)
if avg>=60:
    print('平均成绩及格')
else:
    print('平均成绩不及格')