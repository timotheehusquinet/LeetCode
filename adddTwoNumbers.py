# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(
        self, l1: ListNode | None, l2: ListNode | None
    ) -> ListNode | None:
        addition = int(self.create_str_from_vals(l1)[::-1]) + int(
            self.create_str_from_vals(l2)[::-1]
        )
        a_s = str(addition)[::-1]

        result = None

        for nb in a_s:
            current_ln = ListNode(int(nb), result)
            result = current_ln

        return result

    def create_str_from_vals(self, linked_list) -> str:

        nb_as_str = str(linked_list.val)
        next_val = linked_list.next

        while next_val:
            nb_as_str += str(next_val.val)
            next_val = next_val.next

        return nb_as_str


ln1 = ListNode(2, ListNode(4, ListNode(3)))
ln2 = ListNode(5, ListNode(6, ListNode(4)))
print(Solution().addTwoNumbers(ln1, ln2))
