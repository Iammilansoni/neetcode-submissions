
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""

        need = [0] * 128
        window = [0] * 128

        for char in t:
            need[ord(char)] += 1

        required = sum(1 for count in need if count > 0)
        formed = 0

        left = 0
        start = 0
        min_length = float("inf")

        for right in range(len(s)):
            char = s[right]
            window[ord(char)] += 1

            if (
                need[ord(char)] > 0
                and window[ord(char)] == need[ord(char)]
            ):
                formed += 1

            while formed == required:
                length = right - left + 1

                if length < min_length:
                    min_length = length
                    start = left

                left_char = s[left]

                if (
                    need[ord(left_char)] > 0
                    and window[ord(left_char)] == need[ord(left_char)]
                ):
                    formed -= 1

                window[ord(left_char)] -= 1
                left += 1

        if min_length == float("inf"):
            return ""

        return s[start:start + min_length]
