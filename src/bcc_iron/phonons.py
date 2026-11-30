"""Harmonic phonon dynamical matrix and eigensolver."""
import numpy as np
from .force_constants import expanded_force_constants
from .lattice import q_grid

def dynamical_matrix(q, iron, matrices):
    D = np.zeros((3,3), complex)
    for R, phi in expanded_force_constants(matrices, iron.a):
        D -= phi*(np.exp(1j*np.dot(q,R))-1.0)/iron.mass
    return 0.5*(D+D.conj().T)

def solve_q(q, iron, matrices):
    vals, vecs = np.linalg.eigh(dynamical_matrix(q, iron, matrices))
    scale = max(float(np.max(np.abs(vals))), 1.0)
    if vals[0] < -1e-10*scale:
        raise ValueError(f"Unstable mode: eigenvalue {vals[0]:.6e}")
    return np.sqrt(np.clip(vals,0,None)), vecs

def solve_grid(n, iron, matrices):
    qs = q_grid(n, iron.a)
    ws = np.empty((len(qs),3))
    es = np.empty((len(qs),3,3), complex)
    for i,q in enumerate(qs):
        ws[i], es[i] = solve_q(q, iron, matrices)
    return qs, ws, es
