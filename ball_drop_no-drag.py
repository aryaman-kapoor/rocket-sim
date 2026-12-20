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

while ball_y > 0:
    t += dt
    ball_velocity += g*dt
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
plt.title("Ball drop - No drag")
plt.legend()
plt.savefig("drop_no-drag.png")