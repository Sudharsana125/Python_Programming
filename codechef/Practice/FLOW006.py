// Problem: Welcome to the CodeChef AI Tutor
// Platform: codechef
// Language: Python3
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/FLOW006
// Solved on: 2026-12-19T04:01:06.106Z

t = int(input())
for _ in range(t):
    n = int(input())
    sum = 0
    while n != 0:
        d = n % 10
        sum += d
        n //= 10
    print(sum)
