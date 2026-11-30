import numpy as np
from bcc_iron.constants import Iron
from bcc_iron.force_constants import provisional_force_constants
from bcc_iron.phonons import dynamical_matrix, solve_q

def test_gamma_sum_rule():
    assert np.allclose(dynamical_matrix(np.zeros(3),Iron(),provisional_force_constants()),0)

def test_hermitian():
    D=dynamical_matrix(np.array([1.2e9,2.1e9,-.7e9]),Iron(),provisional_force_constants())
    assert np.allclose(D,D.conj().T,rtol=1e-12,atol=1e8)

def test_solver_shape():
    w,e=solve_q(np.array([1e9,1.5e9,.4e9]),Iron(),provisional_force_constants())
    assert w.shape==(3,) and e.shape==(3,3) and np.isfinite(w).all()
