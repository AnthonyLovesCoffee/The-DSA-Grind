class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count = [0] * 26

        for i in range(len(s)):
            count[ord(s[i]) - ord("a")] += 1
            count[ord(t[i]) - ord("a")] -= 1

        for val in count:
            if val != 0:
                return False
        return True

        # if len(s) != len(t):
        #     return False

        # countS, countT = {}, {}

        # for char in range(len(s)):
        #     countS[s[char]] = 1 + countS.get(s[char], 0)
        #     countT[t[char]] = 1 + countT.get(t[char], 0)
        # for i in countS:
        #     if countS[i] != countT.get(i, 0):
        #         return False
        # return True