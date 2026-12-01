"""Acople por separación de variables: los dos caminos para combinar tau_quim y tau_trans (docs/04_acople.md, sección 4).

Parte de la historia de mi reproducción del modelo de Wu (convenciones D-2: C5 y C6, celdas de 8 nm, R_r = 0):
  m_wu(t) = ∫ rho_a k(T) dx   generación de monómero por unidad de área (Ec. 2.15)
y compara:
  camino en serie:     dM/dt = m_wu(t) − M/tau_trans,  j_m = M/tau_trans      (generar y después salir)
  forma compacta en serie: A_ef = A_p/(1 + tau_trans k), masa liberada como gas sin el monómero en tránsito
  camino en paralelo:  k_ef = k + 1/tau_trans,  j_m = m_wu + rho_a delta / tau_trans mientras haya fundido
con tau_trans = delta^2/D_v y delta el espesor efectivo de la piel, delta = m_wu/(rho_a k(T_s)) en el máximo.

Uso: python3 simulaciones/acople_tau.py   (unos 4 minutos con numba; escribe simulaciones/acople_tau.csv)
"""
import os, sys
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import ablacion_wu as wu

AP, BP, AREA = 3.1e19, 41769.0, 6.75e-4          # Tabla 2.1; área expuesta, m²
DVS = (1e-8, 1e-9, 1e-10, 1e-11)                 # intervalo declarado de D_v, m²/s (03, sección 5)
tr = np.trapezoid


def serie(t, g, tau):
    """Solución exacta por tramos de dM/dt = g − M/tau (g constante en cada paso): la integral de Duhamel."""
    M = np.zeros_like(t)
    for n in range(1, len(t)):
        f = np.exp(-(t[n] - t[n - 1]) / tau)
        M[n] = M[n - 1] * f + g[n] * tau * (1 - f)
    return M, M / tau


def main():
    r, _, _, _ = wu.simular(t_fin=50e-6, N=1000, S=8e-6, termino_conv=1, termino_interfaz=0, fuente_volumen=False)
    t, Ts, g, esp = r["t"], r["T_s"], r["m"], r["espesor"]
    k = AP * np.exp(-BP / Ts)
    ra = (2.07 - 7e-4 * Ts) * 1e3
    i = g.argmax()
    delta = g[i] / (ra[i] * k[i])
    fundido = esp > 1e-12
    t_res = t[np.where(fundido)[0][-1]]
    antes = t <= t_res
    m_wu = tr(g, t) * AREA * 1e9
    t50 = lambda j: t[np.searchsorted(np.cumsum(j), 0.5 * j.sum())]
    print(f"Wu: T_s max = {Ts.max():.0f} K, m max = {g[i]:.0f} kg/(m²·s) a {t[i] * 1e6:.2f} µs, masa = {m_wu:.1f} µg, "
          f"mitad de la masa a {t50(g) * 1e6:.2f} µs, resolidificación a {t_res * 1e6:.2f} µs")
    print(f"espesor efectivo de la piel en el máximo: delta = {delta * 1e9:.1f} nm; Da = 1 con D_v = {delta * g[i] / ra[i]:.2e} m²/s")
    cols = {"t_us": t * 1e6, "wu": g}
    print("\nD_v [m²/s]  tau_trans [s]  Da     j_max  t(j_max) [µs]  mitad [µs]  liberada [µg]  atrapada [µg]  max rho_v/rho_a   paralelo [µg]   compacta [µg]")
    for D in DVS:
        tau = delta ** 2 / D
        M, j = serie(t, g, tau)
        Da = delta * g[i] / (ra[i] * D)
        lib = tr(j[antes], t[antes]) * AREA * 1e9
        atr = M[antes][-1] * AREA * 1e9
        jp = g + np.where(fundido, ra * delta / tau, 0.0)
        jc = g / (1 + tau * k)
        print(f"{D:8.0e}   {tau:10.2e}   {Da:6.3g}  {j.max():6.1f}  {t[j.argmax()] * 1e6:8.2f}   {t50(j) * 1e6:8.2f}   "
              f"{lib:9.1f}   {atr:9.2f}   {(M / (ra * delta)).max():10.3g}   {tr(jp, t) * AREA * 1e9:12.4g}   {tr(jc, t) * AREA * 1e9:10.2f}")
        cols[f"serie_{D:.0e}"] = j
        cols[f"paralelo_{D:.0e}"] = jp
        cols[f"compacta_{D:.0e}"] = jc
        cols[f"theta_{D:.0e}"] = M / (ra * delta)        # monómero disuelto en la piel, rho_v/rho_a
    sel = t <= 6e-6                                       # la figura muestra los primeros 6 µs
    np.savetxt(os.path.join(AQUI, "acople_tau.csv"), np.column_stack([cols[c][sel] for c in cols])[::2],
               delimiter=",", header=",".join(cols), comments="", fmt="%.6g")


if __name__ == "__main__":
    main()
