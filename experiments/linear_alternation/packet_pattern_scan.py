"""Scan boundary cubic packets c_M (report S) for markers with structured values across m.
Shapes are indexed relative to both ends (0 = x_1 = t, -1 = x_m)."""
import sympy as sp
from alternation_packet_check import run
shapes = {"t^3": (0, 0, 0), "t^2 x2": (0, 0, 1), "t x2 x3": (0, 1, 2), "t^2 xm": (0, 0, -1), "t xm^2": (0, -1, -1),
          "xm^3": (-1, -1, -1), "t x2 xm": (0, 1, -1), "x2^3": (1, 1, 1), "x2 x3 x4": (1, 2, 3), "xm-1 xm^2": (-2, -1, -1)}
rows = {k: [] for k in shapes}
for m in range(5, 10):
    vals, _ = run(m)
    for k, sh in shapes.items():
        c = tuple(sorted(i % m for i in sh))
        v = vals[c]
        rows[k].append((m, v, sp.factorint(abs(v)) if v else {}))
for k, r in rows.items():
    print(k)
    for m, v, f in r:
        print(f"   m={m}: {v}  = {'-' if v < 0 else ''}{' * '.join(f'{p}^{e}' for p, e in f.items()) or v}")
