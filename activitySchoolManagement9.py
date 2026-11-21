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

student1 = Student("Lina", 20)
teacher1 = Teacher("Mona", 30)
principal1 = Principal("Mr. X", 55)

people = [student1, teacher1, principal1]

for person in people:
    print(f"{person.role()}")
