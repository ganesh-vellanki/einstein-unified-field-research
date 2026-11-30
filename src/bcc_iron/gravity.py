"""Weak-field helper functions; source construction is outside this module."""
import numpy as np
from .constants import G, C

def newtonian_potential(mass_kg, radius_m):
    if mass_kg < 0 or radius_m <= 0: raise ValueError("mass >= 0 and radius > 0 required")
    return -G*mass_kg/radius_m

def schwarzschild_radius(mass_kg):
    if mass_kg < 0: raise ValueError("mass must be >= 0")
    return 2*G*mass_kg/C**2

def trace_reverse(T):
    T = np.asarray(T,float)
    if T.shape != (4,4): raise ValueError("T must be 4x4")
    eta = np.diag([-1.,1.,1.,1.])
    return T - 0.5*eta*np.einsum("ab,ab->",eta,T)

def poisson_periodic(rho, dx):
    """Solve periodic Newtonian Poisson equation with mean-density mode removed."""
    rho = np.asarray(rho,float)
    if rho.ndim != 3 or len(set(rho.shape)) != 1 or dx <= 0:
        raise ValueError("rho must be cubic 3D and dx > 0")
    n = rho.shape[0]
    k = 2*np.pi*np.fft.fftfreq(n,d=dx)
    kx,ky,kz = np.meshgrid(k,k,k,indexing="ij")
    k2 = kx*kx+ky*ky+kz*kz
    rhok = np.fft.fftn(rho-rho.mean())
    phik = np.zeros_like(rhok)
    mask = k2 > 0
    phik[mask] = -4*np.pi*G*rhok[mask]/k2[mask]
    return np.fft.ifftn(phik).real
