// Problem: Palindrome Number
// Platform: leetcode
// Contest: Easy
// Rating/Difficulty: Easy
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/palindrome-number/description/
// Solved on: 2026-12-21T03:39:49.356Z

class Solution:
    def isPalindrome(self, x):
        original = x
        reverse = 0

        while x > 0:
            digit = x % 10
            reverse = reverse * 10 + digit
            x = x // 10

        return original == reverse