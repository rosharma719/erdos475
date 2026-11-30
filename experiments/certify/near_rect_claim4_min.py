#!/usr/bin/env python3
"""Search for smallest counterexamples to the low-energy claim (E(X,V) < km => single-edge insertion)
with k=2, exhaustively over primes p<=13 and simple B orderings (up to rotation)."""
import itertools
from near_rect_verify import verts, simple, min_atoms, energy, edges, edge_absorbs
for p in (7, 11, 13):
    found = 0
    for c in range(1, (p + 1) // 2):
        C = [c, p - c]
        rest = [x for x in range(1, p) if x not in C]
        for m in range(2, 8):
            for Bset in itertools.combinations(rest, m):
                if sum(Bset) % p: continue
                if min_atoms(list(Bset) + C, p)[0] != 2: continue
                for perm in itertools.permutations(Bset[1:]):
                    Bord = [Bset[0]] + list(perm)
                    if not simple(Bord, p): continue
                    V = verts(Bord, p); Vs = set(V)
                    E = energy(verts(C, p), V, p)
                    if E >= 2 * m: continue
                    orders = [C, C[::-1]]
                    if any(edge_absorbs(p, C, Bord, e, y, z, Vs, orders) for (e, y, z, d) in edges(Bord, p)):
                        continue
                    found += 1
                    if found <= 3:
                        print(f"p={p} C={C} B-order={Bord} V={V} E={E} km={2*m}")
    print(f"p={p}: k=2 counterexamples (B orders up to rotation) = {found}")
