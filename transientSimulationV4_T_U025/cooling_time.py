import matplotlib.pyplot as plt
plt.style.use("report.mplstyle")

# from the simulation
h  = 8790               # W/(m2 K), from Nu = 29.30   Nu=hD/k
# steel cylinder
D   = 0.002               # m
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
plt.savefig("03_Result/Plots/cooling_time_steel_T_U0.25.png", dpi=300)