# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: ListNode) -> ListNode:
        prev, curr = None, head

        while curr:
            temp = curr.next # 为了断开后还能找到node 2
            curr.next = prev # 断开链表
            prev = curr
            curr = temp
        return prev
        