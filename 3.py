class Course:
    def __init__(self, title, max_students):
        self.__title = title
        self.__students = []
        self.__max = max_students

    def add_student(self, name):
        if len(self.__students) < self.__max:
            self.__students.append(name)

    def remove_student(self, name):
        if name in self.__students:
            self.__students.remove(name)

    def get_students(self):
        return tuple(self.__students)
    

c = Course("Кибербезопасность", 2)
c.add_student("хаким")
c.add_student("ислам")
c.add_student("исмаил")

print(c.get_students())  

c.remove_student("хаким")
print(c.get_students())