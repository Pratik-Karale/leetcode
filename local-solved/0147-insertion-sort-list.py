# 147. Insertion Sort List
# Difficulty: Medium
# Link: https://leetcode.com/problems/insertion-sort-list
#
# ----------------------------------------------------------------------
#
# Given the `head` of a singly linked list, sort the list using insertion sort, and return the sorted list's head.
#
# The steps of the insertion sort algorithm:
#
# 1. Insertion sort iterates, consuming one input element each repetition and growing a sorted output list.
# 2. At each iteration, insertion sort removes one element from the input data, finds the location it belongs within the sorted list and inserts it there.
# 3. It repeats until no input elements remain.
#
# The following is a graphical example of the insertion sort algorithm. The partially sorted list (black) initially contains only the first element in the list. One element (red) is removed from the input data and inserted in-place into the sorted list with each iteration.
#
# Example 1:
#
# Input: head = [4,2,1,3]
# Output: [1,2,3,4]
#
# Example 2:
#
# Input: head = [-1,5,3,4,0]
# Output: [-1,0,3,4,5]
#
# Constraints:
#
# - The number of nodes in the list is in the range `[1, 5000]`.
# - `-5000 <= Node.val <= 5000`
#
# ----------------------------------------------------------------------
# Solution
# ----------------------------------------------------------------------

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class DListNode:
    def __init__(self, val=0, prev=None,next=None):
        self.val = val
        self.next = next
        self.prev = prev
class Solution:
    def insertionSortList(self, head: ListNode | None) -> ListNode | None:
        # dummy=ListNode(0,head)
        d_dummy=DListNode()
        d_dummy.next=DListNode(head.val)
        d_dummy.next.prev=d_dummy
        curr=head.next
        tail=d_dummy.next
        while(curr):
            curr2=tail
            # print(curr.val)
            while(curr2.val>curr.val and curr2!=d_dummy):
                curr2=curr2.prev
            nn=DListNode(curr.val,curr2,curr2.next)
            if(curr2.next):
                tmp=curr2.next
                tmp.prev=nn
            else:
                tail=nn
            curr2.next=nn
            curr=curr.next
        c=d_dummy
        while(c):
            # print(c.val, end="<=>")
            c=c.next
        # print()
        # print(d_dummy)
        # res=ListNode()
        # t=res
        
        res = ListNode()  # Dummy head
        d_dummy=d_dummy.next
        t = res           # Pointer used to build the list

        while d_dummy:
            # print(d_dummy.val)
            t.next = ListNode(d_dummy.val)
            t = t.next
            d_dummy = d_dummy.next
            
        return res.next
