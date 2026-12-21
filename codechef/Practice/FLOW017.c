

T = int(input())
for _ in range(T):
    a,b,c = map(int,input().split())
    arr = sorted([a,b,c])
    print(arr[1])
