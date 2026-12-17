import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# 20名学生的考试成绩
scores = [
    56, 62, 65, 68, 70,
    72, 73, 75, 76, 78,
    80, 82, 83, 85, 86,
    88, 90, 92, 95, 98
]

#绘制直方图
plt.hist(scores,
         bins=10,
         color='pink',
         edgecolor='hotpink')

#设置标题和坐标轴
plt.title('学生考试成绩分布')
plt.xlabel('考试成绩')
plt.ylabel('学生人数')

#显示图表
plt.show()