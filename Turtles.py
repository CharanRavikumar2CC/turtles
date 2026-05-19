import turtle
turtle.Screen().bgcolor("Red")
board=turtle.Turtle()

#Triangle
board.forward(100)

board.left(120)
board.forward(100)

board.left(120)
board.forward(100)
board.penup()

#Rectangle
board.goto(150,0)
board.pendown()
board.forward(100)
board.left(90)

board.forward(200)
board.left(90)

board.forward(100)
board.left(90)

board.forward(200)
board.left(90)

turtle.done()