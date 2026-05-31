
from typing import List
#
# @lc app=leetcode id=1 lang=python3
#
# [1] Two Sum
#

# @lc code=start


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seenNums = {}
        for i in range(len(nums)):
            if target - nums[i] in seenNums:
                return [seenNums[target - nums[i]],i]
            else:
                seenNums[nums[i]] = i        
# @lc code=end

