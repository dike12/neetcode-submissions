class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        final = {}

        for index, num in enumerate(nums):
            diff = target - num

            if diff in final:
                return [final[diff], index]
            else:
                final[num] = index
        
       

        

            


