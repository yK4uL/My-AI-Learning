class Student:
    def __init__(self, name, course):
        self.name = name
        self.course=course

    def show_info(self):
        print('学生姓名：',self.name)
        print('课程名称：',self.course.course_name)
        print('课程学分：',self.course.credit)

    #魔术方法（Magic Method）
    def __str__(self):
        return f"学生姓名：{self.name}，课程名称：{self.course.course_name}，课程学分：{self.course.credit}"

    def __repr__(self):
        return f"Student(name={self.name!r}, course={self.course.course_name!r}, credit={self.course.credit!r})"

    #对象比较
    def __eq__(self, other):
        return (
            self.name == other.name
            and self.course.course_name == other.course.course_name
            and self.course.credit == other.course.credit
        )


class CourseList:
    def __init__(self,courses):
        self.courses=courses

    def __len__(self):
        return len(self.courses)

#组合
class Course:
    def __init__(self,course_name,credit):
        self.course_name=course_name
        self.credit=credit



course1 = Course("Python编程", 3)
student1 = Student("小明", course1)

student1.show_info()

print(student1)
print(repr(student1))

my_course=CourseList(['Python','数学','英语','机器学习'])

print(len(my_course))

course1 = Course("Python编程", 3)
student1 = Student("小明", course1)
course2 = Course("Python编程", 3)
student2 = Student("小明", course2)
course3 = Course("Python编程", 3)
student3 = Student("小红", course3)

print(student1 == student2)
print(student1 == student3)