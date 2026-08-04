import java.util.*;
import java.lang.*;
import java.io.*;

class ListNode {
    int val;
    ListNode next;
    
    ListNode(int val) {
        this.val = val;
        this.next = null;
    }
}

class Codechef {

    public static ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        ListNode dummyHead = new ListNode(0);
        ListNode current = dummyHead;
        int carry = 0;

        while (l1 != null || l2 != null || carry > 0) {
            int sum = carry;

            if (l1 != null) {
                sum += l1.val;
                l1 = l1.next;
            }

            if (l2 != null) {
                sum += l2.val;
                l2 = l2.next;
            }

            carry = sum / 10;
            current.next = new ListNode(sum % 10);
            current = current.next;
        }

        return dummyHead.next;
    }

    public static void main (String[] args) throws java.lang.Exception {
        Scanner sc = new Scanner(System.in);

        if (!sc.hasNextInt()) return;

        int n = sc.nextInt();
        ListNode dummy1 = new ListNode(0);
        ListNode curr1 = dummy1;
        for (int i = 0; i < n; i++) {
            curr1.next = new ListNode(sc.nextInt());
            curr1 = curr1.next;
        }

        int m = sc.nextInt();
        ListNode dummy2 = new ListNode(0);
        ListNode curr2 = dummy2;
        for (int i = 0; i < m; i++) {
            curr2.next = new ListNode(sc.nextInt());
            curr2 = curr2.next;
        }

        ListNode resultHead = addTwoNumbers(dummy1.next, dummy2.next);

        ListNode temp = resultHead;
        while (temp != null) {
            System.out.print(temp.val + (temp.next != null ? " " : ""));
            temp = temp.next;
        }
        System.out.println();

        sc.close();
    }
}