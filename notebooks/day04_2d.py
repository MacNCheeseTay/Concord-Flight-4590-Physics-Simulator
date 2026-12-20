import math
import matplotlib.pyplot as plt #visualization, baseball being thrown and le curve



#a ball falling with air resistance, stepped with Euler.

gravity = 9.80665   # gravity [m/s^2]
dt = 0.001   # time step [s]
t_end = 30   # [s]
mass = 1.0 #in kilograms
air_density = 1.225 #per cubic meter (which is how thick air is at sea level)
drag_coefficient = 0.47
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


while height >= 0:
    speed = math.sqrt(velocity_x**2 + velocity_y**2)
    drag_force_x = 0.5 * air_density * drag_coefficient * area * speed * velocity_x
    drag_force_y = 0.5 * air_density * drag_coefficient * area * speed * velocity_y
    acceleration_x = -drag_force_x / mass
    acceleration_y = -gravity - drag_force_y / mass
    time +=dt

    #euler updates 
    x_points.append(horizontal_position)
    y_points.append(height)

    horizontal_position = horizontal_position + velocity_x * dt
    height = height + velocity_y * dt
    velocity_x = velocity_x + acceleration_x * dt
    velocity_y = velocity_y + acceleration_y * dt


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