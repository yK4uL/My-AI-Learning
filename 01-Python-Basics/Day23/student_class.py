class Student:

    school = '清华大学'

    def __init__(self, name, score,course):
        self.name = name
        self.__score = score
        self.course=course

    @classmethod
    def change_school(cls, new_school):
        cls.school = new_school
        print("学校已修改为：", cls.school)
        
    @property
    def score(self):
        return self.__score

    @score.setter
    def score(self, new_score):
        if 0 <= new_score <= 100:
            self.__score = new_score
        else:
            print("成绩必须在0到100之间")

    @staticmethod
    def is_valid_score(score):
        return 0 <= score <=100

#继承
class GraduateStudent(Student):
    def __init__(self,name,score,research_field):
        super().__init__(name,score)
        self.research_field=research_field

    def show_info(self):
        print('研究生姓名：',self.name)
        print('成绩：',self.score)
        print('研究方向：',self.research_field)



student1 = Student("小明", 85)

print('初始成绩：',student1.score)

student1.score = 95
print('修改后成绩：',student1.score)

student1.score=150
print('最终成绩：',student1.score)

student1 = Student("小明", 85)
student2 = Student("小红", 95)

#修改前
print(student1.school)
print(student2.school)

Student.change_school('北京大学')

#修改后
print(student1.school)
print(student2.school)

student1.change_school("复旦大学") #仍然指向类
print(student1.school)
print(student2.school)

print(Student.is_valid_score(85))
print(Student.is_valid_score(150))
print(Student.is_valid_score(-10))


graduate = GraduateStudent("小明", 95, "人工智能")
graduate.show_info()

#验证继承关系，判断一个对象是否属于某个类，或者是否属于该类的子类
print(isinstance(graduate,Student))
print(isinstance(graduate,GraduateStudent))
