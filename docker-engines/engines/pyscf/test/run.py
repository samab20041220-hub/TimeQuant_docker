#!/usr/bin/env python3
"""RHF/STO-3G energy of H2 at 1.4 bohr (Szabo & Ostlund: -1.11671 Ha).

Runs a real calculation and compares it with a known value; exit 1 otherwise.
"""

from pyscf import gto, scf

mol = gto.M(atom="H 0 0 0; H 0 0 1.4", unit="bohr", basis="sto-3g", verbose=0)
e = scf.RHF(mol).kernel()
print(f"E={e:.6f} Ha")
assert abs(e - (-1.116714)) < 1e-5
