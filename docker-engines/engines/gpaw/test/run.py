#!/usr/bin/env python3
"""PBE atomisation of H2: bond energy about 4.5 eV.

Runs a real calculation and compares it with a known value; exit 1 otherwise.
"""

from ase import Atoms
from gpaw import GPAW, PW


def energy(atoms, **kw):
    atoms.center(vacuum=3.0)
    atoms.calc = GPAW(mode=PW(350), xc="PBE", txt=None, **kw)
    return atoms.get_potential_energy()


h2 = energy(Atoms("H2", positions=[(0, 0, 0), (0, 0, 0.75)]))
h = energy(Atoms("H", magmoms=[1]), hund=True)
bond = 2 * h - h2
print(f"H2 binding={bond:.3f} eV")
assert 4.3 < bond < 4.8
