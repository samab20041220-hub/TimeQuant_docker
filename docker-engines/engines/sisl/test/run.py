#!/usr/bin/env python3
"""Graphene nearest-neighbour bands: +-3|t| at Gamma, Dirac point at K.

Runs a real calculation and compares it with a known value; exit 1 otherwise.
"""

import numpy as np
import sisl

geom = sisl.geom.graphene()
H = sisl.Hamiltonian(geom)
H.construct([(0.1, 1.44), (0.0, -2.7)])
gamma = H.eigh([0, 0, 0])
k = H.eigh([2 / 3, 1 / 3, 0])
print("Gamma:", np.round(gamma, 4), "K:", np.round(k, 6))
assert np.allclose(gamma, [-8.1, 8.1], atol=1e-6) and np.abs(k).max() < 1e-6
