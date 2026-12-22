// Problem: FLOW006
// Platform: codechef
// Language: t = int(input())
for _ in range(t):
    n = int(input())
    sum = 0
    while n != 0:
        d = n % 10
        sum += d
        n //= 10
    print(sum)
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-math/BASICMATH/problems/FLOW006?tab=solution&utm_source=chatgpt.com
// Solved on: 2026-12-22T06:22:09.106Z

T = int(input())
for _ in range(T):
    num = int(input())
    total = 0
    while num != 0:
        digit = num % 10
        total = total + digit
        num = num // 10
    print(total)
