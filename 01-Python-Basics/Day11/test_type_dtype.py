import pandas as pd

data = {
    '姓名': ['小明', '小红', '小张', '小李'],
    '数学': [85, 92, None, 90],
    'Python': [90, None, 89, 95],
    '英语': [88, 95, 82, None]
}

df=pd.DataFrame(data)

print(type(df))
print(type(df['数学']))
print(df['数学'].dtype)
print(df['数学'].mean())