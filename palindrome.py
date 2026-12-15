num = input("Enter a number: ")

reverse = num[::-1]

if num == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")