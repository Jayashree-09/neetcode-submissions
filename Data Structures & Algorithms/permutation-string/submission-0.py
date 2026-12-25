
class Solution:
    def checkInclusion(self, s1, s2):
        if len(s1) > len(s2):
            return False

        count1 = [0] * 26
        count2 = [0] * 26

        for ch in s1:
            count1[ord(ch) - ord('a')] += 1

        for i in range(len(s1)):
            count2[ord(s2[i]) - ord('a')] += 1

        if count1 == count2:
            return True

        for right in range(len(s1), len(s2)):
            count2[ord(s2[right]) - ord('a')] += 1

            left_char = s2[right - len(s1)]
            count2[ord(left_char) - ord('a')] -= 1

            if count1 == count2:
                return True

        return False
