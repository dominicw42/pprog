import queue

def evaluate_rpn_expr(expr):
    stack = queue.LifoQueue()
    for token in expr.split():
        if token == '=':
            return stack.get()
        elif token in ('+', '-', '*', '/'):
            b = stack.get()
            a = stack.get()
            if token == '+':
                stack.put(a + b)
            elif token == '-':
                stack.put(a - b)
            elif token == '*':
                stack.put(a * b)
            elif token == '/':
                stack.put(a / b)
        else:
            stack.put(float(token))

def evaluate_rpn_interactive():
    stack = queue.LifoQueue()
    print("Enter RPN tokens one by one (number, +, -, *, /, or =):")
    while True:
        token = input("> ").strip()
        if token == '=':
            if not stack.empty():
                print("Result:", stack.get())
            break
        elif token in ('+', '-', '*', '/'):
            b = stack.get()
            a = stack.get()
            if token == '+':
                stack.put(a + b)
            elif token == '-':
                stack.put(a - b)
            elif token == '*':
                stack.put(a * b)
            elif token == '/':
                stack.put(a / b)
        else:
            stack.put(float(token))

if __name__ == "__main__":
    test_expressions = [
        "2 3 + =",
        "2 4 1 + * =",
        "2 3 + 4 5 + * =",
        "8 3 1 + / 3 2 - 4 + * ="
    ]
    for expr in test_expressions:
        print(f"{expr}  -->  {evaluate_rpn_expr(expr)}")
    evaluate_rpn_interactive()
