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

class Principal(Person):
    def __init__(self, name, age):
        super().__init__(name, age)
    
    def manage_school(self):
        print(f"{self.name} is managing the school")
    
    def role(self):
        return f"{self.name} is the principal"

class GuidanceCounselor(Person):
    def __init__(self, name, age):
        super().__init__(name, age)
    
    def assist_students(self):
        print(f"{self.name} is assisting students")
    
    def role(self):
        return f"{self.name} is the guidance counselor"

gc1 = GuidanceCounselor("Ms. Y", 40)

print(f"Name: {gc1.name}")
print(f"Age : {gc1._age}")
gc1.assist_students()
print(gc1.role())
