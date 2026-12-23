# https://leetcode.com/problems/total-appeal-of-a-string

class Solution:
    def appealSum(self, s: str) -> int:
        lastSeenTable = {}
        current = 0
        answer = 0
        for idx, char in enumerate(s):
            current += idx - lastSeenTable.get(char, -1)
            lastSeenTable[char] = idx
            answer += current

        return answer
