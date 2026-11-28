import queue

stack = queue.LifoQueue()
for num in [2, 3, 7, 4, 1, 9, 8]:
    stack.put(num)

last1 = stack.get()
last2 = stack.get()
print("Sum of the last two numbers:", last1 + last2)

remaining_sum = 0
while not stack.empty():
    remaining_sum += stack.get()

print("Sum of the remaining elements:", remaining_sum)
