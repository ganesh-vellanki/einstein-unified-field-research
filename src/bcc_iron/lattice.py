"""BCC primitive geometry and neighbour shells."""
from itertools import permutations, product
import numpy as np

SHELLS = {1:(1,1,1), 2:(2,0,0), 3:(2,2,0), 4:(3,1,1), 5:(2,2,2)}

def primitive_vectors(a):
    return 0.5*a*np.array([[-1,1,1],[1,-1,1],[1,1,-1]], float)

def reciprocal_vectors(a):
    return 2*np.pi*np.linalg.inv(primitive_vectors(a)).T

def signed_permutations(v):
    return np.array(sorted({tuple(s[i]*p[i] for i in range(3))
        for p in set(permutations(v)) for s in product((-1,1), repeat=3)}), int)

def neighbour_shell(shell, a):
    if shell not in SHELLS:
        raise ValueError("shell must be 1..5")
    return 0.5*a*signed_permutations(SHELLS[shell])

def q_grid(n, a):
    if n < 2:
        raise ValueError("n must be >= 2")
    frac = np.array(list(product(range(n), repeat=3)), float)/n
    return frac @ reciprocal_vectors(a)
