// Problem: Longest Substring Without Repeating Characters
// Platform: leetcode
// Contest: Medium
// Rating/Difficulty: Medium
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/longest-substring-without-repeating-characters/
// Solved on: 2026-12-21T03:40:18.591Z


class Solution:
    def lengthOfLongestSubstring(self, s):
        seen = set()
        left = 0
        max_length = 0

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            seen.add(s[right])

            length = right - left + 1
            max_length = max(max_length, length)

        return max_length 
