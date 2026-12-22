// Problem: FLOW002
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/practice/course/basic-math/BASICMATH/problems/FLOW002?tab=statement&utm_source=chatgpt.com
// Solved on: 2026-12-22T03:49:56.663Z

T = int(input())
for _ in range(T):
    A,B = map(int,input().split())
    result = A % B 
    print(result)