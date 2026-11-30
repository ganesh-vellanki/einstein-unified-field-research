"""Physical constants and baseline iron parameters."""
from dataclasses import dataclass

HBAR = 1.054571817e-34
K_B = 1.380649e-23
G = 6.67430e-11
C = 299792458.0
U = 1.66053906660e-27

@dataclass(frozen=True)
class Iron:
    a: float = 2.8665e-10
    mass: float = 55.845 * U
    temperature: float = 300.0

    @property
    def density(self):
        return 2.0 * self.mass / self.a**3
