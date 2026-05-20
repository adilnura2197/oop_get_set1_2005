class Student:
    def __init__(self, fullname, grade):
        self.fullname = fullname
        self.__grade = grade

    @property
    def grade(self):
        return self.__grade

    @grade.setter
    def grade(self, new_grade):
        self.__grade = new_grade


s = Student('Ali Valiyev', 4)

res = s.grade
print(res)

s.grade = 5
print(s.grade)
