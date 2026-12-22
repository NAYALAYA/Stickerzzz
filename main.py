# import
import random
from turtle import *

# gradient bg
colormode(255) # returns the color mode | sets it to 1.0 or 255
speed("fastest")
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
pendown()

circle(-300)

done()