import turtle
bob=turtle.Turtle()

#flowere
def flower(x,y,size,c):
    bob.color(c)
    for times in range(20):
        jump(x,y)
        bob.setheading(0)
        bob.left(times * 18)
        comet(size,8,c)

#comet
def comet(distance,angle,c):
    bob.color(c)
    for times in range(12):
        bob.width(3)
        bob.forward(distance)
        bob.left(angle)

#jump
def jump(x,y):
  bob.penup()
  bob.goto(x,y)
  bob.pendown()

#square
def polyon(sides,distance,c):
    bob.color(c)
    angle=360/sides
    for times in range(sides):
        bob.width(3)
        bob.forward(distance)
        bob.left(angle)

#home
def home():
    bob.penup()
    bob.home()
    bob.pendown()

