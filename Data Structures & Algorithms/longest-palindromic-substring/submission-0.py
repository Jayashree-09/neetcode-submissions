class Solution:
    def longestPalindrome(self, s: str) -> str:
        result = ""

        def running(left, right):
            while(
                left >= 0 and right < len(s) and s[left] == s[right]
            ):
                left -= 1
                right += 1
          
            return s[left + 1: right]

        for i in range(len(s)):
            odd = running(i, i)
            even = running(i, i + 1)


            if len(odd) > len(result):
                result = odd

            if len(even) > len(result):
                result = even

        return result