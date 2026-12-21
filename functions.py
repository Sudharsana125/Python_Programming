def sumofevery(num):
    total = 0
    while num>0:
        digit = num % 10
        total = total + digit
        num = num // 10
    return total

def sum_of(number):
    total = 0
    for num in number:
        total = total + sumofevery(num)
    return total
number = list(map(int,input().split()))
print(sum_of(number))






def sumofdigi(nums):
    total = 0
    for num in nums:
        total = total + num
    return total
nums = list(map(int,input().split()))
print(sumofdigi(nums))



nums= list(map(int,input().split()))
total = 0
for num in nums:
    total = total +num
print(total)

def sumofeve(numbers):
    total = 0
    for num in numbers:
        if num % 2 != 0:
            sums= num ** 3
            total = total + sums
    return total
numbers = list(map(int,input().split()))
print(sumofeve(numbers))

def all_num(numbers):
    total = 0
    for num in numbers:
        total = total + num
    return total
numbers = list(map(int,input().split()))
print(all_num(numbers))

def add_num(a,b):
    result = a + b
    return result
a = int(input())
b = int(input())
print(add_num(a,b))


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

