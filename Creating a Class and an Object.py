class Student:
    def __init__(self, name, number, age, branch, college):
        self.name = name
        self.number = number
        self.age = age
        self.branch = branch
        self.college = college


student_1 = Student("adityadeepak", "B6", 22, "ECE", "Anurag")
print(f"His name is {student_1.name}, number is {student_1.number}, age is {student_1.age} years old, "
      f"branch is {student_1.branch}, and college is {student_1.college}")
