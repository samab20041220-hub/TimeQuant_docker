#!/usr/bin/env python3
"""MACE-MP-0 small: energy per atom of diamond Si (about -5.37 eV).

Runs a real calculation and compares it with a known value; exit 1 otherwise.
"""

from ase.build import bulk
from mace.calculators import mace_mp

atoms = bulk("Si", "diamond", a=5.43)
atoms.calc = mace_mp(model="small", device="cpu", default_dtype="float64")
e = atoms.get_potential_energy() / len(atoms)
print(f"E={e:.4f} eV/atom")
assert -5.45 < e < -5.30
