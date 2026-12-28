# correlations.py - Nu for a cylinder in crossflow (Hilpert, Zukauskas, Churchill-Bernstein)
import numpy as np

# Water properties: T [C], kinematic viscosity nu [m2/s], Pr
T_tab  = np.array([20, 30, 40, 50, 60, 70, 80])
nu_tab = np.array([1.004, 0.801, 0.658, 0.553, 0.474, 0.413, 0.365]) * 1e-6
Pr_tab = np.array([7.0, 5.4, 4.3, 3.6, 3.0, 2.6, 2.2])

def props(T):
    """Interpolate nu and Pr at temperature T."""
    return np.interp(T, T_tab, nu_tab), np.interp(T, T_tab, Pr_tab)

def hilpert(Re, Pr):
    for lo, hi, C, m in [(0.4, 4, 0.989, 0.330), (4, 40, 0.911, 0.385),
                         (40, 4000, 0.683, 0.466), (4000, 40000, 0.193, 0.618)]:
        if lo <= Re < hi:
            return C * Re**m * Pr**(1/3)
    return np.nan  # outside the valid range

def zukauskas(Re, Pr, Pr_s):
    for lo, hi, C, m in [(1, 40, 0.75, 0.4), (40, 1000, 0.51, 0.5),
                         (1000, 2e5, 0.26, 0.6)]:
        if lo <= Re < hi:
            n = 0.37 if Pr <= 10 else 0.36
            return C * Re**m * Pr**n * (Pr / Pr_s)**0.25
    return np.nan

def churchill_bernstein(Re, Pr):
    a = 0.62 * Re**0.5 * Pr**(1/3) / (1 + (0.4/Pr)**(2/3))**0.25
    b = (1 + (Re/282000)**(5/8))**(4/5)
    return 0.3 + a * b

    
if __name__ == "__main__":
    T_inf = 20.0
    print(f"{'D[mm]':>5} {'V':>5} {'Ts':>4} {'Re':>7} {'Pr':>5} {'Hilp':>6} {'Zuk':>6} {'C-B':>6}")
    for D_mm in [1, 2, 3]:
        for V in [0.1, 0.25, 0.5, 1.0]:
            for Ts in [40, 60, 80]:
                D = D_mm / 1000
                nu_f, Pr_f = props((Ts + T_inf) / 2)   # film temp: Hilpert, C-B
                nu_i, Pr_i = props(T_inf)              # free stream: Zukauskas
                _, Pr_s   = props(Ts)                  # surface: Zukauskas correction
                Re_f, Re_i = V * D / nu_f, V * D / nu_i
                print(f"{D_mm:>5} {V:>5} {Ts:>4} {Re_f:>7.0f} {Pr_f:>5.2f} "
                    f"{hilpert(Re_f, Pr_f):>6.1f} {zukauskas(Re_i, Pr_i, Pr_s):>6.1f} "
                    f"{churchill_bernstein(Re_f, Pr_f):>6.1f}")