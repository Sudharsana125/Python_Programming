num = list(map(int, input("Enter a number: ").split()))
count = 0
for num in num:
    if num % 2 == 0:
        print("odd")
    count = count + 1
    else:
    print("even")
    count = count + 1