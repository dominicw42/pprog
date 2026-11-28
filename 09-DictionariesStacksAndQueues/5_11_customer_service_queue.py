import queue

customer_queue = queue.Queue()
ticket_number = 1

while True:
    print("1. New customer (take ticket)")
    print("2. Serve next customer")
    print("0. Quit")
    choice = input("Select an option: ").strip()

    if choice == '1':
        customer_queue.put(ticket_number)
        print(f"Customer received ticket #{ticket_number}")
        ticket_number += 1
    elif choice == '2':
        if not customer_queue.empty():
            print(f"Now serving customer with ticket #{customer_queue.get()}")
        else:
            print("No customers waiting in the queue.")
    elif choice == '0':
        break
    print()
