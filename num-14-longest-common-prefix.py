#
# @lc app=leetcode id=14 lang=python3
#
# [14] Longest Common Prefix
#

from typing import List


# @lc code=start
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        list_length = len(strs)

        if list_length == 1:
            return strs[0]
        
        first_str = strs[0]
        first_str_length = len(first_str)
        current_prefix = ""

        for i in range(first_str_length):

            for j in range(list_length):

                if i >= len(strs[j]) or strs[j][i] != first_str[i]:
                    return current_prefix
            current_prefix += first_str[i]
        
        return current_prefix


        
# @lc code=end

