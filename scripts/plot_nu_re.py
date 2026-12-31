import numpy as np
import matplotlib.pyplot as plt
from correlations import churchill_bernstein
plt.style.use("report.mplstyle")

Re = [200, 500, 1000, 2000]      
Nu    = [17.63, 29.31, 43.98, 65.11]
Re_line = np.linspace(100,2500,200)

Nu_CB = churchill_bernstein(Re_line, 7) 

fig, (ax) = plt.subplots(figsize=(11, 4.5))


ax.plot(Re, Nu, "o", color="black", label="Simulation (2D, k-omega SST)")
ax.plot(Re_line , Nu_CB , "-", color="tab:red", label="Churchill-Bernstein (Pr = 7)")

ax.set_ylim(0, 70)
ax.set_xlabel("Reynolds Number Re (-)")
ax.set_ylabel("Nusselt Number Nu (-)")
ax.legend()

fig.savefig("03_Result/Plots/Nu_Re_Relation.png", dpi=300)