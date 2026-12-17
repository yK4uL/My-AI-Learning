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
        self.score=score

        Student.count+=1

    def introduce(self):
        print('大家好，我叫',self.name)

    def show_score(self):
        print(self.name,'的成绩是：',self.score)

    def update_score(self,new_score):
        if not Student.check_score(new_score):
            raise ValueError('成绩必须在0到100之间！')

        self.score=new_score
        print(self.name,'的成绩已更新为：',self.score)


student1=Student('小明',18,85)
student2=Student('小红',19,92)
student3=Student("小张",18,88)

student1.introduce()
student1.show_score()
print(student1.name)
print(student1.age)
print(student1.score)

student2.introduce()
student2.show_score()
print(student2.name)
print(student2.age)
print(student2.score)

try:
    student1.update_score(95)
    student1.update_score(150)
except ValueError as e:
    print('更新失败：',e)

student1.show_score()

print(student1.school)
print(student2.school)
print(Student.school)

Student.school='北京大学'
print(student1.school)
print(student2.school)
print(Student.school)

student1.school='复旦大学'
print('student1:',student1.school)
print('student2:',student2.school)
print('student3:',student3.school)
print('Student:',Student.school)

del student1.school
print('student1:',student1.school)
print('student2:',student2.school)
print('Student:',Student.school)

print('当前学生总人数：',Student.count)

student4=Student("小李",20,90)
print('当前学生总人数：',Student.count)

student1.count=100
print("student1:", student1.count)
print("student2:", student2.count)
print("Student:", Student.count)

Student.show_count()

Student.change_school('北京大学')
print(student1.school)
print(student2.school)
print(Student.school)

print(Student.check_score(85))
print(Student.check_score(150))

student1.update_score(95)
try:
    student1.update_score(150)
except ValueError as e:
    print('更新失败：',e)
