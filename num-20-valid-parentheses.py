#
# @lc app=leetcode id=20 lang=python3
#
# [20] Valid Parentheses
#

# @lc code=start
class Solution:


    def isValid(self, s: str) -> bool:

        opening_parentheses = {
            "(":")",
            "{":"}",
            "[":"]"
        }
        closing_parentheses = {
            ")":"(",
            "}":"{",
            "]":"["
        }

        parentheses_stack = []

        
        

        for char in s:

            if char in opening_parentheses:
                parentheses_stack.append(char)
            elif char in closing_parentheses:
                

                empty_list = len(parentheses_stack) <= 0

                if empty_list or closing_parentheses[char] != parentheses_stack.pop():

                    return False


                

        if len(parentheses_stack) == 0:

            return True
        

        return False
                    



        
# @lc code=end

