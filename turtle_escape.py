

import turtle
import random


#setup
turtle.setup(400,400)                # Determine the window size
wn = turtle.Screen()                 # Get a reference to the window
wn.title("Handling keypresses!")     # Change the window title
wn.bgcolor("lightgreen")             # Set the background color



# turtle setup
tess = turtle.Turtle()               # Create our favorite turtle
tess.shape("turtle")
tess.color("black")
tess.penup()
tess.goto(0,0)


#maze setup
maze_maker = turtle.Turtle()
maze_maker.penup()
maze_maker.goto(50,90)
maze_maker.pendown()
maze_maker.pensize(5)
maze_maker.left
maze_maker.speed(0)
wall_length = 50
width = 10


# build the maze
for i in range(30):
   maze_maker.forward(wall_length)
   maze_maker.right(90)
   wall_length = wall_length + width


   door= 50
   wall_start = random.randint (1, (wall_length - 5))


   maze_maker.forward(wall_start)
   maze_maker.left(90)
   maze_maker.forward(37)
   maze_maker.left(180)
   maze_maker.forward(37)
   maze_maker.left(90)
   maze_maker.penup()
   maze_maker.forward(door+20)
   maze_maker.pendown()
   maze_maker.forward(wall_length-(wall_start))



# The next four functions are our "event handlers".
def h1():
 tess.forward(30)
def h2():
 tess.left(45)
def h3():
 tess.right(45)
def h4():
  wn.bye()                        # Close down the turtle window



# These lines "wire up" keypresses to the handlers we've defined.
wn.onkey(h1, "Up")
wn.onkey(h2, "Left")
wn.onkey(h3, "Right")
wn.onkey(h4, "q")



# Now we need to tell the window to start listening for events,
# If any of the keys that we're monitoring is pressed, its
# handler will be called.
wn.listen()
wn.mainloop()

