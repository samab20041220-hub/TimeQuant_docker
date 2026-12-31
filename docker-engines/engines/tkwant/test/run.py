#!/usr/bin/env python3
"""A stationary state keeps its density under time evolution.

Runs a real calculation and compares it with a known value; exit 1 otherwise.
"""

import kwant
import numpy as np
import tkwant

lat = kwant.lattice.square(norbs=1)
syst = kwant.Builder()
syst[(lat(x, 0) for x in range(10))] = 2.0
syst[lat.neighbors()] = -1.0
fsyst = syst.finalized()
e, v = np.linalg.eigh(fsyst.hamiltonian_submatrix())
wave = tkwant.onebody.WaveFunction.from_kwant(syst=fsyst, psi_init=v[:, 0], energy=e[0])
density = kwant.operator.Density(fsyst)
wave.evolve(time=20.0)
err = np.abs(wave.evaluate(density) - np.abs(v[:, 0]) ** 2).max()
print(f"max density drift={err:.2e}")
assert err < 1e-6
