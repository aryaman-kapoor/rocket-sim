import math as m
import matplotlib 
matplotlib.use("Agg")
import matplotlib.pyplot as plt


ball_y = 200
ball_velocity = 0
g = -9.8
t = 0
dt = 0.1
h = []
t_arr = []
ball_v_arr = []

# DRAG - 1/2 * rho(Air Density) * v^2 * C_d * Area
rho = 1.225
C_d = 0.47
Area = 0.00317

mass = 0.057

while ball_y > 0:
    t += dt
    a = (((1/2) * rho * C_d * Area * (ball_velocity**2))/mass) + g
    ball_velocity += a*dt
    ball_y += ball_velocity*dt

    h.append(ball_y)
    t_arr.append(t)
    ball_v_arr.append(ball_velocity)

# print(t_arr)
# print(h)
# print(m.sqrt(2*200/-g))

plt.plot(t_arr, h, label="Distance", color="blue")
plt.plot(t_arr, ball_v_arr, label="velocity", color="red")
plt.xlabel("Time")
plt.ylabel("Height/Velocity")
plt.title("Ball drop - drag")
plt.legend()
plt.savefig("drop_drag.png")

print(ball_v_arr[-1])