// Problem: Fibonacci Number
// Platform: leetcode
// Contest: Easy
// Rating/Difficulty: Easy
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/fibonacci-number/submissions/2222340922/?utm_source=chatgpt.com
// Solved on: 2026-12-22T06:11:28.242Z

class Solution(object):
    def fib(self, n):
        if n == 0:
            return 0

        if n == 1:
            return 1

        return self.fib(n - 1) + self.fib(n - 2)