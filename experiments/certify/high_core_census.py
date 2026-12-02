"""Snapshot 2026-12-02: how often do the reduced hard cases (zero-sum, every incidence class a singleton,
connected atom hypergraph) have high core |H| <= 4, or |H| = 5 with H an atom (the cases the snapshot covers)?"""
import itertools, sys
from collections import Counter
import numpy as np

def analyse(A, p):
    n = len(A); N = 1 << n
    sums = np.zeros(N, dtype=np.int64)
    for i in range(n):
        sums[1 << i:1 << (i + 1)] = (sums[:1 << i] + A[i]) % p
    zs = [m for m in np.nonzero(sums == 0)[0].tolist() if m]
    zs.sort(key=lambda m: bin(m).count("1"))
    atoms = []
    for m in zs:
        if not any((a & m) == a for a in atoms): atoms.append(m)
    deg = [sum(1 for a in atoms if a >> i & 1) for i in range(n)]
    # incidence classes: identical membership over all zero-sum masks (equivalently atom signatures)
    sig = [tuple(a >> i & 1 for a in atoms) for i in range(n)]
    singleton = len(set(sig)) == n
    # connectivity of atom hypergraph
    parent = list(range(n))
    def f(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for a in atoms:
        idx = [i for i in range(n) if a >> i & 1]
        for j in idx[1:]: parent[f(j)] = f(idx[0])
    connected = len({f(i) for i in range(n)}) == 1
    H = [i for i in range(n) if deg[i] >= 3]
    Hmask = sum(1 << i for i in H)
    H_is_atom = Hmask in atoms
    return singleton, connected, len(H), H_is_atom, len(atoms)

for p, nmax in ((11, 10), (13, 12), (17, 11)):
    c = Counter(); hard = 0
    for n in range(3, nmax + 1):
        for c_ in itertools.combinations(range(1, p), n - 1):
            last = (-sum(c_)) % p
            if last == 0 or last in c_ or last < c_[-1]: continue   # canonical: last element largest
            A = list(c_) + [last]
            s, con, h, hat, na = analyse(A, p)
            if not (s and con): continue
            hard += 1
            if h <= 4: c["|H|<=4"] += 1
            elif h == 5 and hat: c["|H|=5 atom"] += 1
            else: c[f"|H|={h}"] += 1
    covered = c["|H|<=4"] + c["|H|=5 atom"]
    print(f"[census] p={p}, |A|<={nmax}: connected singleton-incidence zero-sum sets {hard}; covered (|H|<=4 or H a 5-atom) {covered}; "
          f"uncovered by |H|: {dict(sorted((k, v) for k, v in c.items() if k not in ('|H|<=4', '|H|=5 atom')))}", flush=True)
