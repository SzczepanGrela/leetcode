#
# @lc app=leetcode id=21 lang=python3
#
# [21] Merge Two Sorted Lists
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
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

       
        result = ListNode(0)
        list3 = result


        while not list1 == None and not list2 == None:
            
            if list1.val < list2.val:
                min = list1.val
                list1 = list1.next
            else:
                min = list2.val
                list2 = list2.next

            list3.next = ListNode(min)
            list3 = list3.next
            

        while not list1 == None:


            list3.next = ListNode(list1.val)
            
            list3 = list3.next
            list1 = list1.next


        while not list2 == None:

            list3.next = ListNode(list2.val)
            
            list3 = list3.next
            list2 = list2.next


        return result.next

 




# @lc code=end


def create_linked_list(arr: list) -> Optional[ListNode]:
    if not arr:
        return None
    dummy = ListNode(0)
    current = dummy
    for val in arr:
        current.next = ListNode(val)
        current = current.next
    return dummy.next

def print_linked_list(head: Optional[ListNode]):
    elements = []
    current = head
    while current:
        elements.append(str(current.val))
        current = current.next
    print(" -> ".join(elements) if elements else "None")

if __name__ == "__main__":
    list1 = create_linked_list([1, 2, 4])
    list2 = create_linked_list([1, 3, 4])

    solution = Solution()
    result = solution.mergeTwoLists(list1, list2)

    print("Result:")
    print_linked_list(result)