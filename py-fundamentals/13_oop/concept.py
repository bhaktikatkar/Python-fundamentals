# Day 13 - Object-Oriented Programming


#Creating a class and object
class Student:
    name = "Bhakti"

s1 = Student()
print(s1.name)


#Constructor and self keyword
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

s1 = Student("Bhakti", 95)
s2 = Student("Shruti", 90)

print(s1.name, s1.marks)
print(s2.name, s2.marks)


#Creating a method inside a class
class Student:
    def __init__(self, name):
        self.name = name

    def welcome(self):
        print("Welcome", self.name)

s1 = Student("Bhakti")
s1.welcome()


#Class and instance attributes
class Student:
    college = "MGM University"

    def __init__(self, name):
        self.name = name

s1 = Student("Bhakti")

print(s1.name)
print(s1.college)


# Static method
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

print(Calculator.add(10, 20))


#Single inheritance
class Parent:
    def display(self):
        print("Parent class")

class Child(Parent):
    def show(self):
        print("Child class")

c1 = Child()
c1.display()
c1.show()


# Multilevel inheritance
class Grandparent:
    def method1(self):
        print("Grandparent")

class Parent(Grandparent):
    def method2(self):
        print("Parent")

class Child(Parent):
    def method3(self):
        print("Child")

c1 = Child()
c1.method1()
c1.method2()
c1.method3()


#Multiple inheritance
class Father:
    def skill1(self):
        print("Coding")

class Mother:
    def skill2(self):
        print("Drawing")

class Child(Father, Mother):
    pass

c1 = Child()
c1.skill1()
c1.skill2()


# 9. Using super()
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, marks):
        super().__init__(name)
        self.marks = marks

s1 = Student("Bhakti", 95)
print(s1.name, s1.marks)


# Encapsulation
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

account = BankAccount(5000)
print(account.get_balance())


# Polymorphism
class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

for animal in [Dog(), Cat()]:
    animal.sound()


# Method overriding
class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        print("Bark")

d1 = Dog()
d1.sound()


# Abstraction
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def area(self):
        return 10 * 5

r1 = Rectangle()
print(r1.area())


# Real-world example
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

e1 = Employee("Bhakti", 30000)

print("Name:", e1.name)
print("Annual Salary:", e1.annual_salary())