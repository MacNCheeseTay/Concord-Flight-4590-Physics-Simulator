"""Day 1 starter: a ball falling with no air resistance, stepped with Euler.

Run:  python examples/day01_falling_euler.py
This is the ONLY worked physics in the repo. Everything in engine/ is yours.
"""
g = 9.81      # gravity [m/s^2]
dt = 0.1      # time step [s]
t_end = 3.0   # [s]

t, y, v = 0.0, 100.0, 0.0   # time [s], height [m], velocity [m/s, up = +]

while t < t_end - 1e-12:
    a = -g            # acceleration from Newton's 2nd law (F = m*a, F = -m*g)
    y = y + v * dt    # Euler: new position uses OLD velocity
    v = v + a * dt    # Euler: new velocity uses acceleration
    t = t + dt

exact_y = 100.0 - 0.5 * g * t_end**2
print(f"Euler   y({t_end}) = {y:.3f} m")
print(f"Exact   y({t_end}) = {exact_y:.3f} m")
print(f"Error              = {abs(y - exact_y):.3f} m  (try dt = 0.05: does it halve?)")
