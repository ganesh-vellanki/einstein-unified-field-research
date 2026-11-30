# Theory outline

The force-response convention is
\[
m\ddot{\mathbf u}_0=\sum_R\Phi(R)(\mathbf u_R-\mathbf u_0),\qquad
D(\mathbf q)=-\frac1m\sum_R\Phi(R)(e^{i\mathbf q\cdot R}-1).
\]
Normal modes satisfy \(D(\mathbf q)e_{\mathbf q s}=\omega_{\mathbf q s}^2e_{\mathbf q s}\), and
\[
H=\sum_{\mathbf q s}\hbar\omega_{\mathbf q s}
(a^\dagger_{\mathbf q s}a_{\mathbf q s}+\tfrac12).
\]
At long wavelengths, \(\epsilon_{ij}=(\partial_i u_j+\partial_j u_i)/2\) and
\(\sigma_{ij}=C_{ijkl}\epsilon_{kl}\). This continuum stress model is not the full relativistic stress-energy operator.

Semiclassical gravity is
\[
G_{\mu\nu}+\Lambda g_{\mu\nu}=
\frac{8\pi G}{c^4}\langle\hat T_{\mu\nu}\rangle_{\rm ren}.
\]
Stochastic gravity uses the noise kernel
\[
N_{\mu\nu\rho\sigma}(x,y)=
\frac12\langle\{\delta\hat T_{\mu\nu}(x),\delta\hat T_{\rho\sigma}(y)\}\rangle.
\]
In linearized harmonic gauge, \(\Box\bar h_{\mu\nu}=-16\pi G T_{\mu\nu}/c^4\).
A valid calculation requires a consistently defined, conserved, renormalized and smeared source. This repository does not yet calculate that full object.
