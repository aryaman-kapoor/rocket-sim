import math as m
import matplotlib 
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar
from sim import simulate


# VARIABLES, AREA, DRAG COEFF., AND MASS OF A TENNIS BALL
C_d = 0.47
v0 = 30
degree = 45
Area = 0.00317
mass = 0.057
beta = mass / (C_d * Area)

dt = 0.0001


def calc_angle(drag):
    j = 0
    is_first = True
    distance = []
    angle = []
    for i in range(5, 86):
        x, _ = simulate(drag, i, v0, beta, dt)
        distance.append(x[-1])
        angle.append(i)

        if distance[j] > distance[j-1] and not is_first:
            max = i
            best_d = distance[j]
        else:
            is_first = False
        j += 1

    return distance, angle, max, best_d

# SAME AS ABOVE, USING "scipy"
def objective_function(angle):
    x, _ = simulate(False, angle, v0, beta, dt)
    return -x[-1]

result = minimize_scalar(objective_function,
                          bounds=(0, 90),
                          method='bounded',)
# print(f"{result.x}, {-result.fun}")

masses = [0.01, 0.057, 0.5, 5, 50]

# MASS SWEEP

best_angle = []
best_distance = []

def objective_mass_sweep(angle, mass):
    beta = mass/(C_d * Area)
    x, _ = simulate(True, angle, v0, beta, dt)
    return -x[-1]


for mass in masses:
    result = minimize_scalar(objective_mass_sweep,
                             args=(mass,),
                             bounds=(0, 90),
                             method='bounded',)
    best_angle.append(result.x)
    best_distance.append(-result.fun)

# print(best_angle)
# print(best_distance)

# AREA SWEEP


# PLOT FIGURES

# Mass Sweep - Angle vs mass
plt.figure()

plt.plot(masses, best_angle, marker = "o", color="red")
plt.xlabel("Masses (Kg)")
plt.xscale("log")
plt.ylabel("Angle (degrees)")
plt.title("Best launch angle at different masses")

plt.savefig("plots/Mass vs Angle")

# Mass Sweep - Distance vs mass
plt.figure()

plt.plot(masses, best_distance, marker = "o", color = "purple")
plt.xlabel("Masses (Kg)")
plt.xscale("log")
plt.ylabel("Distance (m)")
plt.title("Best distance at different masses")

plt.savefig("plots/distance vs mass")

# Height VS Distance    
x, y = simulate(True, degree, v0, beta, dt)
x_nd, y_nd = simulate(False, degree, v0, beta, dt)

x.pop()
y.pop()
x_nd.pop()
y_nd.pop()

plt.figure(figsize=(10,7))

plt.plot(x, y, label = "with drag", color = "blue",)
plt.plot(x_nd, y_nd, label = "without drag", color = "red",)
plt.xlabel("Distance (m)")
plt.ylabel("Height (m)")
plt.title("2D ball drop - with/without drag")

plt.legend()
plt.savefig("plots/2D_ball_drop")


# Distance VS Angle
plt.figure(figsize=(10,7))

d, angle, max_angle_d, max_distance_d = calc_angle(True)
d_nd, angle_nd, max_angle_nd, max_distance_nd = calc_angle(False)


plt.plot(angle, d, label = "with drag", color="green")
plt.plot(angle, d_nd, label = "no drag", color="blue")
plt.xlabel("Angle (degrees)")
plt.ylabel("Distance (m)")
plt.title("2D ball drop - Distance vs Angle")

# WITH DRAG
plt.annotate(
    f"Peak: ({max_angle_d}, {max_distance_d:.1f})",
    xy = (max_angle_d, max_distance_d),
    xytext = (max_angle_d+3, max_distance_d+3),
    color = "blue",
    arrowprops=dict(arrowstyle='->', color='blue')
)

# NO DRAG
plt.annotate(
    f"Peak: ({max_angle_nd}, {max_distance_nd:.1f})",
    xy = (max_angle_nd, max_distance_nd),
    xytext = (max_angle_nd-4, max_distance_nd-7),
    color = "blue",
    arrowprops=dict(arrowstyle='->', color='blue')
)

plt.legend()
plt.savefig("plots/2D-distance_vs_angle")