def calculate_average(scores: list[float]) -> float:
    return sum(scores)/len(scores)


print(calculate_average([85.0, 90.0, 95.0]))


class Student:
    def __init__(self, name: str, score: float):
        self.name = name
        self.score = score

    def show_info(self) -> None:
        print(f"学生姓名：{self.name}")
        print(f"学生成绩：{self.score}")


def show_student(student: Student) -> None:
    student.show_info()


student1 = Student("小明", 90.0)
show_student(student1)

def show_score(score: float | None) ->str:
    if score is None:
        return '暂未录入成绩'
    else:
        return f'成绩：{score}'

print(show_score(90.0))
print(show_score(None))
print(show_score(0.0))

def add(a: int, b: int) -> int:
    return a + b

result = add(10, int("20"))
print(result)