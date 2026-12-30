#!/usr/bin/env python3
"""Gamma phonons of fcc Al from EMT forces: 3 acoustic zeros, real zone-boundary modes.

Runs a real calculation and compares it with a known value; exit 1 otherwise.
"""

import numpy as np
from ase import Atoms
from ase.calculators.emt import EMT
from phonopy import Phonopy
from phonopy.structure.atoms import PhonopyAtoms

a = 4.05
cell = [[0, a / 2, a / 2], [a / 2, 0, a / 2], [a / 2, a / 2, 0]]
ph = Phonopy(PhonopyAtoms(symbols=["Al"], cell=cell, scaled_positions=[[0, 0, 0]]), np.diag([4, 4, 4]))
ph.generate_displacements(distance=0.01)
forces = []
for s in ph.supercells_with_displacements:
    atoms = Atoms(s.symbols, cell=s.cell, scaled_positions=s.scaled_positions, pbc=True)
    atoms.calc = EMT()
    forces.append(atoms.get_forces())
ph.forces = forces
ph.produce_force_constants()
ph.symmetrize_force_constants()
gamma = ph.get_frequencies([0, 0, 0])
x = ph.get_frequencies([0.5, 0.0, 0.5])
print("Gamma (THz):", np.round(gamma, 4), " X (THz):", np.round(x, 3))
assert np.abs(gamma).max() < 1e-3
assert 5.0 < x.max() < 11.0 and x.min() > 3.0  # measured Al: 5.8 (TA) and 9.7 (LA)
