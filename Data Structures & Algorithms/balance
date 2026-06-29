
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.balance=0
        def dfs(node):
            if not node:
                return 0
            lh=dfs(node.left)
            rh=dfs(node.right)
            self.balance=max(self.balance,abs(lh-rh))
            if abs(lh-rh)>1:
                return -1
            return 1 + max(lh,rh)
        dfs(root)
        if self.balance>1:
            return False
        return True

