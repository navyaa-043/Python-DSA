#access modifiers
'''class A:
    def __init__(self,name,age,gender):
        self.__name=name
        self._age=age
        self.gender=gender
a1=A("Navya",20,"Female")
print(a1.__name)
print(a1._age)
print(a1.gender)'''

class Animal:
    print("Animal sound")
class Dog(Animal):
    def sound(self):
        print("Woof")
class Cat(Animal):
    def sound(self):
        print("Meow")
        
