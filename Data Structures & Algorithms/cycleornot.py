  if not head or not head.next:
            return False
        curr=head
        fast=head.next.next
        while fast and fast.next:
                curr=curr.next
                fast=fast.next.next
                if curr==fast:
                    return True
        return False
