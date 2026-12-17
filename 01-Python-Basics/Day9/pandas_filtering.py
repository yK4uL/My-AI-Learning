import pandas as pd

data = {
    '姓名': ['小明', '小红', '小张', '小李'],
    '数学': [85, 92, 78, 90],
    'Python': [90, 86, 89, 95],
    '英语': [88, 95, 82, 91]
}

df = pd.DataFrame(data)

print(df)

result1=df[df['数学']<85]
print(result1)

result2=df[df['Python']>90]
print(result2)

print('====找出数学成绩大于 80 分，并且 Python 成绩大于 90 分的学生====')
result3=df[(df['Python']>90) & (df['数学']>80)]
print(result3)

print('====找出数学成绩大于 80 分，或者 Python 成绩大于 90 分的学生====')
result4=df[(df['Python']>90) | (df['数学']>80)]
print(result4)

print('查询小红的完整成绩')
result5=df[df['姓名']=='小红']
print(result5)