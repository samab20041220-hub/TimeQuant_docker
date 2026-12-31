#!/usr/bin/env python3
"""A clean N-channel wire has transmission equal to its number of open modes.

Runs a real calculation and compares it with a known value; exit 1 otherwise.
"""

import kwant

lat = kwant.lattice.square(norbs=1)
width, t = 5, 1.0
syst = kwant.Builder()
syst[(lat(x, y) for x in range(8) for y in range(width))] = 4 * t
syst[lat.neighbors()] = -t
lead = kwant.Builder(kwant.TranslationalSymmetry((-1, 0)))
lead[(lat(0, y) for y in range(width))] = 4 * t
lead[lat.neighbors()] = -t
syst.attach_lead(lead)
syst.attach_lead(lead.reversed())
fsyst = syst.finalized()
for energy, modes in ((0.5, 1), (1.5, 2), (2.8, 3)):
    g = kwant.smatrix(fsyst, energy).transmission(1, 0)
    print(f"E={energy}: T={g:.6f} (expected {modes})")
    assert abs(g - modes) < 1e-8
