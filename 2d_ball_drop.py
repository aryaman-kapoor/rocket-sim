import math as m
import matplotlib 
matplotlib.use("Agg")
import matplotlib.pyplot as plt

degree = 45
v0 = 30
theta = m.radians(degree)
dt = 0.0001
g = -9.8
rho = 1.225
C_d = 0.47
Area = 0.00317
mass = 0.057

# Simulate positions using drag or NO drag
def simulate(use_drag):
    t = 0
    x_pos =[]
    y_pos = []
    ball_y = 0
    ball_x = 0

    x_pos.append(0)
    y_pos.append(0)

    v_x = v0 * m.cos(theta)
    v_y = v0 * m.sin(theta)

    # NO DRAG
    if use_drag == False:
        # x and y position
        while ball_y >= 0:
            ball_x += v_x*dt

            v_y += g*dt
            ball_y += v_y*dt

            t += dt

            x_pos.append(ball_x)
            y_pos.append(ball_y)
    # DRAG
    else:
        # x and y position
        while ball_y >= 0:
            v = m.sqrt(v_y**2 + v_x**2)

            # x and y acceleration
            ax = -1 * (((1/2) * rho * C_d * Area * (v*v_x))/mass) 
            ay = -1 * (((1/2) * rho * C_d * Area * (v*v_y))/mass) + g

            # x velocity and position
            v_x += ax*dt
            ball_x += v_x*dt    

            # y velocity, position
            v_y += ay*dt
            ball_y += v_y*dt
            
            t += dt

            y_pos.append(ball_y)
            x_pos.append(ball_x)

    return x_pos, y_pos

x, y = simulate(True)
x_nd, y_nd = simulate(False)

x.pop()
y.pop()

x_nd.pop()
y_nd.pop()

# Plot figure

plt.plot(x, y, label = "with drag", color = "blue",)
plt.plot(x_nd, y_nd, label = "without drag", color = "red",)
plt.xlabel("Distance (m)")
plt.ylabel("Height (m)")
plt.title("2D ball drop with and without drag")

plt.legend()
plt.savefig("plots/2d_ball_drop")