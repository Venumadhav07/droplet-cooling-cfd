import sys
case = sys.argv[1]
U= float(sys.argv[2])       # flow speed in m/s
import numpy as np
import matplotlib.pyplot as plt
from correlations import churchill_bernstein
plt.style.use("report.mplstyle")

t, G = np.loadtxt(f"{case}/postProcessing/wallGradT/0/surfaceFieldValue.dat", unpack=True)

D  = 0.002          # m
dT = 333.15-293.15          # K
Nu = G*D/dT          # your formula with G, D and dT
nu = 1e-6
Re    = U*D /nu 
late = t > 0.25/U    # only after the start-up, as with Cd
Nu_mean = np.mean(Nu[late])     # mean of Nu, only where late is True
Nu_CB = churchill_bernstein(Re, 7)         # Churchill-Bernstein
print("Nu_CB=", Nu_CB)
print("Re =", Re)
print("Mean Nu =", Nu_mean)
print("Difference to C-B in % =", (Nu_mean-Nu_CB)/Nu_CB *100 )

label=f"Churchill-Bernstein, {Nu_CB:.1f}"
plt.plot(t, Nu, color="black", label=f"Simulation {case}")
plt.axhline(Nu_CB, ls="--", color="tab:red", label=f"Churchill-Bernstein, {Nu_CB:.1f}")
plt.xlabel("Time (s)")
plt.ylabel("Nusselt number Nu (-)")
plt.ylim(0, 80)
plt.legend()
plt.tight_layout()
plt.savefig(f"03_Result/Plots/Nu_{case}.png", dpi=300)