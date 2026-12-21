# https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        length1 = len(s1)
        length2 = len(s2)
        visited = set()

        def search(idx1: int, idx2: int, diff: int) -> bool:
            state = (idx1, idx2, diff)
            if state in visited:
                return False
            visited.add(state)

            if idx1 == length1 and idx2 == length2:
                return diff == 0

            if idx1 < length1 and s1[idx1].isdigit():
                value = 0
                for end in range(idx1, min(idx1 + 3, length1)):
                    if not s1[end].isdigit():
                        break
                    value = value * 10 + int(s1[end])
                    if search(end + 1, idx2, diff + value):
                        return True

            if idx2 < length2 and s2[idx2].isdigit():
                value = 0
                for end in range(idx2, min(idx2 + 3, length2)):
                    if not s2[end].isdigit():
                        break
                    value = value * 10 + int(s2[end])
                    if search(idx1, end + 1, diff - value):
                        return True

            if diff > 0:
                if idx2 < length2 and s2[idx2].isalpha():
                    return search(idx1, idx2 + 1, diff - 1)
            elif diff < 0:
                if idx1 < length1 and s1[idx1].isalpha():
                    return search(idx1 + 1, idx2, diff + 1)
            else:
                if (idx1 < length1 and idx2 < length2
                        and s1[idx1].isalpha() and s2[idx2].isalpha()
                        and s1[idx1] == s2[idx2]):
                    return search(idx1 + 1, idx2 + 1, 0)

            return False

        return search(0, 0, 0)
