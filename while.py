
num = int(input("Enter the number: "))
reverse = 0

while num>0:
    digit = num % 10
    reverse = reverse*10 + digit
    num = num // 10
print(reverse)


num = input("Enter the num:")
reverse = ""
for digit in num:
    reverse = digit + reverse
print(reverse)

i = 1
count = 0
while i <=20:
    if i%2==0:
        count = count + 1
    i = i+1
print(count)




