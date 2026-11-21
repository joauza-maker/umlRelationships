from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self._age = age

    def get_age(self):
        return self._age
    
    @abstractmethod
    def role():
        pass

class Student(Person):
    def __init__(self, name, age):
        super().__init__(name, age)
    
    def study(self):
        print(f"{self.name} is studying")
    
    def role(self):
        return f"{self.name} is a student"

class Teacher(Person):
    def __init__(self, name, age):
        super().__init__(name, age)
    
    def teach(self):
        print(f"{self.name} is teaching")
    
    def role(self):
        return f"{self.name} is a teacher"

student1 = Student("Lina", 20)
teacher1 = Teacher("Mona", 30)

print(f"Name: {student1.name}")
print(f"Age : {student1._age}")
student1.study()
print(student1.role())

print(f"\nName: {teacher1.name}")
print(f"Age : {teacher1._age}")
teacher1.teach()
print(teacher1.role())
