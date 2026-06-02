import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from scipy.integrate import solve_ivp

# Constants
g = 9.81  # acceleration due to gravity (m/s^2)
m1 = 1.0  # mass of first pendulum (kg)
m2 = 1.0  # mass of second pendulum (kg)
L1 = 1.0  # length of first pendulum (m)
L2 = 1.0  # length of second pendulum (m)

def derivatives(t, state):
    """
    Compute derivatives for double pendulum.
    state = [theta1, theta2, omega1, omega2]
    """
    theta1, theta2, omega1, omega2 = state
    
    # Precompute common terms
    c = np.cos(theta1 - theta2)
    s = np.sin(theta1 - theta2)
    
    # Equations of motion (from Lagrangian mechanics)
    denom = 2 * m1 + m2 - m2 * np.cos(2 * (theta1 - theta2))
    
    alpha1 = (-g * (2 * m1 + m2) * np.sin(theta1) - m2 * g * np.sin(theta1 - 2 * theta2) -
              2 * s * m2 * (omega2**2 * L2 + omega1**2 * L1 * c)) / (L1 * denom)
    
    alpha2 = (2 * s * (omega1**2 * L1 * (m1 + m2) + g * (m1 + m2) * np.cos(theta1) +
                      omega2**2 * L2 * m2 * c)) / (L2 * denom)
    
    return [omega1, omega2, alpha1, alpha2]

def simulate_double_pendulum(theta1_0, theta2_0, omega1_0=0, omega2_0=0, 
                            t_span=(0, 20), t_eval=None):
    """
    Simulate double pendulum dynamics.
    
    Parameters:
    theta1_0, theta2_0: initial angles (radians)
    omega1_0, omega2_0: initial angular velocities (rad/s)
    t_span: tuple (t_start, t_end)
    t_eval: array of time points to evaluate
    
    Returns:
    solution object with t, y (states)
    """
    if t_eval is None:
        t_eval = np.linspace(t_span[0], t_span[1], 1000)
    
    initial_state = [theta1_0, theta2_0, omega1_0, omega2_0]
    solution = solve_ivp(derivatives, t_span, initial_state, t_eval=t_eval,
                        method='RK45', rtol=1e-8, atol=1e-8)
    return solution

def get_pendulum_positions(theta1, theta2):
    """
    Convert angles to Cartesian coordinates of pendulum bobs.
    """
    x1 = L1 * np.sin(theta1)
    y1 = -L1 * np.cos(theta1)
    x2 = x1 + L2 * np.sin(theta2)
    y2 = y1 - L2 * np.cos(theta2)
    return x1, y1, x2, y2

def animate_double_pendulum(theta1_hist, theta2_hist, interval=20, save=False, filename='double_pendulum.gif'):
    """
    Create animation of double pendulum motion.
    """
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_xlim(-L1 - L2 - 0.5, L1 + L2 + 0.5)
    ax.set_ylim(-L1 - L2 - 0.5, L1 + L2 + 0.5)
    ax.set_aspect('equal')
    ax.grid(True)
    ax.set_title('Double Pendulum Simulation')
    
    line1, = ax.plot([], [], 'o-', lw=2, markersize=8, color='blue')
    line2, = ax.plot([], [], 'o-', lw=2, markersize=8, color='red')
    trace, = ax.plot([], [], '--', lw=0.5, alpha=0.5, color='gray')
    
    # Store trace points
    trace_x = []
    trace_y = []
    
    def init():
        line1.set_data([], [])
        line2.set_data([], [])
        trace.set_data([], [])
        return line1, line2, trace
    
    def animate(i):
        theta1 = theta1_hist[i]
        theta2 = theta2_hist[i]
        x1, y1, x2, y2 = get_pendulum_positions(theta1, theta2)
        
        line1.set_data([0, x1], [0, y1])
        line2.set_data([x1, x2], [y1, y2])
        
        trace_x.append(x2)
        trace_y.append(y2)
        if len(trace_x) > 200:  # Keep last 200 points
            trace_x.pop(0)
            trace_y.pop(0)
        trace.set_data(trace_x, trace_y)
        
        return line1, line2, trace
    
    anim = FuncAnimation(fig, animate, init_func=init, 
                        frames=len(theta1_hist), interval=interval, blit=True)
    
    if save:
        anim.save(filename, writer='pillow', fps=50)
        print(f"Animation saved as {filename}")
    
    plt.show()
    return anim

def plot_energy(t, theta1, theta2, omega1, omega2):
    """
    Plot kinetic, potential, and total energy over time.
    """
    # Calculate energies
    KE1 = 0.5 * m1 * (L1 * omega1)**2
    KE2 = 0.5 * m2 * ((L1 * omega1 * np.cos(theta1 - theta2))**2 + 
                      (L1 * omega1 * np.sin(theta1 - theta2) + L2 * omega2)**2)
    KE = KE1 + KE2
    
    PE1 = m1 * g * (-L1 * np.cos(theta1))
    PE2 = m2 * g * (-L1 * np.cos(theta1) - L2 * np.cos(theta2))
    PE = PE1 + PE2
    
    TE = KE + PE
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
    
    ax1.plot(t, KE, label='Kinetic')
    ax1.plot(t, PE, label='Potential')
    ax1.plot(t, TE, label='Total')
    ax1.set_xlabel('Time (s)')
    ax1.set_ylabel('Energy (J)')
    ax1.legend()
    ax1.grid(True)
    ax1.set_title('Energy Components')
    
    ax2.plot(t, TE, label='Total Energy')
    ax2.set_xlabel('Time (s)')
    ax2.set_ylabel('Energy (J)')
    ax2.legend()
    ax2.grid(True)
    ax2.set_title('Total Energy Conservation')
    
    plt.tight_layout()
    plt.show()
    
    print(f"Energy drift: {np.std(TE) / np.mean(TE) * 100:.4f}%")

# Main simulation
if __name__ == "__main__":
    # Initial conditions
    theta1_0 = np.pi / 2  # 90 degrees
    theta2_0 = np.pi / 2  # 90 degrees
    omega1_0 = 0.0
    omega2_0 = 0.0
    
    # Run simulation
    print("Simulating double pendulum...")
    t_span = (0, 20)
    t_eval = np.linspace(t_span[0], t_span[1], 2000)
    sol = simulate_double_pendulum(theta1_0, theta2_0, omega1_0, omega2_0, t_span, t_eval)
    
    theta1_hist = sol.y[0]
    theta2_hist = sol.y[1]
    omega1_hist = sol.y[2]
    omega2_hist = sol.y[3]
    
    # Plot angles vs time
    plt.figure(figsize=(10, 6))
    plt.plot(sol.t, theta1_hist, label='θ₁')
    plt.plot(sol.t, theta2_hist, label='θ₂')
    plt.xlabel('Time (s)')
    plt.ylabel('Angle (rad)')
    plt.legend()
    plt.grid(True)
    plt.title('Pendulum Angles vs Time')
    plt.show()
    
    # Plot energy
    plot_energy(sol.t, theta1_hist, theta2_hist, omega1_hist, omega2_hist)
    
    # Create animation
    animate_double_pendulum(theta1_hist, theta2_hist, interval=10, save=False)