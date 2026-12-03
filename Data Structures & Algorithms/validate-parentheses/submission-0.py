
class Solution:
    def isValid(self, s: str) -> bool:

        stack = []

        # Map each closing bracket to its opening bracket
        mapping = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for char in s:

            # Case 1: Opening bracket
            if char in "({[":
                stack.append(char)

            # Case 2: Closing bracket
            else:

                # No opening bracket available
                if not stack:
                    return False

                # Check whether brackets match
                if stack[-1] != mapping[char]:
                    return False

                # Remove the matching opening bracket
                stack.pop()

        # Valid only if no opening brackets remain
        return len(stack) == 0

        