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
- Churchill-Bernstein: 37.4, so V4 is 17.6 % and V5 15.9 % higher
- Probable reason: 2D model. Vortices cannot break up in z, stay too strong and bring more cool water to the back, so more heat leaves
- The formula itself is only accurate to about 20 %