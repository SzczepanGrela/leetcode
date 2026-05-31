#
# @lc app=leetcode id=3 lang=python3
#
# [3] Longest Substring Without Repeating Characters
#

# @lc code=start
class Solution:

    def lengthOfLongestSubstring(self, s: str) -> int:
        
        string_length = len(s)

        sett = set()

        left = right = 0
        
        max_length = 0
        
        while right < string_length:

            if s[right] not in sett:
                sett.add(s[right])
                max_length = max(max_length, right - left + 1)
        
            else:
                while s[left] != s[right]:
                    sett.remove(s[left])
                    left += 1
                left += 1
            
            right += 1

        return max_length
    

    
                

# @lc code=end


if __name__ == "__main__":

    test_case = "abcabcbb"

    sol = Solution()
        
    result = sol.lengthOfLongestSubstring(test_case)

    print(f"result: {result} ")
