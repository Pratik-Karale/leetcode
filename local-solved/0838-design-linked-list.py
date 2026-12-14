# 838. Design Linked List
# Difficulty: Medium
# Link: https://leetcode.com/problems/design-linked-list
#
# ----------------------------------------------------------------------
#
# Design your implementation of the linked list. You can choose to use a singly or doubly linked list. A node in a singly linked list should have two attributes: `val` and `next`. `val` is the value of the current node, and `next` is a pointer/reference to the next node. If you want to use the doubly linked list, you will need one more attribute `prev` to indicate the previous node in the linked list. Assume all nodes in the linked list are 0-indexed.
#
# Implement the `MyLinkedList` class:
#
# - `MyLinkedList()` Initializes the `MyLinkedList` object.
# - `int get(int index)` Get the value of the `index-th` node in the linked list. If the index is invalid, return `-1`.
# - `void addAtHead(int val)` Add a node of value `val` before the first element of the linked list. After the insertion, the new node will be the first node of the linked list.
# - `void addAtTail(int val)` Append a node of value `val` as the last element of the linked list.
# - `void addAtIndex(int index, int val)` Add a node of value `val` before the `index-th` node in the linked list. If `index` equals the length of the linked list, the node will be appended to the end of the linked list. If `index` is greater than the length, the node will not be inserted.
# - `void deleteAtIndex(int index)` Delete the `index-th` node in the linked list, if the index is valid.
#
# Example 1:
#
# Input
# ["MyLinkedList", "addAtHead", "addAtTail", "addAtIndex", "get", "deleteAtIndex", "get"]
# [[], [1], [3], [1, 2], [1], [1], [1]]
# Output
# [null, null, null, null, 2, null, 3]
#
# Explanation
# MyLinkedList myLinkedList = new MyLinkedList();
# myLinkedList.addAtHead(1);
# myLinkedList.addAtTail(3);
# myLinkedList.addAtIndex(1, 2);    // linked list becomes 1->2->3
# myLinkedList.get(1);              // return 2
# myLinkedList.deleteAtIndex(1);    // now the linked list is 1->3
# myLinkedList.get(1);              // return 3
#
# Constraints:
#
# - `0 <= index, val <= 1000`
# - Please do not use the built-in LinkedList library.
# - At most `2000` calls will be made to `get`, `addAtHead`, `addAtTail`, `addAtIndex` and `deleteAtIndex`.
#
# ----------------------------------------------------------------------
# Solution
# ----------------------------------------------------------------------

class Node:
    def __init__(self,val=None,nxt=None):
        self.val=val
        self.next=nxt
class MyLinkedList:
    def print_ll(func):
        def wrapper(self, *args, **kwargs):
            print("--- Before the method call ---")
            result = func(self, *args, **kwargs) 
            print(func.__name__,*args, **kwargs)
            curr=self.temp_head
            while curr:
                print(curr.val,end=", ")
                curr=curr.next
            print()
            print("tmp: ",self.temp_head.val)
            if(self.head):
                print("hed: ",self.head.val)
            print("sz:",self.size)
            print("--- After the method call ---")
            return result
        return wrapper

    def __init__(self):
        self.temp_head=Node()
        self.head=None
        self.size=0
    # @print_ll
    def get(self, index: int) -> int:
        if(index>=self.size):
            return -1
        if(index<0):
            index=0
        curr=self.head
        for i in range(index):
            curr=curr.next
        return curr.val
    # @print_ll
    def addAtHead(self, val: int) -> None:
        n=Node(val,self.head)
        self.head=n
        self.temp_head.next=n
        self.size+=1
    # @print_ll
    def addAtTail(self, val: int) -> None:
        curr=self.temp_head
        while curr.next:
            curr=curr.next
        curr.next=Node(val)
        if self.size==0:
            self.head=curr.next
            self.temp_head.next=self.head
        self.size+=1

    # @print_ll
    def addAtIndex(self, index: int, val: int) -> None:
        if(index>self.size):
            return -1
        if(index<0):
            index=0
        curr=self.head
        prev=self.temp_head
        for i in range(index):
            prev=curr
            curr=curr.next
        prev.next=Node(val)
        prev.next.next=curr
        
        if index==0:
            self.head=prev.next
            self.temp_head.next=self.head
        self.size+=1
        
    # @print_ll
    def deleteAtIndex(self, index: int) -> None:
        if(index>=self.size):
            return -1
        if(index<0):
            index=0
        curr=self.head
        prev=self.temp_head
        for i in range(index):
            prev=curr
            curr=curr.next
        prev.next=curr.next
        if(index==0):
            self.head=curr.next
        # if index==0:
        #     self.head=None
        #     self.temp_head.next=self.head
        # if(not curr):
        #     prev.next=None
        #     self.temp_head=None
        self.size-=1


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)
