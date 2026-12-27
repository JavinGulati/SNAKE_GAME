from turtle import Screen , Turtle


screen = Screen()
screen.setup(width = 600 , height = 600)

screen.bgcolor("black")
screen.title("SNAKE GAME")

for i in range(3):

    tim = Turtle()
    tim.color("white")
    tim.shape("square")
    tim.setx(-i*20)
tim.sety(0)


screen.exitonclick()
