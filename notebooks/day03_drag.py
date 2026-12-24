import math


#a ball falling with air resistance, stepped with Euler.

gravity = 9.80665   # gravity [m/s^2]
dt = 0.001   # time step [s]
t_end = 30   # [s]
mass = 1.0 #in kilograms
air_density = 1.225 #per cubic meter (which is how thick air is at sea level)
drag_cofficient = 0.47 
area = 0.05 #square meters

time, height, velocity = 0.0, 2000, 0.0   # time [s], height [m], velocity [m/s, up = +]
step =0
terminal_v = math.sqrt((2*mass* gravity) / (air_density*drag_cofficient * area))

while time < t_end - 1e-12:
    drag_force = 0.5 * air_density * velocity * abs(velocity) * drag_cofficient * area

    acceleration = -gravity - (drag_force / mass)

    height = height + velocity * dt    # Euler: new position uses OLD velocity
    velocity = velocity + acceleration * dt    # Euler: new velocity uses acceleration
    time = time + dt
    step +=1
    if step % 1000 == 0:
        print(f"t = {time:4.1f} s | v = {velocity:8.4f} m/s")


print("-" * 40)
print(f"Final velocity    = {velocity:.4f} m/s")
print(f"Terminal velocity = -{terminal_v:.4f} m/s")

"""
important note: as you half the timesteps, the error becomes thinner by half
"""