import sqlite3

#连接数据库
conn = sqlite3.connect('school.db')
print('数据库连接成功！')

#创建游标
cursor=conn.cursor()

#创建学生信息表
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY,
    name TEXT,
    score INTEGER
)
""")

#插入一名学生
cursor.execute(
    "INSERT INTO students (name, score) VALUES (?, ?)",
    ("小红", 92)
)

#提交数据库操作
conn.commit()

print('学生信息表创建成功！')
# print('学生数据插入成功！')

#事务回滚实验
cursor.execute("UPDATE students SET score = ? WHERE id = ?",(95,1))

print('修改后（尚未提交）：',end=' ')
cursor.execute("SELECT * FROM students WHERE id = ?",(1,))
print(cursor.fetchone())

conn.rollback()

print('回滚后：',end=' ')
cursor.execute("SELECT * FROM students WHERE id = ?",(1,))
print(cursor.fetchone())

#事务提交实验
cursor.execute("UPDATE students SET score = ? WHERE id = ?",(90,1))

conn.commit()

cursor.execute("SELECT * FROM students WHERE id = ?",(1,))
print('提交后的学生信息：',cursor.fetchone())

#查询数据库中的所有数据表
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables=cursor.fetchall()
print('数据库中的数据表：',tables)

#查询学生数据
cursor.execute("SELECT * FROM students WHERE score >= ?",(80,))
students=cursor.fetchall()
print('成绩达到80分的学生：',students)

#排序
cursor.execute("SELECT * FROM students ORDER BY score DESC")
sorted_students=cursor.fetchall()
print('按照成绩从高到低排序：',sorted_students)

#要求：查询成绩达到80分的学生，并按照成绩从高到低排列
cursor.execute("SELECT * FROM students WHERE score >= 80 ORDER BY score DESC")
good_sorted_students=cursor.fetchall()
print('成绩达到80分的学生，并按照成绩从高到低排列：',good_sorted_students)

#统计数量
cursor.execute("SELECT COUNT(*) FROM students")
student_count=cursor.fetchone() #fetchall()获取全部查询结果,fetchone()获取一条查询结果
print('学生记录总数：',student_count[0])
#因为fetchone() 返回的是元组，[0]表示取出元组中的第一个元素，也就是数字3

#求和
cursor.execute("SELECT SUM(score) FROM students")
total_score=cursor.fetchone()
print('学生成绩总和：',total_score[0])

#计算平均值
cursor.execute("SELECT AVG(score) FROM students")
average_score=cursor.fetchone()
print('学生平均成绩：',average_score[0])

#查询最大值和最小值
cursor.execute("SELECT MAX(score) FROM students")
max_score=cursor.fetchone()
print('最高成绩：',max_score[0])

cursor.execute("SELECT MIN(score) FROM students")
min_score=cursor.fetchone()
print('最低成绩：',min_score[0])

#修改数据表结构
cursor.execute("PRAGMA table_info(students)")
columns=cursor.fetchall()

column_names=[column[1] for column in columns]

if "class_name" not in column_names:
    cursor.execute("ALTER TABLE students ADD COLUMN class_name TEXT")
    conn.commit()
    print('班级字段添加成功！')
else:
    print('班级字段已经存在，无需重复添加')

#修改已有数据
cursor.execute("UPDATE students SET class_name = ? WHERE id  = ?",
               ("一班",1))
cursor.execute("UPDATE students SET class_name = ? WHERE id = ?",
               ("一班",2))
cursor.execute("UPDATE students SET class_name = ? WHERE id = ?",
               ("二班",3))

if cursor.rowcount > 0:
    conn.commit()
    print('学生班级修改成功！')
else:
    print('没有找到该学生，无需修改')

#验证
cursor.execute("SELECT * FROM students")
updated_student=cursor.fetchall()
print('修改后的学生信息：',updated_student)

#统计每个班级的学生人数
cursor.execute("SELECT class_name,COUNT(*) FROM students GROUP BY class_name")
class_counts=cursor.fetchall()
print('各班级学生人数：',class_counts)

#统计每个班级的平均成绩
cursor.execute("SELECT class_name,AVG(score) FROM students GROUP BY class_name")
class_average=cursor.fetchall()
print('各班级平均成绩：',class_average)

#对分组结果进行筛选
cursor.execute("SELECT class_name,AVG(score) FROM students GROUP BY class_name HAVING AVG(score) >=85")
qualified_classes=cursor.fetchall()
print('平均成绩达到85分的班级：',qualified_classes)

#查询成绩达到80分的学生，按照班级分组，统计每个班级的平均成绩，只保留平均成绩达到85分的班级，并按照平均成绩从高到低排序
cursor.execute("SELECT class_name,AVG(score) FROM students WHERE score >= 80 GROUP BY class_name HAVING AVG(score) >= 85 ORDER BY AVG(score) DESC")
correct_data=cursor.fetchall()
print('达到要求的数据：',correct_data)

#查询准备删除的记录
cursor.execute("SELECT * FROM students WHERE id = ?",(3,))
student_to_delete = cursor.fetchone()
print('准备删除的学生：',student_to_delete)

#删除指定学生
cursor.execute("DELETE FROM students WHERE id = ?",(3,))

if cursor.rowcount > 0:
    conn.commit()
    print('学生记录删除成功！')
else:
    print('没有找到该学生，无需删除')

#验证删除结果
cursor.execute("SELECT * FROM students")
remaining_student=cursor.fetchall()
print('删除后的学生记录：',remaining_student)

#新建一个表
cursor.execute("""CREATE TABLE IF NOT EXISTS students_v2(
    id INTEGER PRIMARY KEY,
    student_no TEXT UNIQUE,
    name TEXT,
    score INTEGER,
    class_name TEXT
)""")

conn.commit()

#重新查询表结构
cursor.execute("PRAGMA table_info(students_v2)")
print(cursor.fetchall())

#关闭游标和数据库连接
cursor.close()
conn.close()