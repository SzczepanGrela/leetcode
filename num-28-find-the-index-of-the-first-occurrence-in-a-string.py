#
# @lc app=leetcode id=28 lang=python3
#
# [28] Find the Index of the First Occurrence in a String
#

# @lc code=start
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if not needle:
            return 0
        
        n_len = len(needle)
        h_len = len(haystack)
        
        if n_len > h_len:
            return -1

        shift_table = {}
        for i in range(n_len):
            shift_table[needle[i]] = n_len - i

        i = 0
        while i <= h_len - n_len:
            if haystack[i : i + n_len] == needle:
                return i
            
            if i + n_len < h_len:
                next_char = haystack[i + n_len]
                i += shift_table.get(next_char, n_len + 1)
            else:
                break
                
        return -1

        
# @lc code=end

