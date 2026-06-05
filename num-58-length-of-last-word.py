#
# @lc app=leetcode id=58 lang=python3
#
# [58] Length of Last Word
#

# @lc code=start
class Solution:
    def lengthOfLastWord(self, s: str) -> int:

        if len(s) == 1:
            return 1

        length = len(s)

        last_word_length = 0


        ## this block's only purpose is handling multiple spaces at the end of string
        if s[length - 1] != ' ':
            i = length - 1
        else:
            j = length - 1
            while j >= 0 and s[j] == ' ' :
                j -= 1

            i = j  




        while i >= 0 and s[i] != ' ' :
            last_word_length += 1
            i -= 1              


        return last_word_length




        

        




        
# @lc code=end

