class Solution:
    def isPalindrome(self, s: str) -> bool:
        new = ""

        for v in s:
            if v.isalnum():
                new += v.lower()
        return new == new[::-1]
            