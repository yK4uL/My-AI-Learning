import pandas as pd

data = {
    '姓名': ['小明', '小红', '小张'],
    '数学': [85, 92, 78]
}

df = pd.DataFrame(data)

print(df)

df_backup=df.copy()

df.sort_values('数学',ascending=False,inplace=True)
print(df)

df=df_backup
print(df)