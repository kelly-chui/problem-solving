# https://leetcode.com/problems/resulting-string-after-adjacent-removals

class Solution:
    def resultingString(self, s: str) -> str:
        alphabetTable = {ch: idx for idx, ch in enumerate("abcdefghijklmnopqrstuvwxyz")}
        stack = []
        for char in s:
            if stack:
                diff = abs(alphabetTable[stack[-1]] - alphabetTable[char])
                if diff == 1 or diff == 25:
                    stack.pop()
                    continue
            stack.append(char)

        return "".join(stack)
