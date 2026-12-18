n = input("Enter a number: ")

reverse = n[::-1]

print("Reversed number:", reverse)

def sum_of_digits(num):
    total = 0

    while num > 0:
        digit = num % 10
        total = total + digit
        num = num // 10

    return total
num = int(input("Enter the number: "))
print("Sum of digits:", sum_of_digits(num))

def is_palindrome(text):
    if text[::-1] == text:
        return "palindrome"
    else:
        return "Palindrome"
text = input("Enter the string: ")
print(is_palindrome(text))

def count_vowels(text):
    for char in text:
        if char in "aeiou":
             print(char)
text = input("Enter the text: ")
print(count_vowels(text))

def factorial(num):
    result = 1
    while num >= 1:
        result = result*num
        num = num - 1
    return result
num = int(input("Enter the number: "))
print(factorial(num))

def greatest(a,b):
    if a > b:
        return a
    else:
        return b
a = int(input("Enter the num:"))
b = int(input("Enter the number: "))
print(greatest(a,b))

def check_odd_even():
    if num % 2==0:
        return "Even"
    else:
        return "Odd"
num = int(input("Enter the number:"))
print(check_odd_even())

def square(a):
    return a*a
a = int(input("Enter the number: "))
print(square(a))

def welcome():
    return "welcome to python programming!"
print(welcome())

def add(a,b):
    return a+b
print(add(7,2))


def add():
    a = int(input("enter the value 1"))
    b = int(input("enter the value 2"))
    return a+b

print(add())

