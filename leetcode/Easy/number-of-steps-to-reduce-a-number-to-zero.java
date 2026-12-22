// Problem: Number of Steps to Reduce a Number to Zero
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: java
// Verdict: Accepted
// URL: https://leetcode.com/problems/number-of-steps-to-reduce-a-number-to-zero/
// Solved on: 2026-12-22T16:54:15.877Z

class Solution {
    public int numberOfSteps(int num) {
        int count = 0;
        while (num > 0) {
            if (num % 2 == 0) {
                num /= 2;
            } else {
                num -= 1;
            }
            count++;
        }
        return count;
    }
}