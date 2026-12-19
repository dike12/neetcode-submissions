class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        presence = set()

        for num in nums:
            if num in presence:
                return True
            presence.add(num)

        return False