# https://leetcode.com/problems/longest-palindromic-substring/

class Solution:
    def longestPalindrome(self, s: str) -> str:
        answer = ""
        for idx in range(len(s)):
            for left, right in ((idx, idx), (idx, idx + 1)):
                while left >= 0 and right < len(s) and s[left] == s[right]:
                    if len(answer) < right - left + 1:
                        answer = s[left : right + 1]
                    left -= 1
                    right += 1

        return answer
