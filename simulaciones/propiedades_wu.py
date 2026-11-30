"""Propiedades del PTFE según Wu et al. (2025), Tabla 2.1. T en K, unidades SI."""

T_M = 600.0  # temperatura de fusión [K]

def k_solido(T):    return (5.023 + 6.11e-2 * T) * 1e-2                  # W/(m·K)
def k_fundido(T):   return (87.53 - 0.14 * T + 5.82e-5 * T**2) * 1e-2    # W/(m·K)
def rho_solido(T):  return (2.119 + 7.92e-4 * T - 2.105e-6 * T**2) * 1e3 # kg/m³
def rho_fundido(T): return (2.07 - 7e-4 * T) * 1e3                       # kg/m³
def c_solido(T):    return 514.9 + 1.563 * T                             # J/(kg·K)
def c_fundido(T):   return 904.2 + 0.653 * T                             # J/(kg·K)
def H_p(T):         return 1.774e6 - 279.2 * T                           # J/kg

RHO_REF = 1933.0      # kg/m³, "densidad de referencia a 298 K"
ALFA_SOLIDO = 5.6     # m⁻¹ (0.056 cm⁻¹)
ALFA_FUNDIDO = 22.0   # m⁻¹ (0.22 cm⁻¹)
EPS = 0.92
H_M = 5.86e4          # J/kg
E_T = 3.473e6         # J/kg
A_P = 3.1e19          # 1/s
B_P = 41769.0         # K
R_ESP = 83.14         # J/(kg·K), constante que usa Wu en la Ec. 2.9

def difusividad_solido(T):  return k_solido(T) / (rho_solido(T) * c_solido(T))
def difusividad_fundido(T): return k_fundido(T) / (rho_fundido(T) * c_fundido(T))
