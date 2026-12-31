#!/usr/bin/env python3
"""Spontaneous emission: excited population exp(-gamma t).

Runs a real calculation and compares it with a known value; exit 1 otherwise.
"""

import numpy as np
import qutip as qt

gamma, t = 0.5, np.linspace(0, 6, 61)
sm = qt.destroy(2)
res = qt.mesolve(0 * sm.dag() * sm, qt.basis(2, 1), t, [np.sqrt(gamma) * sm], e_ops=[sm.dag() * sm])
err = np.abs(np.asarray(res.expect[0]) - np.exp(-gamma * t)).max()
print(f"max error={err:.2e}")
assert err < 1e-5
