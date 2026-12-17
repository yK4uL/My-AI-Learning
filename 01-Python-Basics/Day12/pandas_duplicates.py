import pandas as pd

data = {
    '用户': ['小明', '小红', '小明', '小张'],
    '商品': ['手机', '电脑', '手机', '耳机'],
    '评分': [5, 4, 5, 3]
}

df = pd.DataFrame(data)

print(df)

#检查重复数据
print(df.duplicated())

#统计重复数据数量
print(df.duplicated().sum())

#删除重复数据
df_new=df.drop_duplicates()

print('删除重复数据后：')
print(df_new)

print('原始数据：')
print(df)

#只根据指定列判断重复
df_new=df.drop_duplicates(subset=['用户','商品'])
#subset 表示指定哪些列参与重复判断
print(df_new)

df_new=df.duplicated(subset=['用户','商品'])
print(df_new)