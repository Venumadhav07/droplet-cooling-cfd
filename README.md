# droplet-cooling-cfd
CFD simulation to understand the flow properties around the metal droplets during the Underwater welding

**Aim**: Cooling of hot welding droplet in water, which is modeled as a 2D cylinder in crossflow, OpenFOAM, Nusselt number
**Scope**: single-phase, no boiling, Ts=40/60/80 degree C, D= 1-3 mm , V= 0.1 - 1 m/s
**Parameter**:

## Reynolds Number (Re)

Formula: Re = (V × D) / ν

Assumption: ν = 1 × 10⁻⁶ m²/s

**|D(mm)|V(m/s)|  Re   |**
| 1   | 0.5  | 500   |
| 2   | 0.5  | 1000  |
| 3   | 0.5  | 1500  |
| 1   | 1    | 1000  |
| 2   | 1    | 2000  |
| 3   | 1    | 3000  |
| 1   | 2    | 2000  |
| 2   | 2    | 4000  |
| 3   | 2    | 6000  |
| 1   | 4    | 4000  |
| 2   | 4    | 8000  |
| 3   | 4    | 12000 |

## Prandtl Number (Pr)

Formula: Pr = (μ × Cp) / k

| Water Temperature (°C) | Pr |
|---:|---:|
| 20 | 7.01 |
| 40 | 4.33 |
| 55 | 3.25 |
