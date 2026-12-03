
class Solution:
    def trap(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1

        left_max = 0
        right_max = 0
        water = 0

        while left < right:

            if height[left] < height[right]:
                # Update tallest wall on the left
                left_max = max(left_max, height[left])

                # Calculate water at left
                water += left_max - height[left]

                left += 1

            else:
                # Update tallest wall on the right
                right_max = max(right_max, height[right])

                # Calculate water at right
                water += right_max - height[right]

                right -= 1

        return water


solution = Solution()

print(solution.trap([0, 2, 0, 3, 1, 0, 1, 3, 2, 1]))
# 9

print(solution.trap([4, 2, 0, 3, 2, 5]))
# 9

print(solution.trap([1, 2, 3]))
# 0

        