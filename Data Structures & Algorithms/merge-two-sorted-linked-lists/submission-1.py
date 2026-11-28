# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: ListNode, list2: ListNode) -> ListNode:
        dummy = node = ListNode()

        while list1 and list2:
            if list1.val < list2.val:
                node.next = list1
                list1 = list1.next # move to next node of list 1
            else:
                node.next = list2
                list2 = list2.next # move to next node of list 2
            node = node.next # node 必须始终指向已经确定合并部分的最后一个节点，这样才能不断往后添加节点。

        node.next = list1 or list2 # 接上所有剩余节点

        return dummy.next #return head of new sorted linked list