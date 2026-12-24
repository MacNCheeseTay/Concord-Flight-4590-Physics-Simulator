import math
import matplotlib.pyplot as plt #visualization, baseball being thrown and le curve
import numpy as np


#a ball falling with air resistance, stepped with Euler.

gravity = 9.80665   # gravity [m/s^2]
dt = 0.001   # time step [s]
t_end = 30   # [s]
mass = 1.0 #in kilograms
air_density = 1.225 #per cubic meter (which is how thick air is at sea level)
drag_coefficient = 0.47
area = 0.05 #square meters
area = 0.05 #square meters
launch_speed = 30.0 #m/s
launch_angle = math.radians(45)
horizontal_position = 0.0 

#splitting the speed

velocity_x = launch_speed * math.cos(launch_angle)
velocity_y = launch_speed * math.sin(launch_angle)


time, height, velocity = 0.0, 0 , 0.0   # time [s], height [m], velocity [m/s, up = +]
step =0

#
x_points = [] #holds every horizontal psoition 
y_points = [] #holds every height 


# x, y, vx, vy packed together
state = np.array([0.0, 0.0, velocity_x, velocity_y])

while state[1] >= 0:             # state[1] is height
    x, y, vx, vy = state         # unpack so the math stays readable
    x_points.append(x)
    y_points.append(y)

    speed = math.sqrt(vx**2 + vy**2)
    drag = 0.5 * air_density * drag_coefficient * area * speed
    ax = -drag * vx / mass
    ay = -gravity - drag * vy / mass

    # how fast each of the 4 is changing
    rates = np.array([vx, vy, ax, ay])
    state = state + rates * dt   # one euler step, all 4 at once
    time += dt

# unpack the final values so your prints still work
horizontal_position, height, velocity_x, velocity_y = state


print(f"distance = {horizontal_position:.2f} m") #distance traveled 
print(f"flight time = {time:.2f} s") #flight time 
print(f"velocity_x = {velocity_x}")
print(f"velocity_y = {velocity_y}")
print(f"final height = {height}")

plt.plot(x_points, y_points)   # draw a line through every (distance, height) pair, in order

plt.xlabel("distance (m)")                # label the bottom axis
plt.ylabel("height (m)")                  # label the side axis
plt.title("ball thrown at 45°, 30 m/s")   # title across the top


plt.axis("equal")   # 1 m is the same length on both axes, so the arc isn't squashed
plt.grid(True)      # background grid lines to read values off

plt.savefig("plots/day04_path.png")   # save the chart as a picture in the plots folder

plt.show()   # open a window with the chart