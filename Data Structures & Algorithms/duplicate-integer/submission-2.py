class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        identifier = set()

        for num in nums:
            if num in identifier:
                return True

            identifier.add(num)
        
        return False
