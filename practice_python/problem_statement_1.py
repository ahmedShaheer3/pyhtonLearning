# Q1: Student Grade Calculator
# Write a class Student with:

# name and grades (list of numbers) as instance variables
# add_grade(grade) method
# average as a @property that returns the average of grades
# is_passing as a @property that returns True if average >= 50
# __repr__ showing Student(name='Shaheer', average=85.5)

# pythons = Student("Shaheer")
# s.add_grade(90)
# s.add_grade(85)
# s.add_grade(70)
# print(s.average)      # 81.67
# print(s.is_passing)   # True
# print(s)                  # Student(name='Shaheer', average=81.67)

class Student:
    # contruction method
    def __init__(self, name, grades = None):
        # assiging instance variables
        self.name = name
        self.grades = grades if grades is not None else []
        # this is private method to count the number of grades

    # this is a method to add a grade to the list of grades
    def add_grade(self,grade):
        # this is private method to count the number of grades
        return self.grades.append(grade)
# this is property method whihc is a getter method that returns the average of the grades
    @property
    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    @property
    def is_passing(self):
        return self.average >= 50
# this is repsresntaion methohd which is override the default representation of the object
    def __repr__(self):
        return f"Student(name={self.name}, average={self.average})"

student = Student("Shaheer")
student.add_grade(90)
student.add_grade(85)
student.add_grade(70)
print(student.average)
print(student.is_passing)
print(student) # this will print the representation of the object

# Student(name='Shaheer', average=81.67)