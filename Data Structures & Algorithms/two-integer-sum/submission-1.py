class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for idx, num in enumerate(nums):
            y = target - num
            if y in seen:
                return [seen[y], idx]
            seen[num] = idx
            
        return []

        