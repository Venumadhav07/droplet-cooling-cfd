import matplotlib.pyplot as plt
plt.style.use("report.mplstyle")

cells = [9356, 20800, 46800]      # coarse, medium, fine
St    = [0.227, 0.231, 0.233]
Cd    = [1.446, 1.441, 1.442]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

# left: Strouhal number
ax1.plot(cells, St, "o-", color="black", label="2D k-omega SST")
ax1.axhline(0.21, ls="--", color="tab:red", label="Experiment, about 0.21")
ax1.set_ylim(0.20, 0.24)
ax1.set_xlabel("Number of cells")
ax1.set_ylabel("Strouhal number St")
ax1.legend()

# right: drag coefficient 
ax2.plot(cells, Cd, "o-", color="black", label="2D k-omega SST")
ax2.text(0.5, 0.05, "Experiment: about 1.0 (below the axis)",
         transform=ax2.transAxes, ha="center", color="tab:red")
ax2.set_ylim(1.40, 1.48)
ax2.set_xlabel("Number of cells")
ax2.set_ylabel("Drag coefficient Cd")
ax2.legend()

fig.suptitle("Mesh study, Re = 1000")
fig.tight_layout()
fig.savefig("03_Result/Plots/mesh_study.png", dpi=300)
