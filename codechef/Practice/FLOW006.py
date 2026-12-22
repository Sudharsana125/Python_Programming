// Problem: Welcome to the CodeChef AI Tutor
// Platform: codechef
// Language: Python3
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-math/BASICMATH/problems/FLOW006?tab=solution&utm_source=chatgpt.com
// Solved on: 2026-12-22T06:23:24.375Z

T = int(input())
for _ in range(T):
    num = int(input())
    total = 0
    while num != 0:
        digit = num % 10
        total = total + digit
        num = num // 10
    print(total)
