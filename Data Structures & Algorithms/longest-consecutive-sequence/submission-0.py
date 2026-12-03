
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)
        longest = 0

        for num in num_set:
            # Start counting only at the beginning
            if num - 1 not in num_set:
                current = num
                length = 1

                # Count consecutive numbers
                while current + 1 in num_set:
                    current += 1
                    length += 1

                longest = max(longest, length)

        return longest


solution = Solution()

print(solution.longestConsecutive([2, 20, 4, 10, 3, 4, 5]))
# Output: 4

print(solution.longestConsecutive([0, 3, 2, 5, 4, 6, 1, 1]))
# Output: 7

print(solution.longestConsecutive([]))
# Output: 0

        