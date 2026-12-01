"""Cuentas de docs/03_fisica_material.md (sin dependencias externas).

Reproduce: entalpías de disociación por la ley de Hess, densidad del cristal de la forma IV, tau0 del sólido y del fundido
con su sensibilidad, relojes del material en el pulso, calor efectivo de ablación, número de Damköhler y su umbral de D_v.
Uso: python3 simulaciones/fisica_material.py
"""
import math

# Tabla 2.1 de Wu et al. (2025)
lc = lambda T: (5.023 + 6.11e-2 * T) * 1e-2
rc = lambda T: (2.119 + 7.92e-4 * T - 2.105e-6 * T ** 2) * 1e3
Cc = lambda T: 514.9 + 1.563 * T
la = lambda T: (87.53 - 0.14 * T + 5.82e-5 * T ** 2) * 1e-2
ra = lambda T: (2.07 - 7e-4 * T) * 1e3
Ca = lambda T: 904.2 + 0.653 * T
aa = lambda T: la(T) / (ra(T) * Ca(T))
AP, BP, HM, R = 3.1e19, 41769.0, 5.86e4, 8.314
Hp = lambda T: 1.774e6 - 279.2 * T
k = lambda T: AP * math.exp(-BP / T)


def integral(f, a, b, n=4000):
    h = (b - a) / n
    return sum(f(a + (i + 0.5) * h) for i in range(n)) * h


def seccion(t):
    print(f"\n== {t}")


seccion("1. Ley de Hess (Giannetti, 2005), kJ/mol")
CF3, C2F5, C2F6, F = (-467.4, 8.4), (-892.9, 4.0), (-1344.0, 4.0), (79.38, 0.30)
DCC = 2 * CF3[0] - C2F6[0]
DCF = C2F5[0] + F[0] - C2F6[0]
uCC = math.sqrt(4 * CF3[1] ** 2 + C2F6[1] ** 2)
uCF = math.sqrt(C2F5[1] ** 2 + F[1] ** 2 + C2F6[1] ** 2)
uD = math.sqrt(C2F5[1] ** 2 + F[1] ** 2 + 4 * CF3[1] ** 2)      # el C2F6 se cancela en la diferencia
print(f"D_CC = {DCC:.1f} ± {uCC:.1f}; D_CF = {DCF:.1f} ± {uCF:.1f}; ΔD = {DCF - DCC:.1f} ± {uD:.1f} ({(DCF - DCC) / DCC:.1%})")
print(f"E_a = R B_p = {R * BP / 1e3:.1f}; con B = 40 511 K: {R * 40511 / 1e3:.1f}")
print(f"H_p(298) M = {Hp(298) * 0.1 / 1e3:.1f}; D_CC − H_p M = {DCC - Hp(298) * 0.1 / 1e3:.1f}")

seccion("2. Hélice y densidad del cristal (Clark, 1999)")
s, a0 = 1.300, 5.66
for nom, r in (("II", 2.159), ("IV", 15 / 7)):
    print(f"forma {nom}: P = {r * s:.3f} Å, Θ = {360 / r:.2f}°")
As = math.sqrt(3) / 2 * a0 ** 2
Vs = As * s
rho_c = 50.008e-3 / (6.02214076e23 * Vs * 1e-30)
print(f"A_s = {As:.2f} Å², V_s = {Vs:.2f} Å³, ρ_c(IV) = {rho_c:.0f} kg/m³, déficit frente a 2168.9: {(rho_c - 2168.9) / rho_c:.2%}")
for ram in (1950, 2000, 2050):
    print(f"ρ_am = {ram}: X_c = {rho_c * (2168.9 - ram) / (2168.9 * (rho_c - ram)):.2f} (IV), "
          f"{2344 * (2168.9 - ram) / (2168.9 * (2344 - ram)):.2f} (II)")

seccion("3. Difusividad")
ac = lc(298) / (rc(298) * Cc(298))
print(f"a_c(298) = {ac:.3e}; a_a(600, 1203, 1440) = {aa(600):.3e}, {aa(1203):.3e}, {aa(1440):.3e} m²/s")

seccion("4. τ0 = 3a/C² (Chester, 1963) y relojes")
CL = 1312.0
print(f"τ0 sólido = {3 * ac / CL ** 2:.3e} s; sqrt(a τ0) = {math.sqrt(ac * 3 * ac / CL ** 2) * 1e9:.2f} nm")
print(f"M_f/M_s con 656 m/s = {ra(600) * 656 ** 2 / (2168.9 * CL ** 2):.2f}")
for C in (400, 500, 656, 1000, 1312):
    print(f"C_s,f = {C}: τ0 = {3 * ac / C ** 2:.2e} (a_c), {3 * aa(600) / C ** 2:.2e} (a_a(600)) s; C_h = {C / math.sqrt(3):.0f} m/s")
print(f"τ0 con a_a(1203) y 656 m/s = {3 * aa(1203) / 656 ** 2:.2e} s")
for T in (1500, 1440, 1300, 1200, 700):
    print(f"τ_quim({T}) = {1 / k(T):.2e} s")
for nom, L in (("δ_r", 2.98e-9), ("0.34 µm", 0.34e-6)):
    print(f"{nom}: τ_th = {L ** 2 / aa(1440):.2e} s, τ_ac = {L / CL:.2e} s ({L / 656:.2e} con C_s,f)")
print(f"τ_visc = {1e11 / 5.82e8:.0f} a {1e12 / 5.82e8:.0f} s")

seccion("5. Damköhler")
G = 1.1e9 / la(1440)
dr = 1440 ** 2 / (BP * G)
md = 156.0
print(f"G = {G:.2e} K/m, δ_r = {dr * 1e9:.2f} nm, residencia δ_r ρ_a/ṁ = {dr * ra(1440) / md:.2e} s, 1/k(1440) = {1 / k(1440):.2e} s")
for Ts in (1200, 1300, 1400, 1440, 1500):
    Q = integral(Cc, 300, 600) + HM + integral(Ca, 600, Ts) + Hp(Ts)
    eps = Ca(Ts) * Ts ** 2 / (BP * Q)
    print(f"T_s = {Ts}: Q* = {Q:.3e} J/kg, ε = {eps:.4f}, a_a = {aa(Ts):.2e}, D_v* = {aa(Ts) * eps:.2e} m²/s")
eps = Ca(1440) * 1440 ** 2 / (BP * 3.12e6)
print(f"D_v* por la definición (ṁ = {md:.0f}) = {dr * md / ra(1440):.2e} m²/s; ṁ Q* = {md * 3.12e6:.2e} W/m²")
for D in (1e-11, 1e-10, 1e-9, 1e-8):
    print(f"D_v = {D:g}: τ_trans(δ_r) = {dr ** 2 / D:.2e} s, Da = {aa(1440) * eps / D:.3g} (fórmula), {dr * md / (ra(1440) * D):.3g} (definición)")
print(f"Stokes y Einstein con η = 1e11 Pa·s: D = {1.380649e-23 * 600 / (6 * math.pi * 1e11 * 2.5e-10):.1e} m²/s")
