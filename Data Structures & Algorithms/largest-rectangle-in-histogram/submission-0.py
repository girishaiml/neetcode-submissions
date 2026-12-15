
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:

        stack = []
        max_area = 0

        # Add a zero to process all remaining bars
        heights = heights + [0]

        for i, h in enumerate(heights):

            while stack and heights[stack[-1]] > h:

                height = heights[stack.pop()]

                # Find the left boundary
                left = stack[-1] if stack else -1

                # Calculate width
                width = i - left - 1

                # Calculate rectangle area
                area = height * width

                max_area = max(max_area, area)

            stack.append(i)

        return max_area
