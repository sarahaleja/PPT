"""Etapa 1 del modelo de Wu (Ecs. 2.1–2.5): calentamiento del sólido hasta que la superficie llega a T_m.

Diferencias finitas explícitas en una malla uniforme. x = 0 es la cola y x = S la superficie.
Como Wu no reporta R_r, se toma R_r = 0.
"""
import numpy as np
from propiedades_wu import k_solido, rho_solido, c_solido, ALFA_SOLIDO, EPS, T_M
from circuito_wu import rlc, FRACCION, A_G, R_EQ

SIGMA = 5.67e-8

def flujo(t, lectura="abs"):
    I, Vc = rlc(t)
    return FRACCION * (abs(Vc * I) if lectura == "abs" else I * I * R_EQ) / A_G

def etapa1(lectura="abs", fuente_volumen=True, R_r=0.0, T0=300.0, S=20e-6, N=4000, t_max=3e-6):
    """Devuelve el tiempo en que la superficie llega a T_m y el perfil de temperatura en ese instante."""
    dx = S / N
    x = (np.arange(N) + 0.5) * dx
    T = np.full(N, T0)
    t = 0.0
    while t < t_max:
        k, rho, c = k_solido(T), rho_solido(T), c_solido(T)
        dt = 0.4 * dx * dx * (rho * c / k).min()
        q0 = (1 - R_r) * flujo(t, lectura)
        kf = 2 * k[1:] * k[:-1] / (k[1:] + k[:-1])
        F = np.zeros(N + 1)                       # flujo de calor en +x en las caras de las celdas
        F[1:-1] = -kf * (T[1:] - T[:-1]) / dx
        F[0] = 0.0                                # cola adiabática (Ec. 2.5)
        F[-1] = -(q0 - EPS * SIGMA * T[-1]**4)    # superficie: entra q0, sale radiación (Ec. 2.4)
        fuente = (1 - R_r) * ALFA_SOLIDO * flujo(t, lectura) * np.exp(-ALFA_SOLIDO * (S - x)) if fuente_volumen else 0.0
        T = T + dt * (-(F[1:] - F[:-1]) / dx + fuente) / (rho * c)
        t += dt
        if T[-1] >= T_M:
            return t, x, T
    return None, x, T
