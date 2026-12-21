// Problem: Perfect Rectangle
// Platform: leetcode
// Contest: Hard
// Rating/Difficulty: Hard
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/perfect-rectangle/
// Solved on: 2026-12-21T03:47:17.076Z

class Solution:
    def isRectangleCover(self, rectangles):

        corners = set()
        area = 0

        for x1, y1, x2, y2 in rectangles:

            area += (x2 - x1) * (y2 - y1)

            points = [
                (x1, y1),
                (x1, y2),
                (x2, y1),
                (x2, y2)
            ]

            for point in points:
                if point in corners:
                    corners.remove(point)
                else:
                    corners.add(point)

        min_x = min(r[0] for r in rectangles)
        min_y = min(r[1] for r in rectangles)
        max_x = max(r[2] for r in rectangles)
        max_y = max(r[3] for r in rectangles)

        big_area = (max_x - min_x) * (max_y - min_y)

        return (
            area == big_area
            and len(corners) == 4
            and (min_x, min_y) in corners
            and (min_x, max_y) in corners
            and (max_x, min_y) in corners
            and (max_x, max_y) in corners
        )