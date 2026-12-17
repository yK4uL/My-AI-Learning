import pandas as pd

data = {
    '姓名': ['小明', '小红', '小张', '小李'],
    '数学': [85, 92, 78, 90],
    'Python': [90, 86, 89, 95],
    '英语': [88, 95, 82, 91]
}

df = pd.DataFrame(data)

print(df)

print('Python最高分：',df['Python'].max())

print('英语最低分：',df['英语'].min())

print('每个学生的最低成绩：')
print(df[['Python','英语','数学']].min(axis=1))