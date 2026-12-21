import math as m
import matplotlib 
matplotlib.use("Agg")
import matplotlib.pyplot as plt

degree = 45
v0 = 30
theta = m.radians(degree)
dt = 0.1
t = 0
g = -9.8
rho = 1.225
C_d = 0.47
Area = 0.00317
mass = 0.057

# Simulate positions using drag or NO drag
def simulate(use_drag):
    x_pos =[]
    y_pos = []
    ball_y = 200
    ball_x = 0

    v_x = v0 * m.cos(theta)
    v_y = v0 * m.sin(theta)

    # NO DRAG
    if use_drag == False:
        # x and y position
        while ball_y > 0:
            ball_x += v_x*dt

            v_y += g*dt
            ball_y += v_y*dt

            t += dt

            x_pos.append(ball_x)
            y_pos.append(ball_y)

    # DRAG
    if use_drag == True:
        # x and y position
        while ball_y > 0:
            v = m.sqrt(v_y**2 + v_x**2)

            # x acceleration, velocity, position
            ax = (((1/2) * rho * C_d * Area * (v*v_x))/mass) - g
            v_x += ax*dt
            ball_y += v_x*dt    

            # y acceleration, velocity, position
            ay = (((1/2) * rho * C_d * Area * (v*v_y))/mass) + g
            v_y += ay*dt
            ball_y += v_y*dt
            
            t += dt

            y_pos.append(ball_y)
            x_pos.append(ball_x)

    return x_pos, y_pos

x, y = simulate(True)
x_nd, y_nd = simulate(False)
