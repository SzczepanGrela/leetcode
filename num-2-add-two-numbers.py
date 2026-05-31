#
# @lc app=leetcode id=2 lang=python3
#
# [2] Add Two Numbers
#

from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        l3 = ListNode()
        
        l1_current = l1
        l2_current = l2
        l3_current = l3

        while l1_current or l2_current:
            l1_val = l1_current.val if l1_current else 0
            l2_val = l2_current.val if l2_current else 0

            sum_val = l3_current.val + l1_val + l2_val
            digit = sum_val % 10
            carry = sum_val // 10

            l3_current.val = digit
            

            if l1_current != None: l1_current = l1_current.next
            if l2_current != None: l2_current = l2_current.next
           
            if carry > 0:
                l3_current.next = ListNode(carry)
            elif l1_current != None or l2_current != None:
                l3_current.next = ListNode(0)
           
           
            if l3_current.next != None: l3_current = l3_current.next


        return l3       
# @lc code=end


if __name__ == "__main__":
    #  l1 = 2 -> 4 -> 3 -- 342
    l1 = ListNode(9, ListNode(9, ListNode(1)))
    
    #  l2 = 5 -> 6 -> 4 -- 465
    l2 = ListNode(1)
    
    sol = Solution()
    
    result = sol.addTwoNumbers(l1, l2)
    
    print("returned list:")
    while result:
        # expected output: 7 -> 0 -> 8 -- 807
        print(result.val, end=" -> " if result.next else "\n")
        result = result.next



