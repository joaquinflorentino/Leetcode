class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operations = ['+', '-', '*', '/']
        tokenStack = []
        for i in range(len(tokens)):
            if tokens[i] not in operations:
                tokenStack.append(int(tokens[i]))
            else:
                operand2 = tokenStack.pop()
                operand1 = tokenStack.pop()
                operation = tokens[i]
                if operation == '+':
                    tokenStack.append(operand1 + operand2)
                elif operation == '-':
                    tokenStack.append(operand1 - operand2)
                elif operation == '*':
                    tokenStack.append(operand1 * operand2)
                else:
                    tokenStack.append(int(operand1 / operand2))
        return tokenStack[0]