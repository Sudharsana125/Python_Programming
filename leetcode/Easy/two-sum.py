// Problem: Two Sum
// Platform: leetcode
// Contest: Easy
// Rating/Difficulty: Easy
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/two-sum/
// Solved on: 2026-12-21T03:48:12.923Z

class Solution:
    def twoSum(self, nums, target):
        d = {}

        for i, num in enumerate(nums):
            diff = target - num

            if diff in d:
                return [d[diff], i]

            d[num] = i