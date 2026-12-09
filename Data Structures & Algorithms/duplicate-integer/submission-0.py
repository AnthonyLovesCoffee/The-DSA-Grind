class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = {}

        for num in nums:
            if num not in seen:
                seen[num] = 0

            elif num in seen:
                seen[num] +=1
            
        for num, val in seen.items():
            if val > 0:
                return True
        return False    