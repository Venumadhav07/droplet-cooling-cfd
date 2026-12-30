import sys
case= sys.argv[1]
U= float(sys.argv[2])                 # flow speed in m/s


import glob
import numpy as np
import matplotlib
matplotlib.use("Agg")                 # save to file, no window needed
import matplotlib.pyplot as plt

plt.style.use("report.mplstyle")   # same look for every plot

D= 0.002               # m, m/s
if len(sys.argv) > 3:
    tStart = float(sys.argv[3])
else:
    tStart = 0.25/U                         # s, measure only after this time (0.25/U)       distance of water travelled(consider 0.25 m)/ time taken(tStart)= Flow velocity(m/s)   note:Domain diatance= 0.06 m 

# read all parts of the run (0, 0.4, ...) and join them
files = sorted(glob.glob(f"{case}/postProcessing/forceCoeffs1/*/coefficient.dat"),
               key=lambda p: float(p.split("/")[-2]))
data = np.vstack([np.loadtxt(p) for p in files])
t, Cd, Cl = data[:, 0], data[:, 1], data[:, 4]

m = t > tStart
tm = t[m]
c = Cl[m] - Cl[m].mean()
up = tm[1:][(c[:-1] < 0) & (c[1:] >= 0)]   # times when Cl crosses zero upwards

swings = len(up) - 1
duration = up[-1] - up[0]
f  = swings / duration
St = (f*D)/U
meanCd = np.trapz(Cd[m], tm) / (tm[-1] - tm[0])
print(f"swings = {swings}, f = {f:.1f} Hz, St = {St:.3f}, mean Cd = {meanCd:.3f}")

fig, ax = plt.subplots()
ax.axvspan(tStart, t[-1], color="0.92", label="Averaging window")
ax.plot(t, Cd, color="#D55E00", label="Drag coefficient $C_d$")
ax.plot(t, Cl, color="#0072B2", label="Lift coefficient $C_l$")
ax.set_xlabel("Time $t$ [s]")
ax.set_ylabel("Force coefficient [-]")
ax.set_xlim(0, t[-1])
ax.set_ylim(-2, 2.5)
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=3)
fig.savefig(f"03_Result/Plots/Cl_Cd_{case}.png")
