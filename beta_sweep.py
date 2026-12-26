import math as m
import matplotlib 
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar
from sim import simulate

# VARIABLES, AREA(m^2), DRAG COEFF., AND MASS (Kg) OF A TENNIS BALL
C_d = 0.47
Area = 0.001317
mass = 0.057

v0 = 30
degree = 45


dt = 0.0001

betas = [7, 20, 40, 100, 350, 1000, 3500]
best_angle = []
best_distance = []

# Fixed Area, changing mass
def objective_function(angle):
    x, _ = simulate(True, angle, v0, beta, dt)
    return -x[-1]

for beta in betas: 
    result = minimize_scalar(objective_function,
                             bounds=(0,90),
                             method="bounded")
    best_angle.append(result.x)
    best_distance.append(-result.fun)

# PLOT

# BEST ANGLE
plt.figure()
plt.plot(betas, best_angle, marker="o", color="blue")
plt.xlabel("Ballistic Coefficient (kg/m²)")
plt.xscale("log")
plt.ylabel("Angle (degrees)")
plt.title("Angle vs Ballistic coef.")

plt.savefig("plots/angle_vs_beta")


# BEST DISTANCE
plt.figure()
plt.plot(betas, best_distance, marker="o", color="red")
plt.xlabel("Ballistic Coefficient (kg/m²)")
plt.xscale("log")
plt.ylabel("Distance (m)")
plt.title("Distance vs Ballistic coef.")

plt.savefig("plots/distance_vs_beta")