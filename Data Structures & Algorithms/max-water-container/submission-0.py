
        
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1
        max_area = 0

        while left < right:
            # Width between the two bars
            width = right - left

            # Water height is limited by the shorter bar
            current_area = width * min(
                height[left], height[right]
            )

            # Update the maximum area
            max_area = max(max_area, current_area)

            # Move the shorter bar
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_area


solution = Solution()

print(solution.maxArea([1, 7, 2, 5, 4, 7, 3, 6]))
# Output: 36

print(solution.maxArea([2, 2, 2]))
# Output: 4
