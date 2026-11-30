"""Figura del Paso 2: descarga RLC de la Tabla 2.1 y flujo de calor I0(t) según dos lecturas de la fórmula de Wu."""
import os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from circuito_wu import *

AZUL, NARANJA, GRIS, TINTA, TENUE = "#257de0", "#f47230", "#9aa5b6", "#1b2330", "#5b6575"
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "axes.edgecolor": GRIS, "axes.labelcolor": TINTA,
                     "xtick.color": TENUE, "ytick.color": TENUE, "axes.spines.top": False, "axes.spines.right": False})
t = np.linspace(0, 15e-6, 30001); us = t * 1e6
I, Vc = rlc(t)
fig, ejes = plt.subplots(3, 1, figsize=(9, 8.5), dpi=150, sharex=True)
ax = ejes[0]; ax.plot(us, I / 1e3, color=AZUL, lw=2); ax.axhline(0, color=GRIS, lw=.8)
ax.set_title("Corriente de descarga I(t)", loc="left", fontsize=11, color=TINTA); ax.set_ylabel("I [kA]")
ax = ejes[1]; ax.plot(us, Vc, color=AZUL, lw=2); ax.axhline(0, color=GRIS, lw=.8)
ax.set_title(r"Voltaje del condensador $V_C(t)$", loc="left", fontsize=11, color=TINTA); ax.set_ylabel(r"$V_C$ [V]")
ax = ejes[2]
q1 = FRACCION * np.abs(Vc * I) / A_G; q2 = FRACCION * I**2 * R_EQ / A_G
ax.plot(us, q1 / 1e9, color=AZUL, lw=2); ax.plot(us, q2 / 1e9, color=NARANJA, lw=2)
ax.annotate(r"$0.05\,|V_C I|/A_g$", (0.61, q1.max() / 1e9), textcoords="offset points", xytext=(14, -4), fontsize=9, color=TINTA)
ax.annotate(r"$0.05\,I^2 R_{eq}/A_g$", (3.61, FRACCION * (rlc(np.array([3.61e-6]))[0][0])**2 * R_EQ / A_G / 1e9), textcoords="offset points", xytext=(10, 14), fontsize=9, color=TINTA)
ax.set_title(r"Flujo de calor a la superficie $I_0(t)$, dos lecturas de la fórmula de Wu", loc="left", fontsize=11, color=TINTA)
ax.set_ylabel(r"$I_0$ [10⁹ W/m²]"); ax.set_xlabel("t [µs]")
for a in ejes: a.grid(axis="y", color="#e5e8ee", lw=.6); a.set_xlim(0, 15)
fig.suptitle("Descarga del circuito de la Tabla 2.1 de Wu et al. (2025)", x=.02, ha="left", fontsize=12, color=TINTA)
fig.tight_layout(rect=(0, 0, 1, .96))
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figuras", "paso2_fuente.png"), facecolor="white")
print("ok")
