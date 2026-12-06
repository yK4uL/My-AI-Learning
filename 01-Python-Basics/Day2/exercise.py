scores = [80, 85, 90, 95, 88]

#在列表末尾添加一个成绩 92
scores.append(92)

#在列表第一个位置插入成绩 100
scores.insert(0,100)

#将列表中第一个成绩修改为 98
scores[0]=98

#删除成绩 85
scores.remove(85)

#输出最终的成绩列表
print(scores)

#输出最终成绩的数量
print(len(scores))