# https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsterList = list(hamsters)
        listSize = len(hamsterList)
        count = 0

        for idx in range(listSize):
            if hamsterList[idx] != "H":
                continue
            if idx - 1 >= 0 and hamsterList[idx - 1] == "B":
                continue
            if idx + 1 < listSize and hamsterList[idx + 1] == ".":
                hamsterList[idx + 1] = "B"
                count += 1
            elif idx - 1 >= 0 and hamsterList[idx - 1] == ".":
                hamsterList[idx - 1] = "B"
                count += 1
            else:
                return -1

        return count
