class Person:
    def __init__(self, age=0):
        self.__age = age

    def get_age(self):
        return self.__age

    def set_age(self, new_age):
        self.__age = new_age
        if new_age < 0:
            raise ValueError("Invalid age")

p1 = Person()
p1.set_age(25)
print(p1.get_age())
p1.set_age(-5)