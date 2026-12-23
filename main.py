# import
import random
from turtle import *

# gradient bg
colormode(255) # returns the color mode | sets it to 1.0 or 255
speed(0)
pensize(2)

# starting color
r, g , b = 255, 0, 255

# end color
r_end, g_end, b_end = 102, 9, 88

steps = 400

# how much color value will change
r_step = (r_end - r) / steps
g_step = (g_end - g) / steps
b_step = (b_end - b) / steps

# starting point
penup()
goto(-200, 200)
pendown()

for i in range(steps):
    color(int(r), int(g), int(b))
    forward(400)

    # move down 1 pixel
    penup()
    setposition(-200, 200 - (i + 1))
    pendown()

    # updating the color
    r += r_step
    g += g_step
    b += b_step

# sun silhoutte

color("#000000")
left(90)
penup()
home()
goto(0, 100)
pendown()

begin_fill()
circle(-100)
end_fill()

# land silhoutte

penup()
goto(0, -30)
pendown()

begin_fill()
forward(200)
right(90)
forward(170)
right(90)
forward(400)
right(90)
forward(170)
right(90)
forward(200)
end_fill()
penup()

# tree silhoutte
color("#000000")

goto(-150, -40)
pendown()
left(90)
def branch(branch_len):
    if branch_len > 10:
        angle = 30
        forward(branch_len)
        left(angle)
        branch(branch_len*0.7)
        right(angle*2)
        branch(branch_len*0.7)
        left(angle)
        backward(branch_len)

branch(40)

goto(150, -40)
pendown()
def branch(branch_len):
    if branch_len > 10:
        angle = 30
        forward(branch_len)
        left(angle)
        branch(branch_len*0.7)
        right(angle*2)
        branch(branch_len*0.7)
        left(angle)
        backward(branch_len)

branch(40)

done()