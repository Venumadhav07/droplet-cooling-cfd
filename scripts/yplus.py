import math

V  = 0.5       # m/s
D  = 0.002     # m
nu = 1e-6      # m2/s
cell = 0.15e-3 # m, current first cell thickness

Re    = V*D / nu    # V, D, nu
Cf    = 0.058 * Re**-0.2   # 0.058 * Re^(-0.2)   (power in Python is **)  // Friction coefficient (Guessed value)
u_tau = V * math.sqrt(Cf/2)    # math.sqrt(...) // Friction Velocity
y     = nu / u_tau   # distance where y+ = 1 

yplus_now = (cell / 2) * u_tau / nu   # OpenFOAM uses the cell centre

print(f"Re = {Re:.0f}, Cf = {Cf:.4f}, u_tau = {u_tau:.4f} m/s")
print(f"y for y+ = 1: {y*1000:.4f} mm")
print(f"y+ with current mesh: {yplus_now:.2f}")