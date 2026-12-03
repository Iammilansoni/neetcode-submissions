
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        output = [1] * n

        # First pass: calculate prefix products
        prefix = 1

        for i in range(n):
            output[i] = prefix
            prefix *= nums[i]

        # Second pass: multiply by suffix products
        suffix = 1

        for i in range(n - 1, -1, -1):
            output[i] *= suffix
            suffix *= nums[i]

        return output


solution = Solution()

print(solution.productExceptSelf([1, 2, 4, 6]))
# [48, 24, 12, 8]

print(solution.productExceptSelf([-1, 0, 1, 2, 3]))
# [0, -6, 0, 0, 0]

        