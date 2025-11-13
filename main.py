from myfunctions import*
turtle.bgcolor("black")
bob.speed(0)

flower(0, 0, 100, "dodgerblue")

for times in range(12):
  home()
  bob.left(times*30+15)
  comet(100,-30,"pink")

for times in range(12):
  home()
  bob.left(times*30)
  polyon(3,100,"gray")
