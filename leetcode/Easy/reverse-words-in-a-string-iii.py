// Problem: Reverse Words in a String III
// Platform: leetcode
// Contest: Easy
// Rating/Difficulty: Easy
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/reverse-words-in-a-string-iii/
// Solved on: 2026-12-21T03:41:28.753Z

class Solution:
    def reverseWords(self, s):
        words = s.split()
        result = []

        for word in words:
            result.append(word[::-1])

        return " ".join(result)