import matplotlib.pyplot as plt
plt.style.use("report.mplstyle")
import sys
import numpy as np
case = sys.argv[1]

# steel cylinder
D   = 0.002               # m

lam = 0.6                                        # W/(m K), thermal conductivity of water
Nu  = float(np.loadtxt(f"{case}/Nu_mean.txt"))   # saved by nusseltUpdated.py
h   = Nu*lam/D                                   # W/(m2 K)
print(f"Nu = {Nu:.2f}, h = {h:.0f} W/(m2 K)")

rho = 7850                # kg/m3
cp  = 470                 # J/(kg K)
tau = rho*cp*(D/4)/h      # s, stored heat / heat taken away

T_water = 20              # °C
T       = 60              # °C, start
T_limit = 25              # °C, "cold"
t, dt   = 0, 0.001        # s

times, temps = [t], [T]
while T > T_limit:
    diff = T-T_water      # how much hotter than the water.
    T = T - diff/tau*dt   # big difference -> big step down
    t = t + dt
    times.append(t)
    temps.append(T)

print(f"tau = {tau:.4f} s, cooling time = {t:.3f} s")

plt.plot(times, temps, color="black", label="Steel cylinder, D = 2 mm")
plt.axhline(T_limit, ls="--", color="tab:red", label="Limit 25 °C")
plt.xlabel("Time (s)")        
plt.ylabel("Temperature (°C)")
plt.legend()
plt.tight_layout()
plt.savefig(f"03_Result/Plots/cooling_time_{case}.png", dpi=300)