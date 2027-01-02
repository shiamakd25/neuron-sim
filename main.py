from neuron import Neuron
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
import numpy as np

neuron = Neuron(-65.0)

rates = neuron.calculate_rates()

alpha_m, beta_m, alpha_h, beta_h, alpha_n, beta_n = rates

neuron.m = alpha_m / (alpha_m + beta_m)
neuron.h = alpha_h / (alpha_h + beta_h)
neuron.n = alpha_n / (alpha_n + beta_n)

init_conditions = [neuron.voltage, neuron.m, neuron.h, neuron.n]


t_span = (0, 50)

solution = solve_ivp(
    neuron.hodgkin_huxley,
    t_span,
    init_conditions,
    max_step=0.05,
    rtol=1e-7,
    atol=1e-9
)

time = solution.t
neuron.voltage = solution.y[0]
neuron.m = solution.y[1]
neuron.h = solution.y[2]
neuron.n = solution.y[3]


voltage_arr = np.array(neuron.voltage)
time_arr = np.array(time)
derivatives = np.column_stack((np.gradient(voltage_arr, time_arr), time_arr))

times = derivatives[np.where(derivatives[:, 0] > 2)[0]][:, 1]
splits = np.split(times, np.where(np.diff(times) > 0.5)[0] + 1)
ranges = [(group[0], group[-1]) for group in splits if len(group) > 0]

# Membrane Voltage Figure

plt.figure(figsize=(10,5))

plt.plot(time, neuron.voltage)
for range in ranges:
    plt.axvspan(range[0], range[1], color="red", alpha=0.4)

plt.xlabel("Time (ms)")
plt.ylabel("Membrane Voltage (mV)")
plt.title("Neuron Action Potential")

plt.grid()
plt.show()

# Ion Channel Figure

# plt.figure(figsize=(10, 5))
# 
# plt.plot(time, neuron.m, label="Sodium activation (m)")
# plt.plot(time, neuron.h, label="Sodium inactivation (h)")
# plt.plot(time, neuron.n, label="Potassium activation (n)")
# 
# plt.xlabel("Time (ms)")
# plt.ylabel("Gating variable value")
# plt.title("Ion Channel Gating Dynamics")
# 
# plt.legend()
# plt.grid()
# 
# plt.show()