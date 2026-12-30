#!/usr/bin/env python3
"""A two-band tight-binding model: WannierBerri DOS integrates to the number of bands.

Runs a real calculation and compares it with a known value; exit 1 otherwise.
"""

import os
import tempfile

os.chdir(tempfile.mkdtemp())  # wannierberri writes its log in the working directory

import numpy as np
import wannierberri as wberri
from wannierberri import calculators as calc

system = wberri.system.SystemRandom(num_wann=2, nRvec=4, real_lattice=np.eye(3), berry=False, silent=True)
grid = wberri.Grid(system, NK=8, NKFFT=4)
efermi = np.linspace(-100, 100, 3)
res = wberri.run(system, grid=grid, calculators={"n": calc.static.CumDOS(Efermi=efermi)},
                 print_Kpoints=False, adpt_num_iter=0, suffix="test")
n = res.results["n"].data
print("cumulative DOS:", n)
assert abs(n[0]) < 1e-8 and abs(n[-1] - 2) < 1e-8
