#!/usr/bin/env python3
"""EMT equation of state of fcc Cu (a0 = 3.59 A, B0 = 134 GPa for EMT).

Runs a real calculation and compares it with a known value; exit 1 otherwise.
"""

import numpy as np
from ase.build import bulk
from ase.calculators.emt import EMT
from ase.eos import EquationOfState
from ase.units import kJ

volumes, energies = [], []
for s in np.linspace(0.96, 1.04, 7):
    atoms = bulk("Cu", "fcc", a=3.6 * s)
    atoms.calc = EMT()
    volumes.append(atoms.get_volume())
    energies.append(atoms.get_potential_energy())
v0, _, b = EquationOfState(volumes, energies, eos="birchmurnaghan").fit()
a0, b0 = (4 * v0) ** (1 / 3), b / kJ * 1.0e24
print(f"a0={a0:.4f} A  B0={b0:.1f} GPa")
assert abs(a0 - 3.589) < 0.01 and abs(b0 - 134) < 5
