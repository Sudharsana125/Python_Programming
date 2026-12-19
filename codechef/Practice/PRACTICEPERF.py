// Problem: Welcome to the CodeChef AI Tutor
// Platform: codechef
// Language: Python3
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-programming-concepts/DIFF500/problems/PRACTICEPERF
// Solved on: 2026-12-19T03:59:31.066Z


p = list(map(int, input().split()))

count = 0

for i in p:
    if i >= 10:
        count += 1

print(count)