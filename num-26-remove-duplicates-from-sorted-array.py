#
# @lc app=leetcode id=26 lang=python3
#
# [26] Remove Duplicates from Sorted Array
#

from typing import List



# @lc code=start
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        
        sett = set()
        result = []

        if len(nums) == 1:

            return 1

        i = 1
        for j in range(1,len(nums)):
        
            if nums[j] != nums[j-1]:

                nums[i] = nums[j]
                i += 1


        return i


        # result = i
        
        # while i < len(nums):

        #     nums[i] = '_'


        # return result
            


        # for i in range(1,len(nums)):

        #     if nums[i] == nums[i-1]:

        #         nums.






# @lc code=end




if __name__ == "__main__":

    test_case = [1,1,2]


    sol = Solution()

    print(sol.removeDuplicates(test_case))