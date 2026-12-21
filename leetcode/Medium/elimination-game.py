// Problem: Elimination Game
// Platform: leetcode
// Contest: Medium
// Rating/Difficulty: Medium
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/elimination-game/
// Solved on: 2026-12-21T03:47:50.353Z

class Solution:
    def lastRemaining(self, n):
        head = 1
        step = 1
        remaining = n
        left = True

        while remaining > 1:

            if left or remaining % 2 == 1:
                head = head + step

            remaining = remaining // 2
            step = step * 2
            left = not left

        return head