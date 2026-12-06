import pandas as pd

print('Pandas版本：',pd.__version__)
print('Pandas导入成功！')

data = {
    '姓名': ['小明', '小红', '小张', '小李'],
    '数学': [85, 92, 78, 90],
    'Python': [90, 86, 89, 95],
    '英语': [88, 95, 82, 91]
}

df=pd.DataFrame(data)
print(df)

print('前五行数据：')
print(df.head())

print('数据表形状：')
print(df.shape)

print('列名：')
print(df.columns)

print('数据类型：')
print(df.dtypes)

print(df['数学'])

print(df['Python'])

print(df[['数学','英语']])
#可以看到前两个输出有dtype，而最后没有，是因为前面都是一列数据
#在 Pandas 中，单独的一列属于 Series（一维数据结构）
#在 Pandas 中，多列组成的是 DataFrame（二维数据结构）
#DataFrame会以表格形式展示数据，因此不会在表格末尾显示一个统一的dtype
print(type(df['Python']))
print(type(df[['Python']]))