import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# 每天学习时间
study_hours = [1, 2, 3, 4, 5, 6, 7]

# 对应的考试成绩
scores = [55, 60, 65, 72, 78, 85, 92]

#绘制散点图
#s：控制散点大小
#alpha：控制散点透明度
plt.scatter(study_hours,
            scores,
            color='hotpink',
            s=100,
            alpha=0.5)

#设置标题和坐标轴
plt.title('学习时间与考试成绩的关系')
plt.xlabel('学习时间（小时）')
plt.ylabel('考试成绩（分）')

#显示图像
plt.show()