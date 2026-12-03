/**
 * Definition for singly-linked list.
 * class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode(int x) {
 *         val = x;
 *         next = null;
 *     }
 * }
 */
public class Solution {
    public boolean hasCycle(ListNode head) {
        if(head == null || head.next == null)
        {
            return false;
        }
        ListNode temp = head;
        ListNode current = head;
        while(current != null && current.next != null)
        {
            temp = temp.next;
            current = current.next.next;
            if(temp == current)
            {
                return true;
            }
        }
        return false;
    }
}
