// Problem: Welcome to the CodeChef AI Tutor
// Platform: codechef
// Language: Python3
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/COURSEREG
// Solved on: 2026-12-19T03:58:20.451Z


for _ in range(t):
    n, m, k = map(int, input().split())

    if n <= m - k:
        print("YES")
    else:
        print("NO")