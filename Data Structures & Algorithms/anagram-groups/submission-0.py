class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)

        for string in strs:
            count = [0] * 26 # one zero for each character A-Z

            for char in string:
                count[ord(char) - ord("a")] += 1 # a - a = 0 // z - a = 25

            result[tuple(count)].append(string)

        return result.values()