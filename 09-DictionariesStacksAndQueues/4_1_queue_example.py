import queue

people = queue.Queue()
people.put('Michael')
people.put('Charlotte')
people.put('Olivia')

print('Number of queue elements:', people.qsize())
while not people.empty():
    print(people.get())
