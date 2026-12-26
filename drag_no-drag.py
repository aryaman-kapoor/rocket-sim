import math as m
import matplotlib 
matplotlib.use("Agg")
import matplotlib.pyplot as plt


#BALL DROP NO-DRAG
def no_drag():
    ball_y = 200
    ball_velocity = 0
    g = -9.8
    t = 0
    dt = 0.1
    h_nd = []
    t_arr_nd = []
    ball_v_arr_nd = []

    while ball_y > 0:
        t += dt
        ball_velocity += g*dt
        ball_y += ball_velocity*dt

        h_nd.append(ball_y)
        t_arr_nd.append(t)
        ball_v_arr_nd.append(ball_velocity)

    return t_arr_nd, ball_v_arr_nd, h_nd

#BALL DROP DRAG
def drag():
    ball_y = 200
    ball_velocity = 0
    g = -9.8
    t = 0
    dt = 0.1
    h = []
    t_arr = []
    ball_v_arr = []

    # DRAG: 1/2 * rho(Air Density) * v^2 * C_d * Area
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

    return t_arr, ball_v_arr, h

t, v, h = drag()
t_nd, v_nd, h_nd = no_drag()

#PLOTTING
fig, ax1 = plt.subplots(figsize = (10,7))

color1 = "tab:red"
ax1.set_xlabel("Time (s)")
ax1.set_ylabel("Height (m)", color=color1)


# GRAPH 1: Height vs Time with drag
line1 = ax1.plot(t, h, color=color1, label='Height - drag (m)')

ax1.tick_params(axis='y', labelcolor=color1)
ax2 = ax1.twinx()

# GRAPH 2: Velocity vs Time with Drag
color2 = "tab:blue"
ax2.set_ylabel('Velocity (m/s)', color=color2)
line2 = ax2.plot(t, v, color=color2, label='Velocity - drag (m/s)')
ax2.tick_params(axis='y', labelcolor=color2)

# GRAPH 3: Height vs Time with NO drag
line3 = ax1.plot(t_nd, h_nd, color=color1, linestyle="--", label = "Height - no drag (m)")

# GRAPH 4: Velocity vs Time with NO drag
line4 = ax2.plot(t_nd, v_nd, color=color2, linestyle="--", label="Velocity - no drag (m/s)")

#Save plots
lines = line1 + line2 + line3 + line4
labels = [l.get_label() for l in lines]
ax1.legend(lines, labels, loc='best')
plt.title("Ball drop - drag and no drag")

plt.savefig("plots/drop_drag_and_no-drag.png")