# Einstein Unified Field Research

Reproducible computational study of phonons, coarse-grained stress fluctuations, and weak-field gravity in BCC alpha-iron.

> **Scientific status:** This is an executable research baseline, not a solved unified field theory. The force constants are provisional, particularly the fourth-neighbour tensor mapping. No result from that parameter set should be described as experimentally validated until the source convention is reconciled and dispersion is compared quantitatively with the primary measurements.

## Research question
Can a material-specific microscopic model of BCC alpha-iron support reproducible calculations of phonon observables, coarse-grained stress fluctuations, and their weak-field gravitational response within established semiclassical/stochastic gravity?

This is a material test system, not a universal theory. The gravitational source is the complete stress-energy tensor; phonons alone are only one contribution.

## Implemented
- BCC primitive geometry and neighbour shells 1–5.
- Cubic symmetry expansion of force-response tensors.
- Harmonic dynamical matrix and phonon eigensolver.
- Bose occupation, zero-point/thermal energy, energy variance, RMS displacement.
- Long-wavelength elastic strain/stress covariance helpers.
- Newtonian potential, Schwarzschild radius, trace reversal, and periodic Poisson solver.
- Basic geometry, Hermiticity, acoustic sum-rule, and solver tests.

## Not yet validated
- Fourth-neighbour tensor labels, matrix placement, sign convention, and units.
- Quantitative comparison to digitized experimental dispersion along [100], [110], [111].
- Microscopic, renormalized stress-energy noise kernel and Einstein-Langevin metric covariance.
- Electron, magnetic, anharmonic, and other non-phonon contributions.

## Literature
- V. J. Minkiewicz, G. Shirane, and R. Nathans, “Phonon Dispersion Relation for Iron,” *Phys. Rev.* **162**, 528 (1967), [doi:10.1103/PhysRev.162.528](https://doi.org/10.1103/PhysRev.162.528).
- L. M. Mauger, *Phonon thermodynamics of iron and cementite*, Caltech PhD thesis (2015).
- B. L. Hu and E. Verdaguer, “Stochastic gravity: theory and applications,” *Living Reviews in Relativity* **11**, 3 (2008), [doi:10.12942/lrr-2008-3](https://doi.org/10.12942/lrr-2008-3).

## Install and run
Python 3.10+:
```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\\Scripts\\activate
pip install -e ".[dev]"
python -m bcc_iron.cli --grid 10 --temperature 300
pytest
```

## Conventions
- Lattice parameter: 2.8665 Å; mass: 55.845 u.
- BCC primitive cell contains one atom and three branches.
- An `n x n x n` q grid has `n^3` q-points and `3n^3` modes.
- Shell vectors are signed permutations of `(a/2)*(1,1,1)`, `(a/2)*(2,0,0)`, `(a/2)*(2,2,0)`, `(a/2)*(3,1,1)`, `(a/2)*(2,2,2)`.
- Force-response convention:
  `m u_ddot(0) = sum_R Phi(R) [u(R)-u(0)]`
  and `D(q) = -(1/m) sum_R Phi(R) [exp(i q.R)-1]`.
  Convert published Hessians or alternative sign conventions before use.

## Validation gates
1. Reconcile every force-constant component against original printed tables/page images; document symbols, units, signs, axes, and rotations.
2. Digitize the experimental dispersion with provenance and uncertainty.
3. Compare calculated and measured branches along high-symmetry directions and report residuals.
4. Check acoustic sum rule, cubic symmetry, Hermiticity, stability, and q-grid convergence.
5. Compare elastic constants with independent 300 K measurements.
6. Define local stress-energy consistently, include or bound omitted matter sectors, renormalize and smear correlators, and verify conservation identities before gravity response.

## Layout
`src/bcc_iron/` contains package modules; `tests/` contains tests; `docs/` contains theory, provenance, and status; `data/` stores raw/processed data; `results/` stores generated output.

Raw data must never be overwritten. Record source page/table/figure, units, digitization method, and uncertainty. MIT applies to original code only; source datasets retain their original rights.
