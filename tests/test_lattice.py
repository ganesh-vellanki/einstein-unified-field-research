import numpy as np
from bcc_iron.lattice import neighbour_shell, primitive_vectors, reciprocal_vectors

def test_shell_counts():
    assert [len(neighbour_shell(i,1.0)) for i in range(1,6)] == [8,6,12,24,8]

def test_reciprocal_duality():
    A=primitive_vectors(2.8665e-10); B=reciprocal_vectors(2.8665e-10)
    assert np.allclose(A@B.T,2*np.pi*np.eye(3))
