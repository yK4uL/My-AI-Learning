# 查询所有学生
def get_all_students(cursor):
    cursor.execute("SELECT * FROM students_v2")
    students = cursor.fetchall()
    return students


# 根据学号查询学生
def get_student_by_no(cursor, student_no):
    cursor.execute(
        "SELECT * FROM students_v2 WHERE student_no = ?",
        (student_no,)
    )
    student = cursor.fetchone()
    return student


# 新增学生
def add_student(cursor, student_no, name, score, class_name):
    cursor.execute(
        """
        INSERT INTO students_v2 (student_no, name, score, class_name)
        VALUES (?, ?, ?, ?)
        """,
        (student_no, name, score, class_name)
    )
    return cursor.rowcount


# 修改学生成绩
def update_student_score(cursor, student_no, new_score):
    cursor.execute(
        """
        UPDATE students_v2
        SET score = ?
        WHERE student_no = ?
        """,
        (new_score, student_no)
    )
    return cursor.rowcount


# 删除学生
def delete_student(cursor, student_no):
    cursor.execute(
        """
        DELETE FROM students_v2
        WHERE student_no = ?
        """,
        (student_no,)
    )
    return cursor.rowcount