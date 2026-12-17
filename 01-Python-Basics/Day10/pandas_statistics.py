import pandas as pd

data = {
    '姓名': ['小明', '小红', '小张', '小李'],
    '数学': [85, 92, 78, 90],
    'Python': [90, 86, 89, 95],
    '英语': [88, 95, 82, 91]
}

df = pd.DataFrame(data)

print(df)

df['总分']=df['数学']+df['英语']+df['Python']

print(df)

df['平均分']=round(df[['数学','Python','英语']].mean(axis=1),2)
#df['平均分']=df[['数学','Python','英语']].mean(axis=1).round(2)也可以
print(df)

print('数学最高分：',df['数学'].max())

print('数学最低分：',df['数学'].min())

print('每个学生的最高成绩：')
print(df[['数学','Python','英语']].max(axis=1))

df['Python评价']=df['Python'].apply(lambda x:'及格' if x>=60 else '不及格')

print(df)