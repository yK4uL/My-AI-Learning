import pandas as pd

data3 = {
    '姓名': ['小明', '小红', '小张'],
    '年龄': ['18', '19', '未知']
}

df3 = pd.DataFrame(data3)

df3['年龄']=pd.to_numeric(
    df3['年龄'],
    errors='coerce'
)

print(df3)
print(df3.dtypes)
#因为这一列中同时存在数字和 NaN，Pandas
#通常会将整列转换为 float64，所以整数显示成了浮点数