class Student:
    school='清华大学'
    count=0

    @classmethod
    def show_count(cls):
        print('当前学生总人数：',cls.count)

    @classmethod
    def change_school(cls,new_school):
        cls.school=new_school

    @staticmethod
    def check_score(score):
        return 0<=score<=100

    def __init__(self,name,age,score):
        self.name=name
        self.age=age
        self.__score=score

        Student.count+=1

    def introduce(self):
        print('大家好，我叫',self.name)

    @property
    def score(self):
        return self.__score

    def show_score(self):
        print(self.name,'的成绩是：',self.__score)

    def update_score(self,new_score):
        if not Student.check_score(new_score):
            raise ValueError('成绩必须在0到100之间！')

        self.__score=new_score
        print(self.name,'的成绩已更新为：',self.__score)

class ExcellentStudent(Student):
    def __init__(self,name,age,score,scholarship):
        super().__init__(name,age,score)
        self.scholarship=scholarship

    def introduce(self):
        print('大家好，我叫',self.name)
        print('我的奖学金是：',self.scholarship)

class GraduateStudent(Student):
    def __init__(self,name,age,score,research_field):
        super().__init__(name,age,score)
        self.research_field=research_field

    def introduce(self):
        print('大家好，我叫',self.name)
        print('我的研究方向是：',self.research_field)

student1 = Student("小明", 18, 85)
student2 = ExcellentStudent("小红", 19, 98, 4000)
student3 = GraduateStudent("小李", 22, 92, "人工智能")

students = [student1, student2, student3]

for student in students:
    student.introduce()

print("===== 学生成绩管理 =====")

for student in students:
    student.show_score()

print("===== 修改学生成绩 =====")

student1.update_score(95)

print("===== 修改后的成绩 =====")

for student in students:
    student.show_score()

print("===== 学生人数统计 =====")

Student.show_count()

print("===== 测试非法成绩 =====")

try:
    student1.update_score(150)
except ValueError as e:
    print('成绩修改失败：',e)

student1.show_score()