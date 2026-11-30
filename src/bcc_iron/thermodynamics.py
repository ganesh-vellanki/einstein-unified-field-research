"""Harmonic phonon thermodynamic sums."""
import numpy as np
from .constants import HBAR, K_B

def bose(omega, T):
    w = np.asarray(omega, float)
    if T < 0: raise ValueError("T must be >= 0")
    if T == 0: return np.zeros_like(w)
    x = HBAR*w/(K_B*T)
    out = np.zeros_like(w)
    mask = (w > 0) & (x < 700)
    out[mask] = 1/np.expm1(x[mask])
    return out

def thermal_energy(w, T):
    w = np.asarray(w).ravel()
    return float(np.sum(HBAR*w*bose(w,T)))

def zero_point_energy(w):
    return float(0.5*HBAR*np.sum(np.asarray(w)))

def energy_variance(w, T):
    w = np.asarray(w).ravel()
    n = bose(w,T)
    return float(np.sum((HBAR*w)**2*n*(1+n)))

def mean_square_displacement(w, T, mass):
    w = np.asarray(w).ravel()
    keep = w > 0
    n = bose(w[keep],T)
    return float(np.sum(HBAR*(2*n+1)/(2*mass*w[keep]))/(len(w)/3))
