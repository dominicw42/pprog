import queue

def decimal_to_binary(number):
    if number == 0:
        return "0"
    stack = queue.LifoQueue()
    n = number
    while n > 0:
        stack.put(n % 2)
        n //= 2
    binary_str = ""
    while not stack.empty():
        binary_str += str(stack.get())
    return binary_str

num = int(input("Enter a natural number: "))
print("Natural number:", num)
print("Binary number:", decimal_to_binary(num))
