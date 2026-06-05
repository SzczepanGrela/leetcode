#
# @lc app=leetcode id=27 lang=python3
#
# [27] Remove Element
#

from typing import List

# @lc code=start
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:

        i = 0 
        j = 0


        while j < len(nums):

            if nums[j] != val:

                nums[i] = nums[j]

                i += 1

            j += 1

        return i



        
# @lc code=end


if __name__ == "__main__":

    test_case = [0,1,2,2,3,0,4,2]

    val = 2


    sol = Solution()


    print(sol.removeElement(test_case,val))






