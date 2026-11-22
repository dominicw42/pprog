# 1.
max_number = max(7, 5, 6, 3, 8, 2)
print('Max number of 7,5,6,3,8,2 is', max_number)

min_number = min(4, 7, 2, 3, 9, 8)
print('Min number of 4,7,2,3,9,8 is', min_number)

str_length = len("computer science")
print('The number of characters in "computer science" is', str_length)

# Wczytanie znaku z klawiatury (zostawiam zakomentowane zeby skrypt nie zawisl przy automatycznym odpalaniu)
# letter = input("Enter a letter: ")
# print("Letter:", letter)
letter = "a"
print("Letter (sample):", letter)

# Zamiana napisu na liczbe calkowita
num_from_str = int("20303")
print('Number representing "20303" is', num_from_str)

# Zapis binarny i szesnastkowy dla 304 (prefix 0b i 0x to standard w Pythonie)
bin_304 = bin(304)
print('Binary string for 304 is', bin_304)

hex_304 = hex(304)
print('Hexadecimal string for 304 is', hex_304)

# Kod Unicode znaku euro jako int
euro_code = ord("€")
print('Unicode code of € is', euro_code)

# Wartosc bezwzgledna z -17
abs_minus_17 = abs(-17)
print('Absolute value of -17 is', abs_minus_17)
