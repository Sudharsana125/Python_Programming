// Problem: FLOW017
// Platform: codechef
// Language: t = int(input())
for _ in range(t):
    a, b, c = map(int, input().split())
    arr = sorted([a, b, c])
    print(arr[1])
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/logical-problems/DIFF800/problems/FLOW017?tab=solution
// Solved on: 2026-12-19T04:16:15.785Z

T = int(input())
for _ in range(T):
    a,b,c = map(int,input().split())
    arr = sorted([a,b,c])
    print(arr[1])