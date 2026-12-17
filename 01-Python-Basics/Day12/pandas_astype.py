import pandas as pd

data2 = {
    '姓名': ['小明', '小红', '小张'],
    '年龄': ['18', '19', '20']
}

df2 = pd.DataFrame(data2)

print("转换前：")
print(df2)
print(df2.dtypes)

# 将年龄转换为整数
df2['年龄']=df2['年龄'].astype(int)

print('转换后：')
print(df2.dtypes)

print('年龄总和：',df2['年龄'].sum())