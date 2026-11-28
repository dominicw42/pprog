mkdir -p ~/Desktop/ostatni_zestaw && cd ~/Desktop/ostatni_zestaw

cat << 'EOF' > months_mod.py
# Modul pomocniczy do nazw miesiecy

def month(n):
    # Zwraca nazwe miesiaca dla numeru od 1 do 12
    months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]
    if 1 <= n <= 12:
        return months[n - 1]
    return "Invalid month"
EOF

cat << 'EOF' > text_stats_mod.py
# Modul pomocniczy do liczenia wystapien litery w tekscie

def count_letter(text, letter):
    # Zlicza ile razy konkretny znak wystepuje w tekscie
    count = 0
    for ch in text:
        if ch == letter:
            count += 1
    return count
EOF

cat << 'EOF' > range_mod.py
# Modul pomocniczy do sprawdzania przedzialu <x, y>

def in_range(number, x, y):
    # Domkniete granice <x, y>, wiec uzywamy <= po obu stronach
    return x <= number <= y
EOF

cat << 'EOF' > card_mod.py
# Modul pomocniczy do maskowania numeru karty

def hide(card_number):
    # Zostawiamy 2 pierwsze i 4 ostatnie znaki, srodek zamieniamy na gwiazdki
    s = str(card_number)
    if len(s) <= 6:
        return s
    return s[:2] + "*" * (len(s) - 6) + s[-4:]
EOF

cat << 'EOF' > zadania_funkcje_rekurencja.py
import months_mod
import text_stats_mod
import range_mod
import card_mod


# 1.
def main_1():
    # W zadaniu jest prosba o wypisanie miesiaca 7 (zostawiam input pod komentarzem)
    # n = int(input("Enter month number: "))
    n = 7
    print(f"The name of month {n} is {months_mod.month(n)}")


# 2.
def main_2():
    sample_text = "You never get a second chance to make a first impression"
    target_letter = "e"
    print(sample_text)
    print(f"The number of letter '{target_letter}': {text_stats_mod.count_letter(sample_text, target_letter)}")


# 3.
def main_3():
    num = 7
    low, high = 2, 15
    ans = "yes" if range_mod.in_range(num, low, high) else "no"
    print(f"A number: {num}")
    print(f"Number {num} in the range <{low},{high}>: {ans}")


# 4.
def main_4():
    card = "5290312400019022"
    print(card_mod.hide(card))


# 5.
def f_5(binary_number):
    # Pusty napis to niepoprawna liczba binarna, kazdy znak musi byc '0' albo '1'
    if not binary_number:
        return False
    for ch in binary_number:
        if ch not in ("0", "1"):
            return False
    return True


# 6.
def f_6(amount_to_pay):
    # Zachlannie bierzemy najwieksze dostepne nominaly (5, potem 2, na koniec 1)
    coins = 0
    for coin in (5, 2, 1):
        coins += amount_to_pay // coin
        amount_to_pay %= coin
    return coins


# 7.
def f_7(number, even):
    # Sumujemy albo parzyste, albo nieparzyste cyfry danej liczby
    total = 0
    for ch in str(abs(number)):
        digit = int(ch)
        if even and digit % 2 == 0:
            total += digit
        elif not even and digit % 2 != 0:
            total += digit
    return total


# 8.
def f_8(x, y):
    # Liczymy ujemne liczby parzyste w domknietym przedziale <x, y>
    count = 0
    for num in range(x, y + 1):
        if num < 0 and num % 2 == 0:
            count += 1
    return count


# 9.
def f_9(n1, n2, n3):
    # True jesli chociaz jedna z liczb jest ujemna
    return n1 < 0 or n2 < 0 or n3 < 0


# 10.
def f_10(n):
    # Gwiazdki rozdzielone slashem, np. 4 -> "*/*/*/*"
    if n <= 0:
        return ""
    return "/".join(["*"] * n)


# 11.
def f_11(n):
    # Sklejamy liczby od 1 do n w jeden ciag znakow
    return "".join(str(i) for i in range(1, n + 1))


# 12.
def f_12(number1, number2, operator):
    if operator == "+":
        return number1 + number2
    elif operator == "-":
        return number1 - number2
    elif operator == "*":
        return number1 * number2
    elif operator == "%":
        return number1 % number2
    elif operator == "**":
        return number1 ** number2
    return None


# 13.
def f_13(detector):
    # '+' to wejscie (+1), '--' to wyjscie (-1)
    people = 0
    i = 0
    while i < len(detector):
        if detector[i:i+2] == "--":
            people -= 1
            i += 2
        elif detector[i] == "+":
            people += 1
            i += 1
        else:
            i += 1
        if people >= 3:
            return True
    return False


# 14.
def f_14(n):
    # 1. wyraz = 0, 2. wyraz = 1, kolejne to suma dwoch poprzednich
    if n <= 1:
        return 0
    if n == 2:
        return 1
    a, b = 0, 1
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b


# 15.
def f_15(palindrome):
    # Porownujemy napis z jego odwrocona wersja
    return palindrome == palindrome[::-1]


# 16.
def f_16(sentence):
    # Wywalamy spacje ze zdania
    return sentence.replace(" ", "")


# 17.
def f_17(number):
    # Sumujemy cyfry, ktore wystepuja wiecej niz jeden raz (kazda powtorzona cyfra wchodzi do sumy)
    s = str(abs(number))
    total = 0
    for ch in s:
        if s.count(ch) > 1:
            total += int(ch)
    return total


# 18.
def is_prime(num):
    if num < 2:
        return False
    for d in range(2, int(num ** 0.5) + 1):
        if num % d == 0:
            return False
    return True

def f_18(n):
    # Szukamy n-tej liczby pierwszej po kolei
    found = 0
    candidate = 2
    while True:
        if is_prime(candidate):
            found += 1
            if found == n:
                return candidate
        candidate += 1


# 19.
def f_19(number1, number2, number3):
    # Roznica miedzy najwieksza a najmniejsza z trzech liczb
    nums = [number1, number2, number3]
    return max(nums) - min(nums)


# 20.
def f_20(name):
    # Akronim z pierwszych liter kazdego slowa
    return "".join(word[0] for word in name.split() if word)


# 21.
def f_21(password):
    # Co najmniej 6 znakow i kazdy znak unikalny (brak powtorzen)
    if len(password) < 6:
        return False
    return len(set(password)) == len(password)


# 22.
def f_22(expression):
    # Jednocyfrowe liczby rozdzielone + i -
    if not expression:
        return 0
    total = 0
    sign = 1
    for ch in expression:
        if ch == "+":
            sign = 1
        elif ch == "-":
            sign = -1
        elif ch.isdigit():
            total += sign * int(ch)
    return total


# 23.
def f_23(x, y):
    # Podzielne przez 2 i 3 (czyli przez 6), ale niepodzielne przez 4
    total = 0
    for num in range(x, y + 1):
        if num % 2 == 0 and num % 3 == 0 and num % 4 != 0:
            total += num
    return total


# 24.
def f_24(text):
    # Rozdzielamy wszystkie znaki myślnikiem
    return "-".join(text)


# 25.
def f_25(product_code):
    # 4 cyfry: czwarta to reszta z dzielenia sumy pierwszych trzech przez 7
    if len(product_code) != 4 or not product_code.isdigit():
        return False
    d1, d2, d3, d4 = (int(ch) for ch in product_code)
    return ((d1 + d2 + d3) % 7) == d4


# 26.
def f_26(dice):
    # Zwraca cyfre wystepujaca najdluzej pod rzad
    if not dice:
        return None
    best_digit = dice[0]
    best_streak = 1
    curr_digit = dice[0]
    curr_streak = 1

    for ch in dice[1:]:
        if ch == curr_digit:
            curr_streak += 1
        else:
            curr_digit = ch
            curr_streak = 1

        if curr_streak > best_streak:
            best_streak = curr_streak
            best_digit = curr_digit

    return int(best_digit)


# 27.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    if n > 1:
        return n * factorial(n - 1)


# 28.
def sum_natural(n):
    # Rekurencyjna suma liczb naturalnych od 1 do n
    if n <= 1:
        return n
    return n + sum_natural(n - 1)


# 29.
def power(x, n):
    # Rekurencyjne potegowanie x^n
    if n == 0:
        return 1
    return x * power(x, n - 1)


def main():
    main_1()
    print()

    main_2()
    print()

    main_3()
    print()

    main_4()
    print()

    print(f_5("101101"), f_5("1311a10100"))
    print()

    print(f_6(23), f_6(8), f_6(2), f_6(0))
    print()

    print(f_7(3124, True), f_7(3124, False), f_7(20576, False), f_7(20576, True), f_7(13115, True))
    print()

    print(f_8(-7, 8), f_8(-1, 11))
    print()

    print(f_9(11, 6, -4), f_9(5, 4, 14))
    print()

    print(f_10(4), f_10(1))
    print()

    print(f_11(11), f_11(4))
    print()

    print(f_12(2, 3, "+"), f_12(2, 3, "%"), f_12(2, 3, "**"), f_12(2, 3, "*"), f_12(2, 3, "-"))
    print()

    print(f_13("+-+++-+---"), f_13("+-+-+-+-"), f_13("+-++-+--"), f_13("+-++-++-+---"))
    print()

    print(f_14(5), f_14(9))
    print()

    print(f_15("radar"), f_15("12-11-21"), f_15("book"))
    print()

    print(f_16("integrated development environment"))
    print(f_16("A programming language is a system of notation for writing computer programs"))
    print()

    print(f_17(1027), f_17(230335), f_17(513553007))
    print()

    print(f_18(1), f_18(5))
    print()

    print(f_19(7, 4, 9), f_19(2, 12, 8))
    print()

    print(f_20("Internet of Things"), f_20("For Your Information"), f_20("Python"))
    print()

    print(f_21("ax15"), f_21("book123"), f_21("A2water3"), f_21("qwerty"), f_21(""))
    print()

    print(f_22("2+3"), f_22("3+8+1"), f_22("2+3-4+5-0"))
    print()

    print(f_23(1, 20), f_23(10, 30))
    print()

    print(f_24("Univesity"), f_24("UE"), f_24("x"), f_24(""))
    print()

    print(f_25("1082"), f_25("2035"), f_25("1114"), f_25("7071"))
    print()

    print(f_26("5233165554211"), f_26("2133"))
    print()

    print("5! =", factorial(5))
    print()

    print("Sum <1,10> =", sum_natural(10))
    print()

    print("5^3 =", power(5, 3))


if __name__ == "__main__":
    main()