num = int(input())
result = 1
while num>=1:
    result = result * num
    num = num - 1
print(result)


n = int(input())
for i in range(n):
    for j in range(n-i):
        print("*", end= " ")
    print()

rows = int(input())
for i in range(1,rows+1):
    for j in range(i-1):
        print(" ", end= " ")
    for k in range(2* (rows - i) + 1):
        print("*", end = " ")

    print()

numbers = list(map(int,input().split()))
smallest = numbers[0]
for i in numbers:
    if i < smallest:
        smallest = i
print(smallest)



numbers = list(map(int, input().split()))
greatest= numbers[0]
for num in numbers:
    if num > greatest:
        greatest = num
print(greatest)


num = list(map(int, input("Enter the number; ").split()))

count =0
i = 0
while i < len(num):
    if num[i]%2==0:
        print(num[i])
    i+=1



num = list(map(int, input().split()))

count = 0
for num in num:
    if num%2==0:
        count += 1

print(count)
