import math as m

g = -9.8
rho = 1.225

# Simulate positions using drag or NO drag
def simulate(use_drag, d, v, beta, dt):
    theta = m.radians(d)
    t = 0
    x_pos =[]
    y_pos = []
    ball_y = 0
    ball_x = 0

    x_pos.append(0)
    y_pos.append(0)

    v_x = v * m.cos(theta)
    v_y = v * m.sin(theta)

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
            ax = -1 * (((1/2) * rho * (v*v_x))/beta) 
            ay = -1 * (((1/2) * rho * (v*v_y))/beta) + g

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

def simulate_thrust(use_drag, burn_time, d, v, beta, dt, mass, T):

    theta = m.radians(d)
    t = 0
    x_pos =[]
    y_pos = []
    ball_y = 0
    ball_x = 0

    x_pos.append(0)
    y_pos.append(0)

    v_x = v * m.cos(theta)
    v_y = v * m.sin(theta)
    v = m.sqrt(v_y**2 + v_x**2)
    
    drag_x = (rho*v*v_x)/2*beta
    drag_y = (rho*v*v_y)/2*beta

    # NO DRAG
    if use_drag == False:
        while ball_y >= 0:
            if t < burn_time:
                ax = (T*m.cos(theta)/(mass) - drag_x)
                ay = (T*m.sin(theta)/(mass) - drag_y + g)
            else:
                ax = -drag_x
                ay = -drag_y + g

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