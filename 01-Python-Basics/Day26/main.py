import sqlite3


def main():
    print("学生管理系统启动！")

    conn = None

    try:
        conn = sqlite3.connect("school.db")
        cursor = conn.cursor()

        print("数据库连接成功！")

    except sqlite3.Error as e:
        print("数据库操作失败：", e)

    finally:
        if conn is not None:
            conn.close()
            print("数据库连接已关闭！")


if __name__ == "__main__":
    main()