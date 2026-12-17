import matplotlib.pyplot as plt

#设置中文字体
plt.rcParams['font.sans-serif']=['Microsoft YaHei']
plt.rcParams['axes.unicode_minus']=False

# 一周的日期
days = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']

# 每天的气温
temperatures = [18, 20, 19, 23, 25, 24, 27]

#绘制折线图
plt.plot(days,
         temperatures,
         color='hotpink',
         linestyle='-',
         marker='s')

#设置标题和坐标名称
plt.title('一周气温变化')
plt.xlabel('日期')
plt.ylabel('气温（℃）')

#显示图表
plt.show()