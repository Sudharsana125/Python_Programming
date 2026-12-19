// Problem: Welcome to the CodeChef AI Tutor
// Platform: codechef
// Language: Python3
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/BUDGET_
// Solved on: 2026-12-19T04:00:49.051Z

for i in range(int(input())):
    X, Y = map(int, input().split())
    exp = Y * 30
    if X >= exp:
        print("YES")
    else:
        print("NO")
