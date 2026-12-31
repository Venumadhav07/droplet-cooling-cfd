## 20 Dec 2026 Kick start
- Worked: OpenFOAM v2406 + pitzDaily, repo + README
- Blocked: gh CLI login in WSL → used website
- Fix next week: token login on 24 Dec

## 23 Dec 2026 - Mesh v1 (O-grid, uniform)
- blockMesh: 12 blocks, 7200 cells, checkMesh: Mesh OK
- Non-orthogonality (max 43.3, limit 70): ...
- Skewness (max 1.18, limit 4): ...
- Aspect ratio (max 3.3, limit 1000): ...
- Weakness: no wall refinement, size jump at the square
- Next: first cell height for y+ = 1

## 24 Dec 2026 - First simpleFoam run (Re = 1000, kOmegaSST, mesh v3)
- Residuals: fell 3-4 orders, stable after ~1100 iterations, levelled off around 1e-5. Cd check pending.
- Pressure: flow stagnates at the front, kinetic energy becomes pressure. Max 0.13 m2/s2, theory 0.5*U^2 = 0.125. (Validated)
- Flow accelerates at the sides, separates, low-pressure wake behind. The pressure difference creates the drag.
- Limitation: zigzags at the wake edge (probably mesh). Steady solver cannot show vortex shedding -> pimpleFoam next.
- Errors fixed: patch type symmetryPlane vs slip; missing "uniform" before value.
- Next: forceCoeffs, Cd compared with literature (~1.0).

## 25 Dec 2026 - Transient run, Re = 1000 (pimpleFoam)
- Setup: backward, maxCo 0.8, 0-0.8 s, averaged from 0.5 s
- Result: f = 53.8 Hz, St = 0.215 (literature 0.21), mean Cd = 1.473
- Higher than steady (0.90): vortex shedding lowers the pressure behind the cylinder
- Higher than experiment (about 1.0): 2D, vortices cannot break up in z, so they stay too strong
- Limits: 2D (Cd too high vs about 1.0), coarse wake mesh
- Next: mesh v4 (arcs, thinner first cell, finer wake), then temperature

## 26 Dec 2026 - Mesh study
- Meshes: coarse 9356, medium (V4) 20800, fine (V5) 46800 cells
- V4: St = 0.231, mean Cd = 1.441. V5: St = 0.233, mean Cd = 1.442
- V4 to V5: St changes by 0.7 %, Cd by 0.1 %
- Decision: continue with V4. The results hardly change, and it saves computing time

## 27 Dec 2026 - Temperature and Nu
- Water at the inlet 20 °C, cylinder surface 60 °C (fixed)
- Nu = 43.98 (V4) and 43.36 (V5), only 1.4 % apart, so V4 is also fine enough for Nu
- Churchill-Bernstein: 37.4, so V4 is 17.7 % and V5 15.9 % higher
- Probable reason: 2D model. Vortices cannot break up in z, stay too strong and bring more cool water to the back, so more heat leaves
- The formula itself is only accurate to about 20 %

## 28 Dec 2026 -  Grund for hohe Nu
"Our Nusselt number is 16 to 18 percent higher than Churchill-Bernstein, which is within the formula's uncertainty of about 20 percent. The rest is probably due to the 2D model: the vortices cannot break up in the z direction, so they stay too strong and bring more cool water to the back of the cylinder.Hence more heat is removed"

## 28-29 Dec 2026 - Cooling time

**Question:** How long does a 2 mm steel cylinder need to cool from 60 °C to 25 °C in water at 20 °C and 0.5 m/s?

**Path:** Nu -> h -> Bi -> tau -> cooling curve(works with the temperature difference)

- h = Nu * k_water / D = 13,194 W/(m²K)
- Bi = h * Lc / k_metal = 0.147, with Lc = D/4
  Bi tells us if the temperature inside the metal is almost the same everywhere or not.
- tau = rho * V * cp / (h * As) = 0.14 s (heat stored / heat taken away)
- T(t) = 20 + 40 * exp(-t / 0.14)

**Result:** 60 °C to 25 °C in 0.29 s. After 0.1 s, about 51 % of the heat is removed.

**Limits:**
- Bi is slightly above the 0.1 rule of thumb, so 0.29 s is a first estimate, probably a few percent too short.
- An exact result needs transient conduction inside the metal.
- h is assumed constant while the metal cools.
- Faster water gives a bigger Bi, so this method gets less accurate at higher speed.

**Prediction for 1 m/s:** about 0.20 s, because h grows only with about Re^0.5, so the time is not halved.
Result at 1 m/s: Nu 67.7, h 20,304, tau 0.091 s, cooling time 0.19 s, Bi 0.23.
Limits: Nu is 26.8 % above Churchill-Bernstein, y+ still to be checked.


## 29 Dec 2026 - 1 m/s, 0.5 m/s and mesh check

| Speed | Re | Mesh | Nu | vs C-B | Bi | 60 to 25 °C |
|---|---|---|---|---|---|---|
| 0.5 m/s | 1000 | V4 | 43.98 | +17.6 % | 0.147 | 0.29 s |
| 1.0 m/s | 2000 | V5 | 65.11 | +22.0 % | 0.22 | 0.20 s |

The hot cylinder needs 0.29 s to cool from 60 °C to 25 °C at 0.5 m/s. At double the speed it needs 0.20 s, so the time is not halved.

| Speed | y+ max V4 | y+ max V5 | Nu V4 | Nu V5 | Difference |
|---|---|---|---|---|---|
| 0.5 m/s | 1.26 | 0.84 | 43.98 | 43.36 | 1.4 % |
| 1.0 m/s | 2.18 | 1.39 | 67.69 | 65.11 | 4.0 % |

When the velocity increases, the thermal layer becomes thinner, so we need a finer first cell. At 1 m/s we use V5, because V4 overpredicts Nu by 4 %.

## 29 Dec 2026 - 0.25 m/s

| Speed | Re | Mesh | y+ max | Nu | vs C-B | Bi | 60 to 25 °C |
|---|---|---|---|---|---|---|---|
| 0.25 m/s | 500 | V4 | 0.73 | 29.31 | +11.4 % | 0.098 | 0.44 s |

**Why V4 is enough:** At a lower speed 0.25 m/s the thermal layer is thicker, so the V4 mesh can resolve it (y+ max 0.73). At 0.5 m/s, V4 and V5 differed by only 1.4 %. Nu is 11.4 % above Churchill-Bernstein, which is within its uncertainty of about 20 %.

**Why half the speed does not double the time:** When the speed doubles, the heat transfer coefficient h increases by only about 50 %, not 100 %. The cooling time depends on 1/h, so at half the speed it is about 1.5 times longer, not 2 times.


## All simulations at a glance

Cylinder D = 2 mm, 2D, k-omega SST, water 20 °C, surface 60 °C, turbulence intensity 1 %

| Date | Case | U [m/s] | Re | Mesh | k | omega | y+ max | Cd | f [Hz] | St | Nu | vs C-B | h [W/(m²K)] | Bi | 60 to 25 °C |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 24 Dec | 02_Working (steady) | 0.5 | 1000 | v3 | 3.75e-5 | 37.5 | 3.01 | 0.900 | - | - | - | - | - | - | - |
| 25 Dec | transientSimulation | 0.5 | 1000 | v3 | 3.75e-5 | 37.5 | - | 1.473 | 53.8 | 0.215 | - | - | - | - | - |
| 26 Dec | transientSimulationCoarse | 0.5 | 1000 | coarse | 3.75e-5 | 37.5 | - | 1.446 | 56.8 | 0.227 | - | - | - | - | - |
| 26 Dec | transientSimulationV4 | 0.5 | 1000 | V4 | 3.75e-5 | 37.5 | 1.26 | 1.441 | 57.8 | 0.231 | - | - | - | - | - |
| 26 Dec | transientSimulationV5 | 0.5 | 1000 | V5 | 3.75e-5 | 37.5 | 0.84 | 1.442 | 58.2 | 0.233 | - | - | - | - | - |
| 27 Dec | **transientSimulationV4_T** | 0.5 | 1000 | V4 | 3.75e-5 | 37.5 | 1.26 | 1.441 | 57.8 | 0.231 | 43.98 | +17.7 % | 13,194 | 0.147 | **0.29 s** |
| 27 Dec | transientSimulationV5_T | 0.5 | 1000 | V5 | 3.75e-5 | 37.5 | 0.84 | 1.442 | 58.2 | 0.233 | 43.36 | +15.9 % | 13,008 | 0.145 | 0.29 s |
| 29 Dec | transientSimulationV4_T_U1 | 1.0 | 2000 | V4 | 1.5e-4 | 150 | 2.18 | 1.522 | 119.3 | 0.239 | 67.69 | +26.8 % | 20,304 | 0.23 | 0.19 s |
| 29 Dec | **transientSimulationV5_T_U1** | 1.0 | 2000 | V5 | 1.5e-4 | 150 | 1.39 | 1.518 | 120.2 | 0.240 | 65.11 | +22.0 % | 19,533 | 0.22 | **0.20 s** |
| 29 Dec | **transientSimulationV4_T_U025** | 0.25 | 500 | V4 | 9.375e-6 | 9.375 | 0.73 | 1.403 | 27.9 | 0.223 | 29.31 | +11.4 % | 8,790 | 0.098 | **0.44 s** |
| 30 Dec | **transientSimulationV4_T_U01** | 0.1 | 200 | V4 | 1.5e-6 | 1.5 | - | 1.375 | 9.9 | 0.198 | 17.63 | +5.9 % | 5,288 | 0.059 | **0.73 s** |

**Bold** = final value for this speed. "-" = not calculated or not checked. C-B = Churchill-Bernstein.
Cells: v3 = 7,200, coarse = 9,356, V4 = 20,800, V5 = 46,800.
V5 was not run at 0.25 m/s.

## 30 Dec 2026 - 0.1 m/s

| Speed | Re | Mesh | Nu | vs C-B | Bi | 60 to 25 °C |
|---|---|---|---|---|---|---|
| 0.1 m/s | 200 | V4 | 17.63 | +5.9 % | 0.059 | 0.73 s |

**Why we average from 3.3 s:** Between 2.5 s and 3.3 s the vortices are still growing. The amplitude of Cl becomes constant only from about 3.3 s. So the run was extended from 4 s to 6 s. The mean Cd changed from 1.363 to 1.375, St stayed at 0.198.

**Prediction and result:** I predicted 0.6 s, the result is 0.73 s. The direction was right, but I underestimated how much h drops: 1.66 times when the speed drops 2.5 times.

**Why the gap to Churchill-Bernstein gets smaller at low Re:** The gap is 5.9 / 11.4 / 17.7 / 22.0 % at Re 200 / 500 / 1000 / 2000. Probably this is because the real flow at Re 200 is almost two-dimensional. At higher Re, real vortices break up into 3D and get weaker. The 2D model cannot show this, so its vortices are too strong and Nu is too high.

# 31 Dec 2026 (Nu over Re) 

It is the relationship between Nusselt number and Reynolds number. As the Re increases the Nu increases. We have compared the simulation with respect to Churchill-Bernstein correlation. My simulation is 6 to 22 % above the Churchill-Bernstein correlation and the likely reason is that we have used the 2D model where the strong vortices will carry away too much heat. Hence the Nu will be high. 

Reason  : 2D → strong vortices → too much heat → Nu too high. 

Accuracy: textbooks give about ±20 % for the CB correlation. Re 200, 500 and 1000 are within this range, Re 2000 is slightly outside (+22 %).

Limit: the 2D explanation is likely, but not proven. There is no 3D run, and CB may be a lower bound (check the paper, p. 304).

Plot: 03_Result/Plots/Nu_Re_Relation.png

Sources:
- Churchill, S. W., Bernstein, M. (1977), Journal of Heat Transfer 99(2), 300-306, DOI: 10.1115/1.3450685
- Incropera et al., Fundamentals of Heat and Mass Transfer, 7th ed., Sec. 7.4 (page to be checked)
