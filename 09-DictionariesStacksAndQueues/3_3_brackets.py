import queue

expression1 = "[(2+3)*4+5]/6-{(7*8)+[4]}"
expression2 = "[(2+3]/4)"
expression3 = "(2-3*4+(5/6)"

def brackets_ok(expression):
    stack = queue.LifoQueue()
    matching = {')': '(', ']': '[', '}': '{'}
    for char in expression:
        if char in '([{':
            stack.put(char)
        elif char in ')]}':
            if stack.empty():
                return False
            if stack.get() != matching[char]:
                return False
    return stack.empty()

for idx, expr in enumerate([expression1, expression2, expression3], start=1):
    print(f"Expression {idx}:", "OK" if brackets_ok(expr) else "NOT correct")
