# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if not list1:
            return list2
        if not list2:
            return list1
        
        dummy = ListNode()
        current = dummy

        listCurrent1, listCurrent2 = list1, list2         

        while listCurrent1 and listCurrent2:
            if listCurrent1.val < listCurrent2.val:
                current.next = listCurrent1
                listCurrent1 = listCurrent1.next
            else:
                current.next = listCurrent2
                listCurrent2 = listCurrent2.next
            current = current.next
        
        if listCurrent1:
            current.next = listCurrent1
        if listCurrent2:
            current.next = listCurrent2

        return dummy.next
    

        