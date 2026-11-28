# Day 11 - Recursion in Python


# 1. Basic recursion
def countdown(n):
    if n == 0:
        return
    print(n)
    countdown(n - 1)

countdown(5)

#=================================================================================================================
# 2. Print numbers from 1 to n
def print_numbers(n):
    if n == 0:
        return
    print_numbers(n - 1)
    print(n)

print_numbers(5)

#=====================================================================================================================
# 3. Factorial using recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))

#=====================================================================================================
# 4. Sum of first n natural numbers
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)

print(sum_numbers(5))

#======================================================================================================================
# 5. Fibonacci series using recursion
def fibonacci(n):
    if n == 0 or n == 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

for i in range(7):
    print(fibonacci(i))

#=======================================================================================================
# 6. Calculate power using recursion
def power(a, b):
    if b == 0:
        return 1
    return a * power(a, b - 1)

print(power(2, 4))

#===========================================================================================================
# 7. Reverse a string using recursion
def reverse_string(text):
    if len(text) == 0:
        return text
    return reverse_string(text[1:]) + text[0]

print(reverse_string("Bhakti"))

#================================================================================================
# 8. Sum of digits using recursion
def sum_digits(n):
    if n == 0:
        return 0
    return n % 10 + sum_digits(n // 10)

print(sum_digits(1234))

#===================================================================================================
# 9. Calculate sum of list elements
def list_sum(numbers):
    if len(numbers) == 0:
        return 0
    return numbers[0] + list_sum(numbers[1:])

print(list_sum([10, 20, 30, 40]))

#===========================================================================================================
# 10. Check palindrome using recursion
def palindrome(text):
    if len(text) <= 1:
        return True
    if text[0] != text[-1]:
        return False
    return palindrome(text[1:-1])

print(palindrome("madam"))