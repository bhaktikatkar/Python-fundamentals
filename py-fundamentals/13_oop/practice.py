# Day 13 - Object-Oriented Programming Practice


#1.Create a Student class to display name and marks.
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(self.name, self.marks)

s1 = Student("Bhakti", 95)
s1.display()

#================================================================================================
# 2.Create a Rectangle class to calculate area.
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

r1 = Rectangle(10, 5)
print("Area:", r1.area())

#====================================================================================================================
# 3.Demonstrate inheritance using Person and Student classes.
class Person:
    def introduce(self):
        print("I am a person")

class Student(Person):
    def study(self):
        print("I am learning Python")

s1 = Student()
s1.introduce()
s1.study()

#===========================================================================================================
# 4.Demonstrate encapsulation using a BankAccount class.
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def get_balance(self):
        return self.__balance

account = BankAccount(5000)
account.deposit(1000)
print("Balance:", account.get_balance())

#================================================================================================================
# 5.Demonstrate polymorphism using different classes.
class Python:
    def language(self):
        print("Python is used for Data Science")

class SQL:
    def language(self):
        print("SQL is used for database management")

for obj in [Python(), SQL()]:
    obj.language()