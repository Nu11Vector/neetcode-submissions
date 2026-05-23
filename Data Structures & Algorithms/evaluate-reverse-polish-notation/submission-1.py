class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for x in tokens:
            if x.isdigit():
                stack.append(int(x))
            else:
             b=stack.pop()
             a=stack.pop()
             stack.append(eval(f"{a}{x}{b}"))
        return int(stack.pop())

        