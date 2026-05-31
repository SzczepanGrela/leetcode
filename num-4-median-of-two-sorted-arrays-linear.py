#
# @lc app=leetcode id=4 lang=python3
#
# [4] Median of Two Sorted Arrays
#
from typing import List

# @lc code=start
class Solution:

    def __init__(self):
        self._i = 0
        self._j = 0
        self.seen_numbers_count = 0
        self.currentValue = 0
        self.previousValue = 0
        


    @property
    def i (self) -> int:
        return self._i
    
    @i.setter
    def i (self, value):
        self._i = value
        self._update_seen_numbers_count()

    @property
    def j(self) -> int:
        return self._j

    @j.setter
    def j (self, value):
        self._j = value
        self._update_seen_numbers_count()
        
    
    def _update_seen_numbers_count(self):
        self.seen_numbers_count=self.i + self.j



    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        m = len(nums1)
        n = len(nums2)
        
        total_count = m + n
        
        while self.seen_numbers_count < (total_count  // 2) + 1:
      
            self.lastValue = self.currentValue
        
            take_from_nums1 = self.i < m and (self.j >= n or nums1[self.i] <= nums2[self.j])
        
            if take_from_nums1:
                self.currentValue = nums1[self.i]
                self.i += 1
            else:
                self.currentValue = nums2[self.j]
                self.j += 1

        if total_count % 2 == 0:
            return (self.lastValue + self.currentValue) / 2.0
        
        else:
            return (self.currentValue)
        
                


# @lc code=end


if __name__ == "__main__" :
    
    nums1 = [1,3]
    nums2 = [2]

    nums1.sort()
    nums2.sort()

    sol = Solution()

    result = sol.findMedianSortedArrays(nums1,nums2)

    nums3 = nums1 + nums2
    nums3.sort()

    print(nums3)
    print(result)
