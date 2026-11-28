tic_tac_toe_board = [
    ['X', 'O', 'X'],
    [' ', 'X', 'O'],
    ['O', ' ', 'X']
]

# Lecimy po kazdym wierszu, a w srodku po pojedynczych polach
for row in tic_tac_toe_board:
    for cell in row:
        print(cell, end=" ")
    # Pusty print() zrzuca kursor do nowej linii po skonczeniu calego wiersza
    print()
print()


# 2.
# [Food, Transport, Utilities]
monthly_expenses = [
    [200, 50, 100],  # Week 1
    [180, 60, 110],  # Week 2
    [220, 55, 105],  # Week 3
    [210, 65, 95]    # Week 4
]

# Zmienne na sumy dla kategorii, tygodni i calego miesiaca
food_total = 0
transport_total = 0
utilities_total = 0
week_totals = []
total_expenses = 0

for week in monthly_expenses:
    # Dodajemy konkretne kolumny do odpowiednich kategorii
    food_total += week[0]
    transport_total += week[1]
    utilities_total += week[2]
    
    # Sumujemy wydatki z danego tygodnia i dorzucamy do listy
    week_sum = sum(week)
    week_totals.append(week_sum)
    total_expenses += week_sum

print('MONTHLY EXPENSES')
print('----------------')
print('Food:', food_total)
print('Transport:', transport_total)
print('Utilities:', utilities_total)
print('Week 1:', week_totals[0])
print('Week 2:', week_totals[1])
print('Week 3:', week_totals[2])
print('Week 4:', week_totals[3])
print('---------------')
print('TOTAL:', total_expenses)
print()


# 3.
meal_plan = [
    ["Oatmeal", "Grilled Chicken Salad", "Spaghetti"],
    ["Pancakes", "Sandwich", "Steak"],
    ["Smoothie", "Chicken Wrap", "Salmon"],
    ["Eggs", "Pasta", "Soup"],
    ["Toast", "Burrito", "Pizza"],
    ["Cereal", "Salad", "Fish Tacos"],
    ["Bagel", "Rice and Beans", "Stir-fry"]
]

def weekday(n):
    weekdays = ["Monday", "Tuesday", "Wednesday",
                "Thursday", "Friday", "Saturday", "Sunday"]
    return weekdays[n - 1]

# Laczy posilki z danego dnia w jeden napis oddzielony przecinkami
def day_meal_plan(meal_plan, day_number):
    # Odejmujemy 1 od numeru dnia, bo indeksy w liscie startuja od zera
    return ", ".join(meal_plan[day_number - 1])

print("WEEKLY MEAL PLAN")
print("(Breakfast, Lunch, Dinner)")
print("==========================")
for day in range(1, 8):
    print(f"{weekday(day)}: {day_meal_plan(meal_plan, day)}")
print()


# 4.
# A = Available (wolne), B = Booked (zajete)
cinema_seats = [
    ['A', 'A', 'B', 'A', 'A'],
    ['A', 'B', 'B', 'A', 'A'],
    ['A', 'A', 'A', 'A', 'B'],
    ['B', 'A', 'A', 'A', 'A'],
    ['A', 'B', 'A', 'A', 'A']
]

def seats_total(seats):
    total = 0
    for row in seats:
        total += len(row)
    return total

def seats_available(seats):
    available = 0
    for row in seats:
        for seat in row:
            if seat == 'A':
                available += 1
    return available

def seats_booked(seats):
    booked = 0
    for row in seats:
        for seat in row:
            if seat == 'B':
                booked += 1
    return booked

def seat_status(seats, row, place):
    # Uzytkownik podaje rzedy i miejsca od 1, wiec robimy -1 dla indeksow w Pythonie
    status = seats[row - 1][place - 1]
    if status == 'A':
        return "available"
    else:
        return "booked"

print('CINEMA INFORMATION TABLE')
print('Total seats:', seats_total(cinema_seats))
print('Seats available:', seats_available(cinema_seats))
print('Seats booked:', seats_booked(cinema_seats))
print('Seat in row 1, place 1:', seat_status(cinema_seats, 1, 1))
print('Seat in row 5, place 5:', seat_status(cinema_seats, 5, 5))
print('Seat in row 3, place 5:', seat_status(cinema_seats, 3, 5))
print()


# 5.
matrix = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
]

# Na glownej przekatnej indeks wiersza i kolumny jest taki sam (0,0; 1,1; 2,2)
for i in range(len(matrix)):
    matrix[i][i] = 1

for row in matrix:
    for val in row:
        print(val, end=" ")
    print()
