// Problem: Welcome to the CodeChef AI Tutor
// Platform: codechef
// Language: Python3
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/ASSIGNMNT
// Solved on: 2026-12-19T03:58:52.996Z


for _ in range(int(input())):
    x, y, z = map(int, input().split())
    print('Yes' if x*y <= 24*60*z else 'No')