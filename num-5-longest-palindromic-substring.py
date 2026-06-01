#
# @lc app=leetcode id=5 lang=python3
#
# [5] Longest Palindromic Substring
#

# @lc code=start
class Solution:
    def longestPalindrome(self, s: str) -> str:


        max_length = 0
        longest_palindrome = []
        s_length = len(s)


        # unconventional iterating i with step of 0.5 
        # (to cover the palindromes with center between chars)

        
        for i in range(0,s_length,0.5):


            
        
            


# @lc code=end

if __name__ == "__main__":

    test_case = "baba"



    sol = Solution()


    print(sol.longestPalindrome(test_case))


    pass