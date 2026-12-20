class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        final = {}
        output = []

        for index, num in enumerate(nums):
            diff = target - num

            if diff in final:
                output.append(final[diff])
                output.append(index)
            else:
                final[num] = index
        
        output.sort()

        return output

            


