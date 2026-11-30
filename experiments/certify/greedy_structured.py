"""Greedy + one-round unrestricted repair on structured (non-random) zero-sum sets."""
import random
from unrestricted_repair_check import verts, alts, repair_2sat
from greedy_then_repair import greedy_order

def sym_interval(p, n):            # {±1,...,±n/2}
    h = n // 2; return [x % p for k in range(1, h + 1) for x in (k, -k)]

def interval_fix(p, n):            # {1..n-1} plus a balancing element
    A = list(range(1, n)); last = (-sum(A)) % p
    if last == 0 or last in A: return None
    return A + [last]

def two_intervals(p, n):           # {1..n/2} ∪ (-{1..n/2}·3) : two dilated pieces
    h = n // 2; A = sorted(set([k % p for k in range(1, h + 1)] + [(-3 * k) % p for k in range(1, h + 1)]))
    s = (-sum(A)) % p
    if s and s not in A: A.append(s)
    return A if sum(A) % p == 0 and 0 not in A else None

def bohr(p, n, rng):               # elements x with x*r mod p in a short window (big Fourier coeff)
    r = rng.randrange(2, p - 1); W = [x for x in range(1, p) if (x * r) % p < n // 2 or (x * r) % p > p - n // 2]
    A = W[:n]; s = (-sum(A)) % p
    if s and s not in A: A = A[:-1] + [s] if (sum(A[:-1]) + s) % p == 0 else A
    return A if sum(A) % p == 0 and len(set(A)) == len(A) and 0 not in A else None

rng = random.Random(3)
for p in (1009, 5003):
    for frac in (0.1, 0.3, 0.5, 0.7):
        n = int(frac * p)
        for name, A in (("sym_interval", sym_interval(p, n)), ("interval+fix", interval_fix(p, n)),
                        ("two_intervals", two_intervals(p, n)), ("bohr", bohr(p, n, rng))):
            if A is None: print(f"p={p} c={frac} {name}: construction failed"); continue
            T = 20 if p < 2000 else 6; ok = coll = 0
            for _ in range(T):
                a = greedy_order(A, p, rng); v = verts(a, p); w = alts(v, p)
                coll += len(a) - len(set(v)); ok += repair_2sat(v, w)
            print(f"p={p} c={frac} {name} |A|={len(A)}: greedy+repair {ok}/{T}, mean collisions {coll/T:.1f}", flush=True)
