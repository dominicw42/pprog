# Modul figures.py - funkcje rysujace figury za pomoca zolwia (turtle)
import turtle

def draw_square(length):
    # Rysuje kwadrat o boku length
    for _ in range(4):
        turtle.forward(length)
        turtle.right(90)

def draw_trangle(length):
    # Rysuje trojkat rownoboczny (w tresci zadania jest literowka 'draw_trangle', wiec zachowujemy dokladnie te nazwe)
    for _ in range(3):
        turtle.forward(length)
        turtle.left(120)

def draw_rectangle(lenght_a, lenght_b):
    # Rysuje prostokat o bokach a i b (zachowujemy nazwy parametrow z tresci zadania)
    for _ in range(2):
        turtle.forward(lenght_a)
        turtle.right(90)
        turtle.forward(lenght_b)
        turtle.right(90)
