import numpy as np
import matplotlib.pyplot as plt

plt.style.use("report.mplstyle")

# 1. Numbers
T_Water = 20        # °C
T_Start = 60        # °C
tau_fast = 0.0945   # s, 1 m/s
tau_slow = 0.349    # s, 0.1 m/s

# 2. Temperature over time
t = np.linspace(0, 0.8, 200)
Temp_fast = T_Water + (T_Start - T_Water) * np.exp(-t / tau_fast)
Temp_slow = T_Water + (T_Start - T_Water) * np.exp(-t / tau_slow)

# 3. The two curves
plt.plot(t, Temp_fast, color="black", label="1 m/s")
plt.plot(t, Temp_slow, color="red", label="0.1 m/s")

# 4. The 25 °C line and the two answers
plt.axhline(25, linestyle="--", color="gray", label="25 °C")
plt.plot(0.20, 25, "o", color="black")
plt.plot(0.73, 25, "o", color="red")
plt.text(0.21, 26, "0.20 s")
plt.text(0.74, 26, "0.73 s")

# 5. Titles, legend, save
plt.xlabel("Time (s)")
plt.ylabel("Temperature (°C)")
plt.legend(title="Water speed")
plt.savefig("03_Result/Plots/cooling_curves.png", dpi=300, bbox_inches="tight")
plt.show()