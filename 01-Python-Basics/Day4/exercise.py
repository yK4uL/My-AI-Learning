import os
with open('text1.txt','w',encoding='utf-8') as f:
    f.write('我的名字是yK4uL\n')
    f.write('我正在学习Python\n')
    f.write('我的目标是成为算法大师\n')

print('文件写入成功！')
print('文件真实路径：',os.path.abspath('text1.txt'))