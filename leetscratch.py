import operator
def evalRPN(tokens):
    operations = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
        '/': operator.truediv,

    }
    stack = []

    for i in tokens:
        try:
            stack.append(int(i))
        except ValueError:
            opr = operations[i]
            num1 = stack.pop()
            num2 = stack.pop()

            stack.append(int(opr(num2, num1)))
    return stack.pop()

