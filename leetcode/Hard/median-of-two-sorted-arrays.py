// Problem: Median of Two Sorted Arrays
// Platform: leetcode
// Contest: Hard
// Rating/Difficulty: Hard
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/median-of-two-sorted-arrays/
// Solved on: 2026-12-21T03:43:37.420Z

class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: float
        """
        nums3 = nums1 + nums2
        nums3.sort()
        m = len(nums3)
        if m % 2 == 0:
            median = (nums3[m//2 - 1] + nums3[m//2]) / 2.0
        else:
            median = float(nums3[m//2])
        return median