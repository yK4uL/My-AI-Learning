import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# 数据
names = ['小明', '小红', '小张', '小李']
scores = [87, 91, 83, 92]

days = ['周一', '周二', '周三', '周四', '周五']
temperatures = [18, 20, 19, 23, 25]

#第一个图：柱状图
plt.subplot(2,2,1)
bars=plt.bar(names,
             scores,
             color=['#FFC0CB', '#FFB6C1', '#F4A7B9', '#E6A8D7'])
plt.bar_label(bars,fmt='%.2f')
plt.title('学生成绩')

#第二个图：折线图
plt.subplot(2,2,2)
plt.plot(days,
         temperatures,
         color='hotpink',
         linestyle='--',
         marker='o')
plt.title('一周气温')

#第三个图：饼图
plt.subplot(2,2,3)
plt.pie([40,30,10,20],
        labels=['可回收物','厨余垃圾','有害垃圾','其他垃圾'],
        colors=['#FFC0CB', '#FFB6C1', '#F4A7B9', '#E6A8D7'],
        autopct='%.2f%%',
        startangle=40,
        explode=[0.1,0,0,0],
        shadow=True,
        labeldistance=1.15,
        pctdistance=0.65)
plt.title('垃圾分类占比')

#第四个图：散点图
plt.subplot(2,2,4)
plt.scatter([1,2,3,4,5],
            [55,60,70,80,90],
            color='pink',
            s=40,
            alpha=0.4)
plt.title('学习时间与成绩')

#自动调整布局
plt.tight_layout()

#显示图表
plt.show()