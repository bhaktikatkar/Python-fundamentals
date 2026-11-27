# Day 10 - Functions Practice


# Q1. Create a function that prints "Hello, Python!"
def hello():
    print("Hello, Python!")

hello()

#=====================================================================================================================
# Q2. Create a function that takes your name as an argument and prints a welcome message.
def welcome(name):
    print("Welcome", name)

welcome("Bhakti")

#==========================================================================================================
# Q3. Create a function that takes two numbers and prints their sum.
def add(a, b):
    print("Sum:", a + b)

add(10, 20)

#===================================================================================================================
# Q4. Create a function that returns the square of a number.
def square(number):
    return number * number

print("Square:", square(5))

#==============================================================================================================================
# Q5. Create a function that returns the cube of a number.
def cube(number):
    return number ** 3

print("Cube:", cube(3))

#================================================================================================================
# Q6. Create a function to check whether a number is even or odd.
def even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(even_odd(8))

#=============================================================================================================================
# Q7. Create a function that returns the largest of two numbers.
def largest(a, b):
    if a > b:
        return a
    else:
        return b

print("Largest:", largest(15, 25))

#=====================================================================================================================
# Q8. Create a function that takes three numbers and returns their average.
def average(a, b, c):
    return (a + b + c) / 3

print("Average:", average(10, 20, 30))

#============================================================================================================================
# Q9. Create a function with a default parameter for the country.
def student(name, country="India"):
    print(name, "is from", country)

student("Bhakti")
student("John", "USA")

#===========================================================================================================================
# Q10. Create a function that calculates the factorial of a number.
def factorial(number):
    result = 1
    for i in range(1, number + 1):
        result = result * i
    return result

print("Factorial:", factorial(5))


