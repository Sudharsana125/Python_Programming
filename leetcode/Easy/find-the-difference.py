// Problem: Find the Difference
// Platform: leetcode
// Contest: Easy
// Rating/Difficulty: Easy
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/find-the-difference/
// Solved on: 2026-12-21T03:43:04.084Z

class Solution:
    def findTheDifference(self, s, t):
        # Intuition: sort both strings and find first mismatch
        sChars = sorted(s)
        tChars = sorted(t)

        i = 0
        while i < len(sChars) and sChars[i] == tChars[i]:
            i += 1
        return tChars[i]