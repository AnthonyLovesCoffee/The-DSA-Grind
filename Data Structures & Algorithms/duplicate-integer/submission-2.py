class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        non_dupe = set(nums)
        if len(non_dupe) == len(nums):
            return False
        return True