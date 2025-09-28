import turtle

ablak = turtle.Screen()
ablak.bgcolor("lightblue")
ablak.title("Alakzat")

alakzat = turtle.Turtle()
alakzat.pensize(5)
alakzat.color("black")

oldal_hossz = 100
szog = 72  # 360 / 5

for i in range(5):
    alakzat.forward(oldal_hossz)
    alakzat.right(szog)

ablak.exitonclick()