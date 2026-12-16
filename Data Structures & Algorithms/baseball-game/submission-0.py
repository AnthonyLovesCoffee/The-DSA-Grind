class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        final_score = 0

        for s in operations:
            if s == "+":
                stack.append(stack[-1] + stack[-2])
            elif s == "C":
                stack.pop()
            elif s == "D":
                stack.append(stack[-1] * 2)
            else:
                stack.append(int(s))
            
        return sum(stack)