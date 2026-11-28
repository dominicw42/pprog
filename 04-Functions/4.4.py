import math

# 1.
def triangle_area(a, b, c):
    # Wzor Herona: najpierw polowa obwodu (s), potem pierwiastek z iloczynu
    s = (a + b + c) / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    return area

# Wczytanie bokow z klawiatury (zostawiam zakomentowane zeby skrypt nie blokowal przy odpalaniu)
# a = float(input("Enter side a: "))
# b = float(input("Enter side b: "))
# c = float(input("Enter side c: "))
# print(f"The area of a triangle with sides {a}, {b}, {c} is {triangle_area(a, b, c)}")

print(f"The area of a triangle with sides 3, 4, 5 is {triangle_area(3, 4, 5)}")
print(f"The area of a triangle with sides 5, 12, 13 is {triangle_area(5, 12, 13)}")
print(f"The area of a triangle with sides 7, 24, 25 is {triangle_area(7, 24, 25)}")
print()


# 2.
def sum_digits(number):
    # Bierzemy wartosc bezwzgledna, zeby minus nie robil problemow jako znak
    digits_str = str(abs(number))
    total = 0
    for ch in digits_str:
        total += int(ch)
    return total

# Odkomentuj nizej, zeby wpisywac liczbe z klawiatury:
# any_number = int(input('Enter integer number: '))
any_number = -1234
result_digits = sum_digits(any_number)
print(f"The sum of the digits in the number {any_number} is {result_digits}")
print()


# 3.
def pts_to_grade(points):
    # Sprawdzamy od najwyzszego progu w dol, zeby warunki sie nie mylily
    if points >= 18:
        grade = 'Excellent'
    elif points >= 14:
        grade = 'Good'
    elif points >= 10:
        grade = 'Satisfactory'
    else:
        grade = 'Fail'
    return grade

test_result = 15
final_grade = pts_to_grade(test_result)
print(f"You scored {test_result} points on the test. Your final grade is {final_grade}")
print()


# 4.
def day_name(day_number):
    if day_number == 1:
        result = 'Monday'
    elif day_number == 2:
        result = 'Tuesday'
    elif day_number == 3:
        result = 'Wednesday'
    elif day_number == 4:
        result = 'Thursday'
    elif day_number == 5:
        result = 'Friday'
    elif day_number == 6:
        result = 'Saturday'
    elif day_number == 7:
        result = 'Sunday'
    else:
        result = 'Invalid day number'
    return result

print('The name of day 5 in the week is', day_name(5))
print('The name of day 3 in the week is', day_name(3))
print('The name of day 7 in the week is', day_name(7))
print()


# 5.
ICAO_ALPHABET = {
    'A': 'Alfa', 'B': 'Bravo', 'C': 'Charlie', 'D': 'Delta', 'E': 'Echo',
    'F': 'Foxtrot', 'G': 'Golf', 'H': 'Hotel', 'I': 'India', 'J': 'Juliett',
    'K': 'Kilo', 'L': 'Lima', 'M': 'Mike', 'N': 'November', 'O': 'Oscar',
    'P': 'Papa', 'Q': 'Quebec', 'R': 'Romeo', 'S': 'Sierra', 'T': 'Tango',
    'U': 'Uniform', 'V': 'Victor', 'W': 'Whiskey', 'X': 'X-ray', 'Y': 'Yankee',
    'Z': 'Zulu'
}

def icao_word(letter):
    # Zamieniamy na wielka litere, zeby dzialalo niezaleznie od wielkosci znakow
    return ICAO_ALPHABET.get(letter.upper(), letter)

# Odkomentuj nizej, zeby wpisac imie z klawiatury:
# name_input = input("Enter a name: ")
name_input = "Jan"
spelled = [icao_word(ch) for ch in name_input if ch.isalpha()]
print("ICAO spelling:", " ".join(spelled))
print()


# 6.
def time_string(hours, minutes, time_format):
    if time_format == '24':
        # :02d dopisuje zero z przodu do jednocyfrowych liczb (np. 8 -> 08)
        return f"{hours:02d}:{minutes:02d}"
    elif time_format == '12':
        suffix = "am" if hours < 12 else "pm"
        # W systemie 12h polnoc i poludnie to 12, a reszta to hours % 12
        hour_12 = hours % 12
        if hour_12 == 0:
            hour_12 = 12
        # Minuty zawsze dwucyfrowe, godzina bez zera z przodu zgodnie z przykladami
        return f"{hour_12}:{minutes:02d}{suffix}"
    else:
        return "Invalid format"

print(time_string(15, 38, '24'))
print(time_string(8, 3, '24'))
print(time_string(0, 5, '24'))
print(time_string(11, 15, '12'))
print(time_string(0, 7, '12'))
print(time_string(7, 30, '12'))
print(time_string(12, 46, '12'))
print(time_string(13, 10, '12'))
print(time_string(19, 2, '12'))
