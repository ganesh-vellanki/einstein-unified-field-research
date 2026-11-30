"""Run provisional BCC iron phonon baseline."""
import argparse
import numpy as np
from .constants import Iron
from .force_constants import provisional_force_constants
from .phonons import solve_grid
from .thermodynamics import thermal_energy, zero_point_energy, energy_variance, mean_square_displacement

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--grid",type=int,default=6)
    p.add_argument("--temperature",type=float,default=300.)
    a = p.parse_args()
    iron = Iron(temperature=a.temperature)
    fc = provisional_force_constants()
    qs,w,e = solve_grid(a.grid,iron,fc)
    positive = w[w>0]
    print("BCC alpha-iron harmonic baseline (PROVISIONAL force constants)")
    print(f"q-points={len(qs)}, modes={w.size}, zero modes={(w==0).sum()}")
    print(f"frequency range={positive.min()/2/np.pi/1e12:.6f}..{positive.max()/2/np.pi/1e12:.6f} THz")
    print(f"sampled stable={bool(np.all(w>=0))}; density={iron.density:.3f} kg/m^3")
    print(f"ZPE={zero_point_energy(w):.8e} J; thermal={thermal_energy(w,a.temperature):.8e} J")
    print(f"energy std={np.sqrt(energy_variance(w,a.temperature)):.8e} J")
    print(f"3D RMS displacement={np.sqrt(mean_square_displacement(w,a.temperature,iron.mass)):.8e} m")
    print("NOT EXPERIMENTALLY VALIDATED: resolve fourth-neighbour tensor and compare dispersion.")

if __name__ == "__main__": main()
