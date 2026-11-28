# 2.
import figures
import turtle

# Konfiguracja okna
window = turtle.Screen()
window.bgcolor("lightgreen")

# Ustawiamy domyslnego zolwia z modulu turtle (z niego korzystaja funkcje w figures.py)
turtle.speed(5)

def move_to(x, y):
    # Podnosimy pisak, przenosimy zolwia w nowe miejsce i opuszczamy pisak
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()

# Dwa kwadraty w roznych miejscach
move_to(-200, 150)
figures.draw_square(80)

move_to(100, 150)
figures.draw_square(60)

# Dwa trojkaty w roznych miejscach
move_to(-200, -20)
figures.draw_trangle(90)

move_to(100, -20)
figures.draw_trangle(70)

# Dwa prostokaty w roznych miejscach
move_to(-200, -120)
figures.draw_rectangle(110, 50)

move_to(100, -120)
figures.draw_rectangle(80, 40)

# Chowamy zolwia i trzymamy okno otwarte
turtle.hideturtle()
window.mainloop()
