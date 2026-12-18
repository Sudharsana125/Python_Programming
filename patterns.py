for i in range(5):
    for j in range(i):
        print("*", end =" ")
    print()

for i in range(4):
    for j in range(4-i):
        print('*', end=' ')
    print()


i = 1
while i <= 5:
    j = 5
    while j >= i:
        print("*", end = " ")
        j = j - 1
    print()
    i = i+1


