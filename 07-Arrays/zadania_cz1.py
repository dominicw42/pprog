# 1.
arr = [2, 3, 7, 5, 4]

print(arr)
print("Number of elements:", len(arr))
print("First value:", arr[0])
print("Second value:", arr[1])
print("Last value:", arr[len(arr) - 1])
# Bez ujemnego indeksu: dlugosc minus 2 daje przedostatni element
print("Last but one value:", arr[len(arr) - 2])
print("Sum of first and last:", arr[0] + arr[len(arr) - 1])
# Srodkowy element dla tablicy 5-elementowej ma indeks 2
print("Middle value:", arr[len(arr) // 2])

for item in arr:
    print(item, end=" ")
print()
print()


# 2.
arr_mod = [1, 2, 3, 4, 5]
print("Array:", arr_mod)

# Odejmujemy 1 od pierwszego elementu
arr_mod[0] -= 1
print("Array:", arr_mod)

# Zwiekszamy ostatni element o 4
arr_mod[-1] += 4
print("Array:", arr_mod)

# Mnozymy srodkowy element razy 2
arr_mod[len(arr_mod) // 2] *= 2
print("Array:", arr_mod)
print()


# 3.
def weekday(n):
    weekdays = ["Monday", "Tuesday", "Wednesday",
                "Thursday", "Friday", "Saturday", "Sunday"]
    # Indeksowanie w Pythonie leci od zera, dlatego robimy n - 1
    return weekdays[n - 1]

for day_num in [1, 4, 7]:
    print(f"Day {day_num}: {weekday(day_num)}")
print()


# 4.
shopping_list = [
    "milk", "bread", "eggs", "butter", "cheese",
    "tomatoes", "potatoes", "carrots", "onions", "garlic"
]

# Kazdy produkt w osobnej linijce
for item in shopping_list:
    print(item)
print()


# 5.
computer_games = [
    "Minecraft", "Fortnite", "Cyberpunk 2077", "The Witcher 3",
    "League of Legends", "Valorant", "Grand Theft Auto V",
    "Elden Ring", "Apex Legends", "Call of Duty: Warzone"
]

# Wbudowana sorted() uklada alfabetycznie bez ruszania oryginalu
sorted_games = sorted(computer_games)
i = 0
while i < len(sorted_games):
    print(f"{i + 1}. {sorted_games[i]}")
    i += 1
print()


# 6.
polish_license_plates = [
    'KR5233F', 'PO6987E', 'KR16179', 'BI7192L', 'KK12255',
    'WA7930T', 'SK6922I', 'KK61108', 'KR90538', 'BI8052Q',
    'KK54985', 'LU4864U'
]

counter = 1
for car_number in polish_license_plates:
    # Krakowskie rejestracje zaczynaja sie na KR lub KK
    if car_number.startswith(('KR', 'KK')):
        print(counter, car_number)
        counter += 1
print()


# 7.
test_results = [
    False, True, False, True, True,
    True, True, False, True, True,
    False, True, True, True, False
]

question_number = len(test_results)

correct_answers = 0
for answer in test_results:
    if answer:
        correct_answers += 1

incorrect_answers = question_number - correct_answers
percentage_correct = (correct_answers / question_number) * 100

print('TEST STATISTICS')
print('===============')
print('Number of questions:', question_number)
print('Number of correct answers:', correct_answers)
print('Number of incorrect answers:', incorrect_answers)
print(f'Percentage of correct answers: {percentage_correct:.2f}%')
print()


# 8.
temperatures = [
    3, 7, 1, -2, 6, -4, 5, 1, 2, 3,
    4, -1, 0, 2, -1, -2, 5, -2, 7, 2,
    -1, 4, 1, -4, 2, 3, 6, 7, 5, 7
]

measurements = len(temperatures)

temp_total = 0
for temp in temperatures:
    temp_total += temp
avg_temp = temp_total / measurements

min_temp = min(temperatures)
max_temp = max(temperatures)

negative_temp = 0
i = 0
while i < measurements:
    if temperatures[i] < 0:
        negative_temp += 1
    i += 1

print("TEMPERATURE REPORT")
print("Month: March")
print("Number of measurements:", measurements)
print(f"Average temperature in the month: {avg_temp:.2f}")
print("Minimum temperature:", min_temp)
print("Maximum temperature:", max_temp)
print("Number of days with negative temperature:", negative_temp)
print()


# 9.
categories = ["Food", "Transport", "Rent", "Entertainment"]
expenses = [500, 150, 1000, 200]

# Szukamy najwyzszego wydatku i po jego indeksie bierzemy nazwe kategorii
max_expense = max(expenses)
max_idx = expenses.index(max_expense)
print("Most expensive category:", categories[max_idx], f"({max_expense})")
print()


# 10.
product_prices = [2999.99, 149.99, 499.99, 89.99, 1199.99, 349.99, 189.99, 99.99, 249.99, 999.99]
product_quantities = [5, 20, 10, 15, 7, 12, 25, 18, 9, 4]

total_stock_value = 0
# Mnozymy cene kazdego produktu przez liczbe sztuk na stanie
for i in range(len(product_prices)):
    total_stock_value += product_prices[i] * product_quantities[i]

print(f"Total value of goods: {total_stock_value:.2f}")
print()


# 11.
def bubble_sort(arr):
    # Kopiujemy liste, zeby nie psuc oryginalu przy wypisywaniu przed i po
    sorted_arr = arr.copy()
    n = len(sorted_arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if sorted_arr[j] > sorted_arr[j + 1]:
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
    return sorted_arr

car_fuel_consumption = [7.2, 6.8, 7.5, 7.0, 7.1, 6.9, 7.3]
print(car_fuel_consumption)
sorted_car_fuel_consumption = bubble_sort(car_fuel_consumption)
print(sorted_car_fuel_consumption)

bank_transactions = [-150, -20, 300, -45, -60, 500, -120]
print(bank_transactions)
sorted_bank_transactions = bubble_sort(bank_transactions)
print(sorted_bank_transactions)
print()


# 12.
distances_traveled = [120, 150, 180, 90, 200, 175, 160]
print(sorted(distances_traveled))

daily_temperatures = [16, 17, 15, 14, 18, 19, 17, 15, 16, 18]
# reverse=True daje kolejnosc od najwyzszej do najnizszej
print(sorted(daily_temperatures, reverse=True))

file_names = [
    "report.docx", "presentation.pptx", "data.csv", "photo.jpg", "notes.txt",
    "invoice.pdf", "resume.docx", "budget.xlsx", "meeting.mp4", "schedule.pdf"
]
print(sorted(file_names))
