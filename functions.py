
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

