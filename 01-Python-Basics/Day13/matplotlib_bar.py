import matplotlib.pyplot as plt
#设置中文字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

#学生姓名
names=['小明','小红','小张','小李']

#学生平均分
scores=[87.67,91.00,83.00,92.00]

#绘制柱状图
bars=plt.bar(names,
        scores,
        color=['#FFC0CB', '#FFB6C1', '#F4A7B9', '#E6A8D7'])

#在柱子上显示具体分数
plt.bar_label(bars,fmt='%.2f')

#设置标题
plt.title('Student Average Scores')

#设置横轴和纵轴名称
plt.xlabel('Name')
plt.ylabel('Average Score')

# 保存图片 #设置图片分辨率300DPI，较清晰
plt.savefig('student_scores_pink!.png',dpi=300)

plt.show()