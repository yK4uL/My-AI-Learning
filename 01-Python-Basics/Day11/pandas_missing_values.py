import pandas as pd

data = {
    '姓名': ['小明', '小红', '小张', '小李'],
    '数学': [85, 92, None, 90],
    'Python': [90, None, 89, 95],
    '英语': [88, 95, 82, None]
}

df = pd.DataFrame(data)

print(df)

#检查缺失值
print(df.isnull())

print(df.notnull())

print(df['数学'].isnull())

#统计缺失值数量
print(df.isnull().sum())

#删除缺失值
df_new=df.dropna()

print('删除缺失值后的数据：')
print(df_new)

print('原始数据：')
print(df)

#直接修改原数据
df_backup=df.copy()
df.dropna(inplace=True)
print(df)

df=df_backup.copy()

#填充缺失值
df_filled=df.fillna(0)
print(df_filled)

df['数学']=df['数学'].fillna(60)
print(df)