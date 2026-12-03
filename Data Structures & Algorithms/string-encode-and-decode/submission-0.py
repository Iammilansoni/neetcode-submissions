
class Solution:
    def encode(self, strs: list[str]) -> str:
        encoded = ""

        for s in strs:
            encoded += str(len(s)) + "#" + s

        return encoded

    def decode(self, s: str) -> list[str]:
        result = []
        i = 0

        while i < len(s):
            # Find the separator after the length
            j = i
            while s[j] != "#":
                j += 1

            # Convert the length into an integer
            length = int(s[i:j])

            # Extract exactly 'length' characters
            start = j + 1
            end = start + length
            result.append(s[start:end])

            # Move to the beginning of the next encoded string
            i = end

        return result


solution = Solution()

strs = ["Hello", "World"]
encoded = solution.encode(strs)
decoded = solution.decode(encoded)

print(encoded)  # 5#Hello5#World
print(decoded)  # ['Hello', 'World']

