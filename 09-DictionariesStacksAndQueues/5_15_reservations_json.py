import json

def load_reservations(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data.get("reservations", [])

def count_rooms(reservations):
    return len(reservations)

def count_paid(reservations):
    return sum(1 for r in reservations if r.get("paid") is True)

def count_unpaid(reservations):
    return sum(1 for r in reservations if r.get("paid") is False)

def total_paid_value(reservations):
    return sum(r["nights"] * r["price_per_night"] for r in reservations if r.get("paid") is True)

def total_unpaid_value(reservations):
    return sum(r["nights"] * r["price_per_night"] for r in reservations if r.get("paid") is False)

if __name__ == "__main__":
    reservations = load_reservations("reservations.json")
    print("Number of rooms:", count_rooms(reservations))
    print("Number of paid reservations:", count_paid(reservations))
    print("Number of unpaid reservations:", count_unpaid(reservations))
    print(f"Total value of paid reservations: {total_paid_value(reservations):.2f}")
    print(f"Total value of unpaid reservations: {total_unpaid_value(reservations):.2f}")
