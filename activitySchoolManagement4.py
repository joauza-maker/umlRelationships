class Person:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    def get_age(self):
        return self._age

class Student(Person):
    def __init__(self, name, age):
        super().__init__(name, age)
    
    def study(self):
        print(f"{self.name} is studying")

class Teacher(Person):
    def __init__(self, name, age):
        super().__init__(name, age)
    
    def teach(self):
        print(f"{self.name} is teaching")

teacher1 = Teacher("Mona", 30)

print(f"Name: {teacher1.name}")
print(f"Age : {teacher1._age}")
teacher1.teach()
