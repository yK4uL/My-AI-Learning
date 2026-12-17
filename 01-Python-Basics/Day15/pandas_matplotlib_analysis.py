import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif']=['Microsoft YaHei']
plt.rcParams['axes.unicode_minus']=False

data = {
    '姓名':['小明','小红','小张','小李'],
    '数学':[85,92,78,90],
    '英语':[88,95,82,86],
    'Python':[90,93,89,98]
}

df=pd.DataFrame(data)

print('====学生成绩表====')
print(df)

subject_avg=df[['数学','英语','Python']].mean()
print('\n====各科平均成绩====')
print(subject_avg)

best_subject = subject_avg.idxmax()
best_score = subject_avg.max()

print('\n====成绩最高的课程====')
print('课程：',best_subject)
print('平均分：',best_score)

colors=[]
for subject in subject_avg.index:
    if subject == best_subject:
        colors.append('#E75480')
    else:
        colors.append('#FFC0CB')

plt.figure(figsize=(8,5))

bars=plt.bar(subject_avg.index,
             subject_avg.values,
             color=colors)

plt.bar_label(bars,fmt='%.2f')

plt.title('各科平均成绩')
plt.xlabel('课程')
plt.ylabel('平均分')

plt.show()