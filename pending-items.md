# Pending Research Items

This file tracks the work required to turn the current BCC iron phonon prototype into a reproducible, scientifically defensible study. The items are ordered by dependency and priority.

**Status:** research prototype; not a validated quantum-gravity result and not a completed Theory of Everything.

## 1. Resolve and validate the iron force-constant model

- [ ] Revisit the original fifth-neighbour Born–von Kármán fit in Minkiewicz, Shirane & Nathans (1967), *Phonon Dispersion Relation for Iron*, Phys. Rev. 162, 528, DOI: [10.1103/PhysRev.162.528](https://doi.org/10.1103/PhysRev.162.528).
- [ ] Reconcile the force-constant notation and units in the original paper with the tabulation in Mauger (2015), *Phonon thermodynamics of iron and cementite*.
- [ ] Resolve the fourth-neighbour tensor mapping. In particular, account for all tabulated fourth-neighbour components (including the reported 4YZ = 0.52 N/m) and verify the symmetry-related matrix entries. The current provisional K4 mapping is incomplete.
- [ ] Verify the sign convention: whether each published tensor is the force on the origin due to a neighbour displacement, and how it enters the dynamical matrix.
- [ ] Record exact source page/table/equation references and transcribe the full parameter set with units and uncertainty where available.
- [ ] Add a machine-readable, source-attributed force-constant dataset; do not silently replace provisional values.
- [ ] Add tests for tensor symmetry, neighbour-shell multiplicities, translational invariance (acoustic sum rule), and dynamical-matrix Hermiticity.

## 2. Validate phonon dispersion and thermodynamics

- [ ] Recompute the dispersion after the force-constant model is resolved.
- [ ] Compare calculated branches along the same high-symmetry directions and at the same temperature as published neutron-scattering data.
- [ ] Quantify agreement using branch-resolved errors (for example, RMS frequency error) and document any fitting procedure.
- [ ] Check dynamical stability over a sufficiently dense Brillouin-zone sampling, not only the current 10×10×10 grid.
- [ ] Check convergence with supercell/q-grid size and report finite-size effects.
- [ ] Recalculate 300 K zero-point energy, thermal energy, energy variance, and displacement covariance using the validated spectrum.
- [ ] Compare thermodynamic and elastic quantities with independent experimental or authoritative reference values.
- [ ] Assess the limits of the harmonic approximation, especially at elevated temperatures where anharmonicity matters.

## 3. Build a defensible stress model

- [ ] Define the microscopic stress/energy-momentum tensor consistently, rather than treating continuum elastic stress as automatically equivalent to the local relativistic stress-energy tensor.
- [ ] Specify the local energy density and energy-current construction for the lattice model, including how interaction energy is assigned.
- [ ] Derive the stress operator from a clearly stated Hamiltonian or metric-coupling prescription.
- [ ] Include the contributions omitted by a phonon-only model (electrons, magnetic degrees of freedom, nuclei, and electromagnetic fields), or state and quantify the approximation.
- [ ] Derive the relevant stress components and their mode-coupling matrix elements.
- [ ] Verify energy-momentum conservation / lattice Ward-identity counterparts within the chosen approximation.

## 4. Derive and calculate stress-energy correlations

- [ ] Define the connected, symmetrized stress-energy noise kernel:
  \[
  N_{\mu\nu\rho\sigma}(x,y)
  = \tfrac12\langle\{\delta\hat T_{\mu\nu}(x),
  \delta\hat T_{\rho\sigma}(y)\}\rangle.
  \]
- [ ] Derive the required thermal correlators from the phonon Hamiltonian, stating the thermal state, operator ordering, and Fourier conventions.
- [ ] Use Wick's theorem only where the Gaussian/harmonic assumptions apply; identify corrections from anharmonicity and non-Gaussian effects.
- [ ] Address ultraviolet behaviour, composite-operator renormalization, contact terms, and spacetime smearing before interpreting coincident-point correlators.
- [ ] Check symmetry, positivity properties where applicable, and conservation constraints of the computed kernel.
- [ ] Add numerical tests against analytically tractable limits (for example, a single harmonic oscillator and a simplified lattice).

## 5. Connect the matter correlations to gravity

- [ ] State explicitly that the initial gravity calculation is linearized semiclassical/stochastic gravity in a weak-field regime, not a quantization of spacetime.
- [ ] Fix metric signature, units, gauge, Green-function conventions, and normalization consistently throughout the derivation.
- [ ] Derive the retarded response of metric perturbations to the chosen stress-energy source.
- [ ] Propagate the properly smeared noise kernel through the retarded Green functions to obtain metric-perturbation correlations.
- [ ] Separate mean-field gravitational response from induced fluctuations and identify which observables are gauge invariant.
- [ ] Estimate the magnitude of the effect for the finite iron sample and compare it with relevant backgrounds and measurement limits.
- [ ] Check limiting cases against Newtonian gravity and established linearized-GR results.

## 6. Reproducibility, validation, and publication

- [ ] Pin and document software versions and the computational environment.
- [ ] Add tests for all equations and numerical routines, including convergence and dimensional-analysis checks.
- [ ] Provide scripts/notebooks that regenerate every reported table and figure from the documented input data.
- [ ] Record provenance, licensing, and permitted reuse for every external dataset.
- [ ] Add uncertainty propagation for force constants, temperature, finite-size effects, and numerical approximations.
- [ ] Write a methods/results manuscript only after the force-constant model and phonon calculations have been independently checked.
- [ ] Clearly distinguish established theory, reproduced literature results, new calculations, assumptions, and conjectures.
- [ ] Obtain independent expert review before making claims beyond the validated scope.

## 7. Longer-term questions (not prerequisites for the iron study)

- [ ] Determine whether the material-specific calculation reveals any result beyond established semiclassical/stochastic-gravity expectations.
- [ ] If a genuinely new framework is proposed, formulate its action or governing equations and demonstrate mathematical consistency.
- [ ] Show recovery of general relativity and the Standard Model in their tested regimes.
- [ ] Derive at least one novel, falsifiable prediction and identify a feasible experimental test.

---

## Current known blockers

1. **Fourth-neighbour force-constant mapping is unresolved.** Current K4 values in the prototype are provisional and must not be treated as a validated literature transcription.
2. **The current phonon outputs are preliminary.** They have not yet been benchmarked against the measured dispersion.
3. **The current stress module is a continuum-elasticity prototype.** It is not yet a complete microscopic relativistic stress-energy operator or a calculated QFT noise kernel.
4. **The current gravity module is a weak-field/Newtonian numerical scaffold.** It is not a full tensor Einstein solver and does not establish a new theory of gravity.

## Key references to verify and use

- V. J. Minkiewicz, G. Shirane, and R. Nathans, “Phonon Dispersion Relation for Iron,” *Physical Review* **162**, 528 (1967). [https://doi.org/10.1103/PhysRev.162.528](https://doi.org/10.1103/PhysRev.162.528)
- L. M. Mauger, *Phonon thermodynamics of iron and cementite* (Ph.D. thesis, 2015). Use the original thesis tables/equations and verify all tensor-component mappings before importing values.
- A. relevant high-temperature reference to investigate: Mauger et al., “Nonharmonic phonons in α-iron at high temperatures,” *Physical Review B* **90**, 064303 (2014). [https://doi.org/10.1103/PhysRevB.90.064303](https://doi.org/10.1103/PhysRevB.90.064303)
