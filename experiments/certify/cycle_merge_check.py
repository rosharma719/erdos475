"""Report AE: (Thm 1) cross-energy cycle merging lower bound; (Thm 2) the p = 13 QR/QNR obstruction."""
import random, itertools
from collections import Counter
def simple_cycle(A, p, rng, tries=3000):
    for _ in range(tries):
        a = rng.sample(A, len(A)); s = 0; V = []
        for x in a: V.append(s); s = (s + x) % p
        if len(set(V)) == len(A): return a, V
    return None
def is_simple(word, p):
    s = 0; seen = set()
    for x in word:
        s = (s + x) % p
        if s in seen: return False
        seen.add(s)
    return s == 0
rng = random.Random(2); tested = viol = 0
for _ in range(6000):
    p = rng.choice([17, 19, 23, 29, 31, 37, 41, 53, 101, 251])
    b = rng.randint(3, 7); c = rng.randint(3, 7)
    if b + c > p - 2: continue
    pool = rng.sample(range(1, p), b + c)
    B = pool[:b - 1]; lb = (-sum(B)) % p
    C = pool[b - 1:b + c - 2]; lc = (-sum(C)) % p
    if lb in pool[:b + c - 2] or lc in pool[:b + c - 2] or lb == lc or 0 in (lb, lc): continue
    B.append(lb); C.append(lc)
    rb = simple_cycle(B, p, rng); rc = simple_cycle(C, p, rng)
    if not rb or not rc: continue
    (bw, U), (cw, V) = rb, rc
    rU = Counter((y - x) % p for x in U for y in U if x != y); rV = Counter((y - x) % p for x in V for y in V if x != y)
    E = sum(rU[d] * rV[d] for d in rU); F = sum(rU[x] for x in C) + sum(rV[x] for x in B)
    succ = 0
    for i in range(b):
        Bw = bw[i:] + bw[:i]              # path from U[i] around back to U[i]; last label enters U[i]
        for j in range(c):
            Cw = cw[j:] + cw[:j]          # first label leaves V[j]
            word = Bw[:-1] + [Cw[0], Bw[-1]] + Cw[1:]   # swap x = Bw[-1] and y = Cw[0]
            succ += is_simple(word, p)
    tested += 1
    if succ < b * c - E - F: viol += 1
print(f"[Thm1] successful single-swap merges >= bc - E - F: violations {viol}/{tested}")
# Thm 2 verifier (report's code)
p = 13; B = (1, 3, 4, 9, 10, 12); C = (2, 5, 6, 7, 8, 11)
def cycles(A):
    for tail in itertools.permutations(A[1:]):
        word = (A[0],) + tail; s = 0; vs = []
        for x in word: vs.append(s); s = (s + x) % p
        if s == 0 and len(set(vs)) == len(A): yield vs
UB = list(cycles(B)); VC = list(cycles(C)); checked = unique = 0; allfail = True
for U in UB:
    for V in VC:
        for i, u in enumerate(U):
            for j, v in enumerate(V):
                checked += 1; t = (u - v) % p; W = {(x + t) % p for x in V}
                if len(set(U) & W) != 1: continue
                unique += 1; occ = set(U) | W
                z1 = (U[i - 1] + V[(j + 1) % len(V)] - v) % p; z2 = (U[(i + 1) % len(U)] + V[j - 1] - v) % p
                allfail &= (z1 in occ) and (z2 in occ)
print(f"[Thm2] cycles {len(UB)},{len(VC)}; configurations {checked}; unique-common-vertex {unique}; all boundary swaps fail: {allfail}")
print(f"[Thm2] witness (1,2,3,4,5,6,10,7,12,11,8,9) simple: {is_simple([1,2,3,4,5,6,10,7,12,11,8,9], 13)}")
