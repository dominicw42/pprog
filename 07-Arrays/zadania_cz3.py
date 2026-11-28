import random
import math
import MyArrays
import MyText

# 1.
arr1 = [3, 7, 1, 0, 4]
arr2 = [[2, 3], [7, 1], [0, 4]]
arr3 = [7 for i in range(5)]
arr4 = [i for i in range(1, 10)]
arr5 = [i * 2 for i in range(1, 10)]
arr6 = [random.randint(1, 20) for i in range(10)]
arr7 = [[] for i in range(5)]
arr8 = [[1 for i in range(2)] for j in range(4)]
arr9 = [[random.randint(1, 20) for i in range(3)] for j in range(5)]

arr_custom = [4, 0, 3]
arr_zeros = [0 for _ in range(15)]
arr_range = [i for i in range(1, 31)]
arr_rand_bin = [random.randint(0, 1) for _ in range(20)]
arr_false_2d = [[False for _ in range(2)] for _ in range(5)]

for idx, a in enumerate([arr1, arr2, arr3, arr4, arr5, arr6, arr7, arr8, arr9,
                         arr_custom, arr_zeros, arr_range, arr_rand_bin, arr_false_2d], 1):
    print(f"Tablica {idx}: {a}")
print()


# 2.
nums_even = [34, 7, 19, 4, 21, 8]
even_count = 0
i = 0
while i < len(nums_even):
    if nums_even[i] % 2 == 0:
        even_count += 1
    i += 1
print("Tablica:", nums_even)
print("Liczba parzystych:", even_count)
print()


# 3.
existed_arr = [15, 8, 31, 47, 2, 19]
print("existed array:", *existed_arr)
print("reverse array:", end=" ")
for i in range(len(existed_arr) - 1, -1, -1):
    print(existed_arr[i], end=" ")
print("\n")


# 4.
arr_pow = [8, 2, 5, 1, 9]
powered = [x ** 2 for x in arr_pow]
print("Array:", *arr_pow)
print("2nd power:", *powered)
print()


# 5.
nums_mm = [-15, 8, -31, 47, -2, 19]
min_val = nums_mm[0]
max_val = nums_mm[0]
for x in nums_mm:
    if x < min_val:
        min_val = x
    if x > max_val:
        max_val = x
print("Tablica:", nums_mm)
print(f"Min: {min_val}, Max: {max_val}")
print()


# 6.
arr_mean = [15, 8, 31, 47, 2, 19]
total_for = 0
for x in arr_mean:
    total_for += x
print("Tablica:", arr_mean)
print(f"Średnia (for): {total_for / len(arr_mean):.2f}")
print()


# 7.
total_while = 0
idx = 0
while idx < len(arr_mean):
    total_while += arr_mean[idx]
    idx += 1
print("Tablica:", arr_mean)
print(f"Średnia (while): {total_while / len(arr_mean):.2f}")
print()


# 8.
names = ["Genowefa", "Onufry", "Celestyna", "Alojzy", "Pankracy"]
longest_name = names[0]
for name in names:
    if len(name) > len(longest_name):
        longest_name = name
print("Names:", *names)
print("Longest name:", longest_name)
print()


# 9.
def star(n):
    return "*" * n

for val in [2, 6, 4, 9, 7]:
    print(f"{val}: {star(val)}")
print()


# 10.
def compare(array1, array2):
    if len(array1) != len(array2):
        return False
    for i in range(len(array1)):
        if array1[i] != array2[i]:
            return False
    return True

pairs_to_compare = [
    (["water", "book", "sky"], ["water", "book", "sky"]),
    ([True, False], [True, False, True]),
    ([5, 3, 1], [5, 3, 1]),
    ([3, 2, 1], [3, 2])
]

for a1, a2 in pairs_to_compare:
    print("Array1:", *a1)
    print("Array2:", *a2)
    res_text = "arrays are the same" if compare(a1, a2) else "arrays are different"
    print("Comparison:", res_text)
    print()


# 11.
first_arr = [4, 36, 12, 28, 9, 44, 5]
second_arr = [5, 1, 36]
diff = [x for x in first_arr if x not in second_arr]
print("Brakujące w drugiej tablicy:", *diff)
print()


# 12.
def bubblesort(array):
    arr = array.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

for sample in [[9, 2, 7, 1, 5], [100, -5, 23, 0, 42], [4, 3, 2, 1]]:
    print(f"{sample} -> {bubblesort(sample)}")
print()


# 13.
arr_unique = [2, 3, 2, 5, 8, 1, 9, 8]
unique_elems = [x for x in arr_unique if arr_unique.count(x) == 1]
print("Array:", *arr_unique)
print("Unique elements:", *unique_elems)
print()


# 14.
def occurs(number, array):
    return number in array

target_arr = [15, 38, 7, 23, 14]
# Odkomentuj linijke nizej, jesli chcesz wpisywac recznie z klawiatury:
# user_num = int(input("Podaj liczbe do sprawdzenia: "))
user_num = 23
print("Number:", user_num)
print("Array:", *target_arr)
if occurs(user_num, target_arr):
    print(f"Result: number {user_num} appears in the array")
else:
    print(f"Result: number {user_num} does not appear in the array")
print()


# 15.
# Przecinek na koncu jest obowiazkowy, inaczej Python uzna to za zwykly string!
single_tuple = ('computation',)
print("Wartość:", single_tuple, "| Typ:", type(single_tuple))
print()


# 16.
tup_rev = (10, 20, 30, 40, 50)
print("Tuple:", ",".join(map(str, tup_rev)))
print("Reverse order:", ",".join(map(str, tup_rev[::-1])))
print()


# 17.
nested_tup = ("Seven", [10, 20, 30], (5, 15, 25))
print(nested_tup[0])
print(nested_tup[1][2])
print()


# 18.
tup_count = (50, 20, 40, 50, 30, 50)
val_to_check = 50
print("Tuple:", ",".join(map(str, tup_count)))
print("Value:", val_to_check)
print("Number of occurrences:", tup_count.count(val_to_check))
print()


# 19.
seq = [7, 3, 8, 5, 2]
print("Numbers:", ",".join(map(str, seq)))
print("Second largest number:", MyArrays.second_largest(seq))
print("Median:", MyArrays.median(seq))
print("Smallest and largest number:", ",".join(map(str, MyArrays.min_max_array(seq))))
print("Numbers as a string:", MyArrays.array_to_minus_string(seq))
print()


# 20.
real_nums = [1.5, 4.2, 8.0, 2.7, 9.9, 5.1]
# Odkomentuj nizej zeby podac z klawiatury:
# threshold = float(input("Podaj próg liczbowy: "))
threshold = 4.5
greater_count = sum(1 for x in real_nums if x > threshold)
print(f"Tablica: {real_nums}, próg: {threshold} -> większych elementów: {greater_count}")
print()


# 21.
arr_eo = [7, 9, 2, 4, 5, 6]
print("Przed:", arr_eo)
arr_eo = [x for x in arr_eo if x % 2 == 0] + [x for x in arr_eo if x % 2 != 0]
print("Po:   ", arr_eo)
print()


# 22.
sub_arr = [3, 5, 1]
main_arr = [1, 2, 3, 4, 5, 6]
is_subset = all(item in main_arr for item in sub_arr)
print(f"Czy {sub_arr} jest podzbiorem {main_arr}? -> {is_subset}")
print()


# 23.
def rand_elem(array):
    return random.choice(array)

sample_items = ["jabłko", "banan", "wiśnia", "arbuz", "śliwka"]
print("Losowe owoce:", [rand_elem(sample_items) for _ in range(3)])
print()


# 24.
text_sample = "An apple a day keeps the doctor away"
print("Text:", text_sample)
print("Number of words:", MyText.word_count(text_sample))
print("Words from the longest:", ",".join(MyText.words_from_longest(text_sample)))
print("Words ordered alphabetically:", ",".join(MyText.words_alphabetically(text_sample)))
print()


# 25.
if HAS_MATPLOTLIB:
    plt.figure("Zadanie 25")
    plt.plot([1, 8], [3, 10])
    plt.title("Linia (1,3) -> (8,10)")
    plt.show()

# 26.
if HAS_MATPLOTLIB:
    x_quad = [n for n in range(-100, 101)]
    y_quad = [n ** 2 - 3 for n in x_quad]
    plt.figure("Zadanie 26")
    plt.plot(x_quad, y_quad)
    plt.title("f(x) = x^2 - 3")
    plt.show()

# 27.
if HAS_MATPLOTLIB:
    x_deg = [deg for deg in range(0, 361)]
    y_sin = [math.sin(math.radians(deg)) for deg in x_deg]
    plt.figure("Zadanie 27")
    plt.plot(x_deg, y_sin)
    plt.title("y = sin(x) [0-360 deg]")
    plt.show()
else:
    print("Pominięto rysowanie okienek wykresów (brak zainstalowanego matplotlib).")
print()


# 28.
arr_2x4 = [
    [1, 2, 3, 4],
    [5, 6, 7, 8]
]
for row in arr_2x4:
    print(*row)
print()


# 29.
arr_last_col = [
    [7, 3, 7, 9, 0],
    [2, 9, 0, 1, 5],
    [3, 8, 6, 4, 7],
    [8, 7, 1, 1, 5]
]
last_col_sum = sum(row[-1] for row in arr_last_col)
print("Suma ostatniej kolumny:", last_col_sum)
print()


# 30.
def create_2d_arr(x, y):
    return [[0 for _ in range(y)] for _ in range(x)]

arr_3x5 = create_2d_arr(3, 5)
for row in arr_3x5:
    print(*row)
print()


# 31.
mult_table = [
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0]
]
for r in range(5):
    for c in range(5):
        mult_table[r][c] = (r + 1) * (c + 1)

for row in mult_table:
    # Formatowanie :2d ladnie rowna jednocyfrowe i dwucyfrowe wyniki
    print(" ".join(f"{val:2d}" for val in row))
print()


# 32.
arr_search = [[-38, 19], [5, 40], [-7, 11], [29, 16]]
min_v = max_v = arr_search[0][0]
min_pos = max_pos = (0, 0)

for r in range(len(arr_search)):
    for c in range(len(arr_search[r])):
        val = arr_search[r][c]
        if val < min_v:
            min_v = val
            min_pos = (r, c)
        if val > max_v:
            max_v = val
            max_pos = (r, c)

print(f"Najmniejsza: {min_v} na pozycji (wiersz={min_pos[0]}, kolumna={min_pos[1]})")
print(f"Największa:  {max_v} na pozycji (wiersz={max_pos[0]}, kolumna={max_pos[1]})")
print()


# 33.
arr_swap_rows = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10],
    [11, 12, 13, 14, 15]
]
print("Przed zamianą wierszy:")
for row in arr_swap_rows:
    print(*row)

arr_swap_rows[0], arr_swap_rows[-1] = arr_swap_rows[-1], arr_swap_rows[0]

print("Po zamianie wierszy:")
for row in arr_swap_rows:
    print(*row)
print()


# 34.
arr_swap_cols = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 10],
    [11, 12, 13, 14, 15]
]
print("Przed zamianą kolumn:")
for row in arr_swap_cols:
    print(*row)

for row in arr_swap_cols:
    row[0], row[-1] = row[-1], row[0]

print("Po zamianie kolumn:")
for row in arr_swap_cols:
    print(*row)
print()


# 35.
def identity_matrix(n):
    return [[1 if r == c else 0 for c in range(n)] for r in range(n)]

def print_2d(matrix):
    for row in matrix:
        print(*row)
    print()

for size in [3, 5, 8]:
    print(f"Macierz jednostkowa {size}x{size}:")
    print_2d(identity_matrix(size))


# 36.
def transpose_matrix(m):
    rows = len(m)
    cols = len(m[0])
    return [[m[r][c] for r in range(rows)] for c in range(cols)]

matrices_to_transpose = [
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
    [[1, 2, 3, 4, 5], [6, 7, 8, 9, 0]],
    [[5, 6, 7, 8]]
]

for m in matrices_to_transpose:
    print("Transponowana:")
    print_2d(transpose_matrix(m))


# 37.
def flatten_2d(arr_2d):
    return [item for row in arr_2d for item in row]

matrices_2d = [
    [[2, 3], [1, 5]],
    [[5, 0, 3, 7, 5], [9, 0, 9, 1, 2]],
    [[2, 1], [3, 5], [7, 4], [2, 6]]
]

for m2d in matrices_2d:
    print(f"{m2d} -> {flatten_2d(m2d)}")
