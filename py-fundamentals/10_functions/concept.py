# Day 10 - Functions

# 1. Creating a simple function
def greet():
    print("Hello, Welcome to Python!")

greet()

#==========================================================================================================
# 2. Function with parameters
def greet_student(name):
    print("Hello", name)

greet_student("Bhakti")

#==================================================================================================================
# 3. Function with multiple parameters
def student_details(name, age):
    print("Name:", name)
    print("Age:", age)

student_details("Bhakti", 21)

#===================================================================================================================
# 4. Function with return statement
def add(a, b):
    return a + b

result = add(10, 20)
print(result)

#=========================================================================================================
# 5. Function to calculate square
def square(number):
    return number * number

print(square(5))

#=========================================================================================================
# 6. Function with default parameter
def welcome(name="Student"):
    print("Welcome", name)

welcome()
welcome("Bhakti")

#========================================================================================================
# 7. Function with keyword arguments
def introduce(name, branch):
    print(name, branch)

introduce(branch="Robotics and AI", name="Bhakti")

#==========================================================================================================
# 8. Function with multiple return values
def calculate(a, b):
    return a + b, a - b

addition, subtraction = calculate(20, 10)

print(addition)
print(subtraction)

#=========================================================================================================
# 9. Function with if-else
def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(check_even_odd(7))

#=========================================================================================================
# 10. Function with a loop
def print_numbers():
    for number in range(1, 6):
        print(number)

print_numbers()



