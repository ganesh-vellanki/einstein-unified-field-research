"""Continuum Gaussian-elastic stress covariance helpers.

This is a long-wavelength approximation, NOT the full renormalized QFT
stress-energy noise kernel.
"""
import numpy as np

def cubic_stiffness(C11, C12, C44):
    C = np.zeros((3,3,3,3))
    for i in range(3):
        C[i,i,i,i] = C11
        for j in range(3):
            if i != j:
                C[i,i,j,j] = C12
                C[i,j,i,j] = C44
                C[i,j,j,i] = C44
    return C

def strain_amplitude(q, polarization):
    return 0.5j*(np.outer(q,polarization)+np.outer(polarization,q))

def stress_amplitude(q, polarization, stiffness):
    return np.einsum("ijkl,kl->ij", stiffness, strain_amplitude(q,polarization))

def propagate_stress_covariance(strain_covariance, stiffness):
    return np.einsum("ijab,klcd,abcd->ijkl", stiffness, stiffness, strain_covariance)
