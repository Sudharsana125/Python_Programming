// Problem: Add Two Numbers
// Platform: leetcode
// Contest: Medium
// Rating/Difficulty: Medium
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/add-two-numbers/
// Solved on: 2026-12-21T03:44:52.047Z

class Solution:
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode(0)
        current = dummy
        carry = 0

        while l1 or l2 or carry:

            x = l1.val if l1 else 0
            y = l2.val if l2 else 0

            total = x + y + carry

            carry = total // 10
            digit = total % 10

            current.next = ListNode(digit)
            current = current.next

            if l1:
                l1 = l1.next

            if l2:
                l2 = l2.next

        return dummy.next