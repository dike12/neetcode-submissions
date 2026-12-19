class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num_hash = {}

        if nums == 0:
            return False

        

        for num in nums:
            if num_hash.get(num) == None:
                num_hash[num] = 1
            else:
                return True

        return False