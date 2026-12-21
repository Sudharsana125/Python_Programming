// Problem: Welcome to the CodeChef AI Tutor
// Platform: codechef
// Language: Python3
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/FLOW004
// Solved on: 2026-12-19T04:00:17.220Z

T = int(input())
for _ in range(T):
    N = int(input())

    last_digit = N % 10

    first_digit = N
    while first_digit >10:
        first_digit //10

    print(first_digit + last_digit)
