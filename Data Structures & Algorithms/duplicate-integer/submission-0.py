class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        my_dict = {}

        for num in nums:
            if num in my_dict.keys():
                my_dict[num].append(num)
            else:
                my_dict[num] = [num]


        for value in my_dict.values():
            
            if len(value) > 1:
                return True
        
        return False
