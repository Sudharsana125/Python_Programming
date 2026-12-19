// Problem: Welcome to the CodeChef AI Tutor
// Platform: codechef
// Language: Python3
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/logical-problems/DIFF800/problems/FLOW017?tab=solution
// Solved on: 2026-12-19T04:16:27.751Z

T = int(input())
for _ in range(T):
    a,b,c = map(int,input().split())
    arr = sorted([a,b,c])
    print(arr[1])