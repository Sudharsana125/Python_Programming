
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
