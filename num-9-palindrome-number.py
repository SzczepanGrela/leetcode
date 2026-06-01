#
# @lc app=leetcode id=9 lang=python3
#
# [9] Palindrome Number
#

# @lc code=start
class Solution:
    def isPalindrome(self, x: int) -> bool:

        if (x!=0 and x % 10 == 0) or x < 0:
            return False

        y = x

        arr = []

        while y >= 10:

            rest = y % 10
            y = y//10

            arr.append(rest)

        arr.append(y)    

        arr_len = len(arr)    

        for i in range(arr_len//2):

            if arr[i] != arr[arr_len -1 -i]:
                return False
            
        return True


 
        
# @lc code=end

