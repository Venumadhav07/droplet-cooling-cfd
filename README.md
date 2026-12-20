# droplet-cooling-cfd
CFD simulation to understand the flow properties around the metal droplets during the Underwater welding

**Aim**: Cooling of hot welding droplet in water, which is modeled as a 2D cylinder in crossflow, OpenFOAM, Nusselt number 

**Scope**: single-phase, no boiling, Ts=40/60/80 degree C, D= 1-3 mm , V= 0.1 - 1 m/s

**Parameter**: 

## Reynolds Number (Re)

Formula: Re = (V × D) / ν

Assumption: ν = 1 × 10⁻⁶ m²/s

| Droplet Diameter (mm) | Velocity (m/s) | Reynolds Number (Re) |
|---:|---:|---:|
| 1 | 0.1 | 100 |
| 2 | 0.1 | 200 |
| 3 | 0.1 | 300 |
| 1 | 0.25 | 250 |
| 2 | 0.25 | 500 |
| 3 | 0.25 | 750 |
| 1 | 0.5 | 500 |
| 2 | 0.5 | 1,000 |
| 3 | 0.5 | 1,500 |
| 1 | 1.0 | 1,000 |
| 2 | 1.0 | 2,000 |
| 3 | 1.0 | 3,000 |

## Prandtl Number (Pr)

Formula: Pr = (μ × Cp) / k

| Water Temperature (°C) | Pr |
|---:|---:|
| 20 | 7.01 |
| 40 | 4.33 |
| 55 | 3.25 |
