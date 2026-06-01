#
# @lc app=leetcode id=13 lang=python3
#
# [13] Roman to Integer
#

# @lc code=start
class Solution:
    def romanToInt(self, s: str) -> int:
        roman_map = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }

        total_num = 0
        current_char_val = 0
        previous_char_val = 0

        # Iteracja od końca (od prawej do lewej)
        for i in range(len(s) - 1, -1, -1):
            previous_char_val = current_char_val
            current_char_val = roman_map[s[i]]

            if current_char_val >= previous_char_val:
                total_num += current_char_val
            else:
                total_num -= current_char_val

        return total_num

            

        
# @lc code=end



if __name__ == "__main__":

    test_case = "III"


    sol = Solution()

    print(sol.romanToInt(test_case))

