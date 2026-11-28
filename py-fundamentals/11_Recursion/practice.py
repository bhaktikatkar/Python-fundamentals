# Day 11 - Recursion Practice


# Q1. Find the factorial of a number using recursion.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(6))  # Output: 720

#=========================================================================================
# Q2. Find the sum of first n natural numbers.
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)

print(sum_numbers(10))  # Output: 55

#=====================================================================================================
# Q3. Count the digits of a positive number using recursion.
def count_digits(n):
    if n < 10:
        return 1
    return 1 + count_digits(n // 10)

print(count_digits(12345))  # Output: 5

#==============================================================================================
# Q4. Find the nth Fibonacci number using recursion.
def fibonacci(n):
    if n == 0 or n == 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(7))  # Output: 13

#===============================================================================================
# Q5. Check whether a string is a palindrome using recursion.
def palindrome(text):
    if len(text) <= 1:
        return True
    if text[0] != text[-1]:
        return False
    return palindrome(text[1:-1])

print(palindrome("level"))  # Output: True