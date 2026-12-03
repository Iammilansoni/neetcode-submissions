
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0
        right = len(numbers) - 1

        while left < right:
            total = numbers[left] + numbers[right]

            if total == target:
                # Convert zero-based indices to 1-based indices
                return [left + 1, right + 1]

            elif total < target:
                left += 1

            else:
                right -= 1

        