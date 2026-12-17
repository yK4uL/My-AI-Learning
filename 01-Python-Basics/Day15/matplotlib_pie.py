import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# 垃圾类别
labels = ['可回收物', '厨余垃圾', '有害垃圾', '其他垃圾']

# 各类别数量
sizes = [40, 30, 10, 20]

#设置颜色
colors=['#FFC0CB', '#FFB6C1', '#F4A7B9', '#E6A8D7']

#绘制饼图
plt.pie(sizes,
        labels=labels,
        colors=colors,
        autopct='%1.1f%%',
        startangle=90,
        explode=[0.1,0,0,0],
        shadow=True)

#设置标题
plt.title('垃圾分类数量占比')

#显示图像
plt.show()