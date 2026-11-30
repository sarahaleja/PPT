"""Circuito RLC equivalente y flujo de calor del Paso 2 (Wu et al., 2025, cap. 2, p. 30 y Tabla 2.1)."""
import numpy as np

C = 12e-6          # F
V0 = 1500.0        # V
R_EQ = 25.28e-3    # ohm
L_EQ = 51.33e-9    # H
W, H = 15e-3, 45e-3
A_G = H * W        # m², cara expuesta
FRACCION = 0.05    # 5 % de la energía del canal (Alexeev et al., 2003)

def rlc(t, L=L_EQ, R=R_EQ, C=C, V0=V0):
    """Solución del RLC serie subamortiguado con el condensador cargado a V0 en t = 0.
    Devuelve corriente I(t) y voltaje del condensador V_C(t)."""
    w0 = 1 / np.sqrt(L * C); a = R / (2 * L); wd = np.sqrt(w0**2 - a**2)
    I = V0 / (L * wd) * np.exp(-a * t) * np.sin(wd * t)
    Vc = V0 * np.exp(-a * t) * (np.cos(wd * t) + a / wd * np.sin(wd * t))
    return I, Vc

def parametros(L=L_EQ, R=R_EQ, C=C):
    w0 = 1 / np.sqrt(L * C); a = R / (2 * L); wd = np.sqrt(w0**2 - a**2)
    return dict(zeta=a / w0, periodo=2 * np.pi / wd, w0=w0, alfa=a)
