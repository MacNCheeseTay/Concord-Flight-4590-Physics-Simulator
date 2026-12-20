#a ball falling with no air resistance, stepped with Euler.

gravity = 9.80665   # gravity [m/s^2]
dt = 0.001   # time step [s]
t_end = 3.0   # [s]

time, height, velocity = 0.0, 100.0, 0.0   # time [s], height [m], velocity [m/s, up = +]

while time < t_end - 1e-12:
    acceleration = -gravity            # acceleration from Newton's 2nd law (F = m*a, F = -m*g)
    height = height + velocity * dt    # Euler: new position uses OLD velocity
    velocity = velocity + acceleration * dt    # Euler: new velocity uses acceleration
    time = time + dt

exact_y = 100.0 - 0.5 * gravity * t_end**2
print(f"Euler   y({t_end}) = {height:.3f} m")
print(f"Exact   y({t_end}) = {exact_y:.3f} m")
print(f"Error              = {abs(height - exact_y):.3f} m")
"""
important note: as you half the timesteps, the error becomes thinner by half
"""