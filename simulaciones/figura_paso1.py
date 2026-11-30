"""Figura del Paso 1: propiedades de la Tabla 2.1 de Wu et al. (2025) entre 300 y 1500 K."""
import os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from propiedades_wu import *

AZUL, NARANJA, GRIS, TINTA, TENUE = "#257de0", "#f47230", "#9aa5b6", "#1b2330", "#5b6575"
plt.rcParams.update({"font.family": "sans-serif", "font.size": 10, "axes.edgecolor": GRIS,
                     "axes.labelcolor": TINTA, "xtick.color": TENUE, "ytick.color": TENUE,
                     "axes.spines.top": False, "axes.spines.right": False})

Ts = np.linspace(300, T_M, 200)
Tf = np.linspace(T_M, 1500, 400)
paneles = [
    ("Conductividad térmica", "k [W/(m·K)]", k_solido, k_fundido, 1),
    ("Densidad", "ρ [kg/m³]", rho_solido, rho_fundido, 1),
    ("Calor específico", "C [J/(kg·K)]", c_solido, c_fundido, 1),
    ("Difusividad térmica k/(ρC)", "a [10⁻⁷ m²/s]", difusividad_solido, difusividad_fundido, 1e7),
]
fig, ejes = plt.subplots(2, 2, figsize=(10, 7), dpi=150)
for ax, (titulo, ylab, fs, ff, esc) in zip(ejes.flat, paneles):
    ax.plot(Ts, fs(Ts) * esc, color=AZUL, lw=2)
    ax.plot(Tf, ff(Tf) * esc, color=NARANJA, lw=2)
    ax.axvline(T_M, color=GRIS, lw=1, ls="--")
    ax.axvline(1439, color=GRIS, lw=1, ls=":")
    ax.set_title(titulo, loc="left", fontsize=11, color=TINTA)
    ax.set_ylabel(ylab); ax.set_xlabel("T [K]")
    ax.grid(axis="y", color="#e5e8ee", lw=.6)
    ax.set_xlim(280, 1520)
    # etiquetas directas
    dy = -16 if titulo == "Densidad" else 8
    ax.annotate("sólido", (Ts[100], fs(Ts[100]) * esc), textcoords="offset points", xytext=(0, dy), color=TINTA, fontsize=9, ha="center")
    ax.annotate("fundido", (Tf[300], ff(Tf[300]) * esc), textcoords="offset points", xytext=(0, 8), color=TINTA, fontsize=9, ha="center")
ax0 = ejes[0, 0]
ax0.text(T_M + 8, ax0.get_ylim()[1] * .97, r"$T_m$ = 600 K", color=TENUE, fontsize=8, va="top")
ax0.text(1439 - 8, ax0.get_ylim()[1] * .97, r"$T_s$ máx. (Fig. 2.9)", color=TENUE, fontsize=8, va="top", ha="right")
ax0.plot(1203, k_fundido(1203), "o", ms=5, color=NARANJA, mec="white", mew=1.5)
ax0.annotate("mínimo: 0.033 W/(m·K)\na 1203 K", (1203, k_fundido(1203)), textcoords="offset points", xytext=(-6, 26), fontsize=8, color=TINTA, ha="right")
ax1 = ejes[0, 1]
ax1.plot(298, RHO_REF, "s", ms=6, color=TINTA, mec="white", mew=1.5)
ax1.annotate(r"$\rho_{ref}$ = 1933 kg/m³", (298, RHO_REF), textcoords="offset points", xytext=(10, -22), fontsize=8, color=TINTA)
ax1.plot(298, rho_solido(298), "o", ms=5, color=AZUL, mec="white", mew=1.5)
ax1.annotate(r"$\rho_c$(298 K) = 2168 kg/m³", (298, rho_solido(298)), textcoords="offset points", xytext=(10, 2), fontsize=8, color=TINTA)
fig.suptitle("Propiedades del PTFE según la Tabla 2.1 de Wu et al. (2025)", x=.02, ha="left", fontsize=12, color=TINTA)
fig.tight_layout(rect=(0, 0, 1, .96))
salida = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figuras", "paso1_propiedades.png")
fig.savefig(salida, facecolor="white")
print("ok", salida)
