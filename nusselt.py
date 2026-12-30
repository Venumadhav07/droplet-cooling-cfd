import sys
case = sys.argv[1]
import numpy as np
import matplotlib.pyplot as plt
plt.style.use("report.mplstyle")

t, G = np.loadtxt(f"{case}/postProcessing/wallGradT/0/surfaceFieldValue.dat", unpack=True)

D  = 0.002          # m
dT = 333.15-293.15          # K
Nu = G*D/dT          # your formula with G, D and dT

late = t > 0.5    # only after the start-up, as with Cd
Nu_mean = np.mean(Nu[late])     # mean of Nu, only where late is True
Nu_CB = 37.4        # Churchill-Bernstein
print("Mean Nu =", Nu_mean)
print("Difference to C-B in % =", (Nu_mean-Nu_CB)/Nu_CB *100 )

plt.plot(t, Nu, color="black", label=f"Simulation {case}")
plt.axhline(Nu_CB, ls="--", color="tab:red", label="Churchill-Bernstein, about 37.4")
plt.xlabel("Time (s)")
plt.ylabel("Nusselt number Nu (-)")
plt.ylim(0, 80)
plt.legend()
plt.tight_layout()
plt.savefig(f"03_Result/Plots/Nu_{case}.png", dpi=300)