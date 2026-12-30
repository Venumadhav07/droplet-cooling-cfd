import sys
import glob
case = sys.argv[1]
U= float(sys.argv[2])       # flow speed in m/s
import numpy as np
import matplotlib.pyplot as plt
from correlations import churchill_bernstein
plt.style.use("report.mplstyle")

# read all parts of the run (0, 4, ...) and join them
files = sorted(glob.glob(f"{case}/postProcessing/wallGradT/*/surfaceFieldValue.dat"),
               key=lambda p: float(p.split("/")[-2]))
data = np.vstack([np.loadtxt(p) for p in files])
t, G = data[:, 0], data[:, 1]

D  = 0.002          # m
dT = 333.15-293.15          # K
Nu = G*D/dT          # your formula with G, D and dT
nu = 1e-6
Re    = U*D /nu 

if len(sys.argv) > 3:
    tStart = float(sys.argv[3])
else:
    tStart = 0.25/U 

late = t > tStart    # only after the start-up, as with Cd
Nu_mean = np.mean(Nu[late])     # mean of Nu, only where late is True
np.savetxt(f"{case}/Nu_mean.txt", [Nu_mean])   # for cooling_time.py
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