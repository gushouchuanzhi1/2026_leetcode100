class Solution(object):
    def sortList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if head == None or head.next == None:
            return head
        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        mid = slow.next
        slow.next = None

        left = self.sortList(head)
        right = self.sortList(mid)

        head = self.merge(left,right)
        return head


    def merge(self,l1,l2):#合并两个链表
        dummy = ListNode(0)
        cur = dummy
        while l1 and l2:
            if l1.val >= l2.val:
                cur.next = l2
                l2 = l2.next
            else:
                cur.next = l1
                l1 = l1.next
            cur = cur.next
        #最后检查哪个没有循环完毕
        if l1:
            cur.next = l1
        else:
            cur.next = l2
        return dummy.next