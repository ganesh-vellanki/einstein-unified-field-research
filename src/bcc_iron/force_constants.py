"""Provisional 5-shell force constants. Units: N/m.

WARNING: These are not publication-validated. Fourth-neighbour component
labels and matrix placement remain unresolved against the primary source.
Matrices use Phi(R) as force response to displacement of a neighbour.
"""
from itertools import permutations, product
import numpy as np
from .lattice import SHELLS

def provisional_force_constants():
    return {
      1: np.array([[16.88,15.01,15.01],[15.01,16.88,15.01],[15.01,15.01,16.88]]),
      2: np.diag([14.63,0.55,0.55]),
      3: np.array([[0.92,0.69,0],[0.69,0.92,0],[0,0,-0.57]]),
      # Prior implementation only; do not assume this is the correct source mapping.
      4: np.array([[-0.12,0.03,0.03],[0.03,0.03,0.0007],[0.03,0.0007,0.03]]),
      5: np.array([[-0.29,0.32,0.32],[0.32,-0.29,0.32],[0.32,0.32,-0.29]])
    }

def expanded_force_constants(matrices, a):
    """Yield Cartesian neighbour vector and cubic-symmetry-rotated Phi."""
    for shell, triple in SHELLS.items():
        seen = set()
        for p in set(permutations(range(3))):
            P = np.eye(3)[list(p)]
            for signs in product((-1.,1.), repeat=3):
                Q = np.diag(signs) @ P
                v = tuple(np.rint(Q @ np.array(triple)).astype(int))
                if v in seen:
                    continue
                seen.add(v)
                yield 0.5*a*np.array(v, float), Q @ matrices[shell] @ Q.T
