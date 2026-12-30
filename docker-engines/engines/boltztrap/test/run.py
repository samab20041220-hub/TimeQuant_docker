#!/usr/bin/env python3
"""BoltzTraP2 interpolation reproduces a tight-binding band away from the input k-points.

Runs a real calculation and compares it with a known value; exit 1 otherwise.
"""

import numpy as np
from ase.build import bulk
from BoltzTraP2 import fite, sphere

atoms = bulk("Cu", "sc", a=3.0)


def band(k):
    return 0.1 * np.cos(2 * np.pi * np.asarray(k)).sum(axis=-1)  # hartree


class Data:
    kpoints = np.array([[i, j, k] for i in range(8) for j in range(8) for k in range(8)]) / 8.0
    ebands = band(kpoints)[None, :]
    atoms = atoms
    mommat = None

    def get_lattvec(self):
        return atoms.cell.array.T / 0.529177210903


data = Data()
equivalences = sphere.get_equivalences(atoms, None, 20 * len(data.kpoints))
coeffs = fite.fitde3D(data, equivalences)
kpt = np.array([[0.13, 0.27, 0.41], [0.05, 0.55, 0.33]])
eig, _ = fite.getBands(kpt, equivalences, data.get_lattvec(), coeffs)
err = np.abs(eig[0] - band(kpt)).max()
print(f"max interpolation error={err:.2e} Ha")
assert err < 1e-4
