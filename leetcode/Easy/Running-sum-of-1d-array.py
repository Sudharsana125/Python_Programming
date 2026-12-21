// Problem: Running Sum of 1d Array
// Platform: leetcode
// Contest: Easy
// Rating/Difficulty: Easy
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/running-sum-of-1d-array/description/
// Solved on: 2026-12-21T03:39:18.981Z

class Solution(object):
    def runningSum(self, nums):
        for i in range(1,len(nums)):
            nums[i]+=nums[i-1]
        return nums