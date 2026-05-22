class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for x in tokens:
            if x not in "+-*/":
                stack.append(int(x))
            else:
             b=stack.pop()
             a=stack.pop()
             stack.append(int(eval(f"{a}{x}{b}")))
        return int(stack.pop())

        