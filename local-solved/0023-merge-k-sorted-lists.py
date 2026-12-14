# 23. Merge k Sorted Lists
# Difficulty: Hard
# Link: https://leetcode.com/problems/merge-k-sorted-lists
#
# ----------------------------------------------------------------------
#
# You are given an array of `k` linked-lists `lists`, each linked-list is sorted in ascending order.
#
# Merge all the linked-lists into one sorted linked-list and return it.
#
# Example 1:
#
# Input: lists = [[1,4,5],[1,3,4],[2,6]]
# Output: [1,1,2,3,4,4,5,6]
# Explanation: The linked-lists are:
# [
#   1->4->5,
#   1->3->4,
#   2->6
# ]
# merging them into one sorted linked list:
# 1->1->2->3->4->4->5->6
#
# Example 2:
#
# Input: lists = []
# Output: []
#
# Example 3:
#
# Input: lists = [[]]
# Output: []
#
# Constraints:
#
# - `k == lists.length`
# - `0 <= k <= 10^4`
# - `0 <= lists[i].length <= 500`
# - `-10^4 <= lists[i][j] <= 10^4`
# - `lists[i]` is sorted in ascending order.
# - The sum of `lists[i].length` will not exceed `10^4`.
#
# ----------------------------------------------------------------------
# Solution
# ----------------------------------------------------------------------

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy=ListNode(0)
        curr=dummy
        while True:
            min_val=float("inf")
            min_index=-1
            for i in range(len(lists)):
                if(lists[i] and lists[i].val<min_val):
                    min_val=lists[i].val
                    min_index=i
            if(min_index==-1):
                break
            curr.next=lists[min_index]
            curr=curr.next
            lists[min_index]=lists[min_index].next
        return dummy.next
