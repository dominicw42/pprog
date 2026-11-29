# Modul keyboard.py - funkcje do wczytywania roznych typow danych z klawiatury

def input_string(message):
    val = input(message)
    return val

def input_integer(message):
    val = int(input(message))
    return val

def input_real(message):
    val = float(input(message))
    return val

def input_boolean(message):
    # Zwraca True jak wpiszesz 'y' (niezaleznie od wielkosci liter), w przeciwnym razie False
    val = input(message)
    return val.strip().lower() == 'y'
