with open('text1.txt','r',encoding='utf-8') as f:
    content=f.read()
    print('全部内容：')
    print(content)

    f.seek(0)

    line=f.readline()
    print('第一行：')
    print(line)

    f.seek(0)

    lines=f.readlines() #readlines() 会保留每一行末尾的换行符
    print('所有行列表：')
    print(lines)

    f.seek(0)

    lines_1=f.readlines()
    print('所有行列表：')
for i in lines:
    print(i.strip())

with open('text1.txt','r',encoding='utf-8') as f:
    for line in f: #文件也属于可迭代对象
        print(line)
#我是计算机科学与技术的学生\n
#注意，这一行本身就带有一个换行符 \n,而 print() 默认也会在输出末尾添加一个换行符
#所以可以这样
with open('text1.txt','r',encoding='utf-8') as f:
    for line_1 in f:
        print(line_1.strip())