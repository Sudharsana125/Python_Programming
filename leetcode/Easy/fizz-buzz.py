// Problem: Fizz Buzz
// Platform: leetcode
// Contest: Easy
// Rating/Difficulty: Easy
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/fizz-buzz/?envId=math&envType=problem-list-v2&utm_source=chatgpt.com
// Solved on: 2026-12-22T04:11:54.767Z

class Solution(object):
    def fizzBuzz(self, n):
        result = []
        for i in range (1, n+1):
            if i % 3 == 0 and i % 5 == 0:
                result.append("FizzBuzz")
            elif i % 3 == 0:
                result.append("Fizz")
            elif i % 5 == 0:
                result.append("Buzz")
            else:
                result.append(str(i))
        return result

        