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

student1 = Student("Lina", 20)

print(f"Name: {student1.name}")
print(f"Age : {student1._age}")
student1.study()
