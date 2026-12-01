"""Simulador único de las tres etapas del modelo de Wu et al. (2025), Ecs. 2.1 a 2.20.

Método de entalpía en malla uniforme, diferencias finitas explícitas. x = 0 es la cola y la última celda es la superficie.
Cada celda guarda su temperatura T y su fracción fundida f; la condición de Stefan (Ec. 2.11 sin el término de flujo)
se cumple de forma implícita, porque la energía que llega a una celda a T_m se invierte en fundirla.

Interruptores que reproducen las variantes de la formulación publicada:
  termino_interfaz: 0 sin término de flujo en la interfaz; 1 suma (1 - R_r) I(s_m) a la interfaz, como la Ec. 2.11 si I ya
                    no incluye (1 - R_r); 2 suma (1 - R_r)^2 I_0 e^(-alfa (s - s_m)), como la Ec. 2.11 si I se toma de la Ec. 2.2.
  termino_conv:     0 sin el término - m C_s T_s de la Ec. 2.10; 1 con C_s = C_a(T_s) y T_s absoluta.
  fuente_volumen:   True usa la absorción en volumen de las Ecs. 2.3 y 2.7 (como Wu); False aplica la corrección C4.
La superficie se mantiene fija: la recesión acumulada se calcula aparte con la Ec. 2.14.
"""
import numpy as np

try:
    from numba import njit
except ImportError:                       # sin numba el código funciona, pero es unas cien veces más lento
    def njit(*a, **k):
        return (lambda f: f) if not (a and callable(a[0])) else a[0]

from propiedades_wu import T_M, H_M, A_P, B_P, RHO_REF, ALFA_SOLIDO, ALFA_FUNDIDO, EPS
from circuito_wu import C, V0, R_EQ, L_EQ, A_G, FRACCION

SIGMA = 5.67e-8
RHO_M = 0.5 * ((2.119 + 7.92e-4 * T_M - 2.105e-6 * T_M**2) * 1e3 + (2.07 - 7e-4 * T_M) * 1e3)  # Ec. 2.11, promedio a T_m


@njit(cache=True)
def _kc(T):  return (5.023 + 6.11e-2 * T) * 1e-2
@njit(cache=True)
def _ka(T):  return (87.53 - 0.14 * T + 5.82e-5 * T * T) * 1e-2
@njit(cache=True)
def _rc(T):  return (2.119 + 7.92e-4 * T - 2.105e-6 * T * T) * 1e3
@njit(cache=True)
def _ra(T):  return (2.07 - 7e-4 * T) * 1e3
@njit(cache=True)
def _cc(T):  return 514.9 + 1.563 * T
@njit(cache=True)
def _ca(T):  return 904.2 + 0.653 * T
@njit(cache=True)
def _hp(T):  return 1.774e6 - 279.2 * T


@njit(cache=True)
def _flujo(t, lectura, L, R, Cap, V):
    w0 = 1.0 / np.sqrt(L * Cap); a = R / (2.0 * L); wd = np.sqrt(w0 * w0 - a * a)
    I = V / (L * wd) * np.exp(-a * t) * np.sin(wd * t)
    Vc = V * np.exp(-a * t) * (np.cos(wd * t) + a / wd * np.sin(wd * t))
    p = abs(Vc * I) if lectura == 0 else I * I * R
    return FRACCION * p / A_G


@njit(cache=True)
def _simular(t_fin, N, S, R_r, termino_interfaz, termino_conv, fuente_volumen, lectura, L, T0, T_fija, n_guardar):
    dx = S / N
    T = np.full(N, T0); f = np.zeros(N)
    # paso de tiempo estable para la mayor difusividad del intervalo 300 a 1500 K
    dmax = 0.0
    for Tk in range(300, 1501, 10):
        d1 = _kc(Tk) / (_rc(Tk) * _cc(Tk)); d2 = _ka(Tk) / (_ra(Tk) * _ca(Tk))
        dmax = max(dmax, d1, d2)
    dt = 0.45 * dx * dx / dmax
    pasos = int(t_fin / dt) + 1
    cada = max(1, pasos // n_guardar)
    nreg = pasos // cada + 1
    reg = np.zeros((nreg, 10))      # t, T_s, espesor fundido, posición de la interfaz, m, recesión, q0, E_arco, E_extra, E_conv
    k = np.zeros(N); F = np.zeros(N + 1); dE = np.zeros(N)
    ec = np.empty(N); ea = np.empty(N)                 # atenuación de Beer-Lambert en cada celda (Ec. 2.2)
    for i in range(N):
        ec[i] = ALFA_SOLIDO * np.exp(-ALFA_SOLIDO * (S - (i + 0.5) * dx))
        ea[i] = ALFA_FUNDIDO * np.exp(-ALFA_FUNDIDO * (S - (i + 0.5) * dx))
    t = 0.0; rec = 0.0; E_arco = 0.0; E_extra = 0.0; E_conv = 0.0; j = 0
    for n in range(pasos):
        q0 = _flujo(t, lectura, L, R_EQ, C, V0)
        for i in range(N):
            k[i] = (1.0 - f[i]) * _kc(T[i]) + f[i] * _ka(T[i])
        for i in range(1, N):
            kf = 2.0 * k[i] * k[i - 1] / (k[i] + k[i - 1])
            F[i] = -kf * (T[i] - T[i - 1]) / dx        # flujo de calor en la dirección +x
        F[0] = 0.0                                     # cola adiabática (Ec. 2.5)
        # tasa de pérdida de masa (Ec. 2.15) y sumidero de despolimerización (Ec. 2.8), solo en el fundido
        m = 0.0
        for i in range(N):
            if f[i] > 0.0:
                g = A_P * _ra(T[i]) * np.exp(-B_P / T[i]) * f[i]
                m += g * dx
                dE[i] = -g * _hp(T[i])
            else:
                dE[i] = 0.0
        conv = m * _ca(T[N - 1]) * T[N - 1] if termino_conv == 1 else 0.0
        F[N] = -((1.0 - R_r) * q0 - EPS * SIGMA * T[N - 1] ** 4 - conv)  # superficie (Ecs. 2.4 y 2.10, signo C3)
        for i in range(N):
            dE[i] += -(F[i + 1] - F[i]) / dx
        if fuente_volumen:
            for i in range(N):
                dE[i] += (1.0 - R_r) * q0 * (ea[i] if f[i] > 0.5 else ec[i])
        extra = 0.0
        if termino_interfaz > 0 and f[N - 1] > 0.0:
            i = N - 1
            while i > 0 and f[i] >= 1.0:
                i -= 1
            fac = (1.0 - R_r) if termino_interfaz == 1 else (1.0 - R_r) ** 2
            extra = fac * q0 * ea[i] / ALFA_FUNDIDO
            dE[i] += extra / dx
        # actualización de entalpía celda por celda
        for i in range(N):
            e = dE[i] * dt
            if f[i] <= 0.0 and e >= 0.0 or f[i] <= 0.0 and T[i] < T_M:
                Tn = T[i] + e / (_rc(T[i]) * _cc(T[i]))
                if Tn > T_M:
                    resto = (Tn - T_M) * _rc(T[i]) * _cc(T[i]); T[i] = T_M; f[i] = resto / (RHO_M * H_M)
                else:
                    T[i] = Tn
            elif f[i] >= 1.0 and (e >= 0.0 or T[i] > T_M):
                Tn = T[i] + e / (_ra(T[i]) * _ca(T[i]))
                if Tn < T_M:
                    resto = (Tn - T_M) * _ra(T[i]) * _ca(T[i]); T[i] = T_M; f[i] = 1.0 + resto / (RHO_M * H_M)
                else:
                    T[i] = Tn
            else:
                f[i] += e / (RHO_M * H_M); T[i] = T_M
            if f[i] > 1.0:
                T[i] = T_M + (f[i] - 1.0) * RHO_M * H_M / (_ra(T_M) * _ca(T_M)); f[i] = 1.0
            elif f[i] < 0.0:
                T[i] = T_M + f[i] * RHO_M * H_M / (_rc(T_M) * _cc(T_M)); f[i] = 0.0
        if T_fija > 0.0:                               # opción para la cota analítica: superficie a temperatura fija
            T[N - 1] = T_fija; f[N - 1] = 1.0
        rec += m / RHO_REF * dt
        E_arco += (1.0 - R_r) * q0 * dt; E_extra += extra * dt; E_conv += conv * dt
        t += dt
        if n % cada == 0 and j < nreg:
            esp = 0.0
            for i in range(N):
                esp += f[i] * dx
            i = N - 1
            while i > 0 and f[i] > 0.0:
                i -= 1
            reg[j, 0] = t; reg[j, 1] = T[N - 1]; reg[j, 2] = esp; reg[j, 3] = (N - 1 - i) * dx if f[N - 1] > 0 else 0.0
            reg[j, 4] = m; reg[j, 5] = rec; reg[j, 6] = q0; reg[j, 7] = E_arco; reg[j, 8] = E_extra; reg[j, 9] = E_conv
            j += 1
    return reg[:j], T, f, dx


COLUMNAS = ["t", "T_s", "espesor", "frente", "m", "recesion", "q0", "E_arco", "E_extra", "E_conv"]


def simular(t_fin=50e-6, N=1000, S=8e-6, R_r=0.0, termino_interfaz=0, termino_conv=0, fuente_volumen=True,
            lectura="abs", L=L_EQ, T0=300.0, T_fija=0.0, n_guardar=4000):
    """Devuelve un diccionario de series temporales (columnas COLUMNAS), el perfil final T, f y el tamaño de celda."""
    reg, T, f, dx = _simular(t_fin, N, S, R_r, termino_interfaz, termino_conv, fuente_volumen,
                             0 if lectura == "abs" else 1, L, T0, T_fija, n_guardar)
    return {c: reg[:, i] for i, c in enumerate(COLUMNAS)}, T, f, dx


def resumen(r):
    """Cifras que se comparan con las Figs. 2.8 a 2.10."""
    t = r["t"]; e = r["espesor"]; ts = r["T_s"]
    i_fus = np.argmax(ts >= T_M - 1e-9) if (ts >= T_M - 1e-9).any() else None
    fundido = e > 1e-12
    fin = t[np.where(fundido)[0][-1]] if fundido.any() else None
    return dict(t_fusion=t[i_fus] if i_fus is not None else None, Ts_max=ts.max(), t_Ts_max=t[ts.argmax()],
                espesor_max=e.max(), t_espesor_max=t[e.argmax()], t_resolidificacion=fin,
                m_max=r["m"].max(), t_m_max=t[r["m"].argmax()], recesion=r["recesion"][-1],
                espesor_3us=np.interp(3e-6, t, e), espesor_15us=np.interp(15e-6, t, e))
