import sqlite3

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students_v2(
    id INTEGER PRIMARY KEY,
    student_no TEXT UNIQUE,
    name TEXT,
    score INTEGER,
    class_name TEXT
)
""")

#插入一名学生，并让数据库自动生成 id
try:
    cursor.execute(
        """
        INSERT INTO students_v2(student_no,name,score,class_name) 
        VALUES(?,?,?,?)
        """,
        ('001026','小红',95,'二班')
    )

    conn.commit()
    print('学生信息添加成功！')
except sqlite3.IntegrityError:
    print('添加失败：该学号已经存在！')

cursor.execute("SELECT * FROM students_v2")
print(cursor.fetchall())

cursor.execute("PRAGMA table_info(students_v2)")
columns = cursor.fetchall()

for column in columns:
    print(column)

#事务回滚实验
try:
    cursor.execute("""
    INSERT INTO students_v2 (student_no,name,score,class_name)
    VALUES (?,?,?,?)
""",('001027','小李',88,'三班'))
    
    cursor.execute("""
    INSERT INTO students_v2 (student_no,name,score,class_name)
    VALUES (?,?,?,?)
""",('001025','小王',80,'三班'))

    conn.commit()
    print('两条学生信息均添加成功！')
except sqlite3.IntegrityError:
    conn.rollback()
    print('添加失败，事务已回滚！')

#函数可以接收数据库游标 cursor，执行 SQL 查询，再把查询结果返回给调用者
#查询所有学生
def get_all_students(cursor):
    cursor.execute("SELECT * FROM students_v2")
    students = cursor.fetchall()
    return students

#调用函数，获取所有学生
students = get_all_students(cursor) #把数据库游标传递给函数
print('所有学生信息：',students)

#根据学号查询学生
def get_student_by_no(cursor,student_no):
    cursor.execute("SELECT * FROM students_v2 WHERE student_no = ?",
                   (student_no,))
    student = cursor.fetchone()
    return student

#调用函数，根据学号查询
student = get_student_by_no(cursor,'009999')
if student is not None:
    print('找到学生：',student)
else:
    print('没有找到该学生！')

#新增学生
def add_student(cursor,student_no,name,score,class_name):
    cursor.execute("""
    INSERT INTO students_v2 (student_no,name,score,class_name)
    VALUES (?,?,?,?)
    """,
    (student_no,name,score,class_name)
    )
    return cursor.rowcount

#调用新增学生函数
try:
    added_count = add_student(cursor,'001029','小赵',91,'三班')
    if added_count > 0:
        conn.commit()
        print('学生添加成功！')
    else:
        print('学生添加失败！')
except sqlite3.IntegrityError:
    conn.rollback()
    print('添加失败：该学号已经存在！')
except sqlite3.Error as e:
    conn.rollback()
    print('数据库操作失败：',e)
#sqlite3.IntegrityError：专门处理唯一约束等完整性错误。
#sqlite3.Error：处理其他SQLite数据库错误。

#查询并验证新增结果
students = get_all_students(cursor)
print('当前所有学生：',students)

#修改学生成绩
def update_student_score(cursor,student_no,new_score):
    cursor.execute(
        """
        UPDATE students_v2
        SET score = ?
        WHERE student_no = ?
        """,
        (new_score,student_no)
        )
    return cursor.rowcount

#修改小张的成绩
try:
    updated_count = update_student_score(cursor,'009999',95)

    if updated_count > 0:
        conn.commit()
        print('学生成绩修改成功！')
    else:
        print('没有找到该学生，无需修改！')
except sqlite3.Error as e:
    conn.rollback()
    print('修改失败：',e)

#查询并验证修改结果
students = get_all_students(cursor)
print('修改后的学生信息：',students)

#删除学生
def delete_student(cursor,student_no):
    cursor.execute(
        """
        DELETE FROM students_v2
        WHERE student_no = ?
        """,
        (student_no,)
    )
    return cursor.rowcount

#删除小张
try:
    deleted_count = delete_student(cursor,'00999')

    if deleted_count > 0:
        conn.commit()
        print('学生删除成功！')
    else:
        print('没有找到该学生，无需删除！')
except sqlite3.Error as e:
    conn.rollback()
    print('删除失败：',e)

#验证删除结果
students = get_all_students(cursor)
print('删除后的学生信息：',students)

cursor.close()
conn.close()