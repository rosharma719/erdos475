#!/usr/bin/env python3
"""Verify swap/absorption claims (Erdos #475 report). Exact integer arithmetic mod p.

Conventions: positions in the report are 1-indexed; internally 0-indexed.
V(b) = (0, b1, b1+b2, ..., b1+...+b_{m-1}) mod p (full sum excluded; full sum is 0).
Simple: entries of V pairwise distinct.
Local absorption by C={c,-c}: some cyclic edge v_i -> v_{i+1} and t in C with
  v_i+t, v_{i+1}+t not in V.
Arbitrary pair of cuts: ordered pair (i,j), i!=j, closed arc v_i..v_j (forward,
  cyclic), t in C: valid iff (arc + t) disjoint from V.
"""
import itertools
import random
import sys
from collections import deque

OUT = []


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def verts(b, p):
    v, s = [], 0
    for x in b[:-1]:
        v.append(s)
        s = (s + x) % p
    v.append(s)
    return v


def is_valid_ordering(b, p):
    return sum(b) % p == 0 and len(set(x % p for x in b)) == len(b) and all(x % p for x in b)


def simple(b, p):
    v = verts(b, p)
    return len(set(v)) == len(v)


def absorb_witnesses(b, p, C):
    v = verts(b, p)
    S, m = set(v), len(v)
    return [(i, t) for i in range(m) for t in C
            if (v[i] + t) % p not in S and (v[(i + 1) % m] + t) % p not in S]


def absorbable(b, p, C):
    return bool(absorb_witnesses(b, p, C))


def insert(b, i, t, p):
    """insert t before label b[i] (edge v_i->v_{i+1}) and -t after it."""
    return list(b[:i]) + [t % p, b[i], (-t) % p] + list(b[i + 1:])


def cut_pairs(b, p, C):
    v = verts(b, p)
    S, m = set(v), len(v)
    good, total = [], 0
    for i in range(m):
        for j in range(m):
            if i == j:
                continue
            arc = [v[(i + r) % m] for r in range(((j - i) % m) + 1)]
            for t in C:
                total += 1
                if all((x + t) % p not in S for x in arc):
                    good.append((i, j, t))
    return good, m * (m - 1)


def swap(b, i, j):
    b = list(b)
    b[i], b[j] = b[j], b[i]
    return b


def simple_swaps(b, p):
    m = len(b)
    return [(i, j) for i in range(m) for j in range(i + 1, m) if simple(swap(b, i, j), p)]


def bfs_dist(b, p, C, maxd=None):
    """min #transpositions (all intermediates simple) to reach an absorbable ordering."""
    start = tuple(b)
    if absorbable(b, p, C):
        return 0, [start]
    par = {start: None}
    dq = deque([(start, 0)])
    m = len(b)
    while dq:
        cur, d = dq.popleft()
        if maxd is not None and d >= maxd:
            continue
        for i in range(m):
            for j in range(i + 1, m):
                nb = list(cur)
                nb[i], nb[j] = nb[j], nb[i]
                nt = tuple(nb)
                if nt in par or not simple(nb, p):
                    continue
                par[nt] = cur
                if absorbable(nb, p, C):
                    path = [nt]
                    while par[path[-1]] is not None:
                        path.append(par[path[-1]])
                    return d + 1, path[::-1]
                dq.append((nt, d + 1))
    return None, len(par)


RESULTS = {}


def check(name, cond):
    log(("  [ok] " if cond else "  [FAIL] ") + name)
    RESULTS.setdefault(CUR[0], []).append(bool(cond))
    return cond


CUR = [None]


def claim1():
    CUR[0] = 1
    p, C = 11, (5, 6)
    b = [10, 7, 9, 4, 1, 3, 2, 8]
    log("== Claim 1: p=11, C={5,6}, b=", b)
    check("valid ordering of F_11^x \\ C", is_valid_ordering(b, p) and set(b) | set(C) == set(range(1, p)))
    check("simple", simple(b, p))
    log("  V =", verts(b, p))
    check("V == (0,10,6,4,8,9,1,3)", verts(b, p) == [0, 10, 6, 4, 8, 9, 1, 3])
    check("not absorbable", not absorbable(b, p, C))
    ss = simple_swaps(b, p)
    log("  simple-preserving transpositions (1-idx):", [(i + 1, j + 1) for i, j in ss])
    check("exactly 6 of 28 keep simple", len(ss) == 6 and len(b) * (len(b) - 1) // 2 == 28)
    check("none of them absorbable", not any(absorbable(swap(b, i, j), p, C) for i, j in ss))
    b1 = swap(b, 0, 1)
    b2 = swap(b1, 0, 7)
    log("  after (1,2):", b1, "simple", simple(b1, p), "; after (1,8):", b2, "simple", simple(b2, p))
    check("intermediates simple", simple(b1, p) and simple(b2, p))
    w = absorb_witnesses(b2, p, C)
    log("  absorb witnesses (edge index 0-idx, t):", w)
    check("final absorbable", bool(w))
    fin = [6, 8, 5, 10, 9, 4, 1, 3, 2, 7]
    produced = [insert(b2, i, t, p) for i, t in w]
    check("(6,8,5,10,9,4,1,3,2,7) arises from an insertion", fin in produced)
    check("final valid ordering of F_11^x and simple", is_valid_ordering(fin, p) and set(fin) == set(range(1, p)) and simple(fin, p))
    log("  final V =", verts(fin, p))
    check("final V == (0,6,3,8,7,5,9,10,2,4)", verts(fin, p) == [0, 6, 3, 8, 7, 5, 9, 10, 2, 4])
    d, path = bfs_dist(b, p, C)
    log("  BFS minimal transposition distance (simple intermediates) =", d, "; path:", [list(x) for x in path])


def claim2():
    CUR[0] = 2
    p, C = 17, (8, 9)
    b = [15, 12, 4, 10, 13, 2, 6, 14, 11, 16, 3, 5, 7, 1]
    log("== Claim 2: p=17, C={8,9}, b=", b)
    check("valid ordering of F_17^x \\ C", is_valid_ordering(b, p) and set(b) | set(C) == set(range(1, p)))
    check("simple", simple(b, p))
    check("not absorbable", not absorbable(b, p, C))
    ss = simple_swaps(b, p)
    log("  simple-preserving transpositions (1-idx):", [(i + 1, j + 1) for i, j in ss])
    check("only (1,2) and (11,12)", ss == [(0, 1), (10, 11)])
    d, path = bfs_dist(b, p, C)
    log("  BFS distance =", d, "; a shortest path:", [list(x) for x in path])
    check("BFS distance == 3", d == 3)
    cur, ok = list(b), True
    for (i, j) in [(1, 2), (5, 7), (4, 5)]:
        cur = swap(cur, i - 1, j - 1)
        ok &= simple(cur, p)
        log("   after", (i, j), cur, "simple", simple(cur, p), "absorbable", absorbable(cur, p, C))
    check("sequence (1,2),(5,7),(4,5): intermediates simple", ok)
    w = absorb_witnesses(cur, p, C)
    check("end absorbable", bool(w))
    fin = [12, 15, 4, 6, 10, 9, 2, 8, 13, 14, 11, 16, 3, 5, 7, 1]
    check("stated final arises from an insertion", fin in [insert(cur, i, t, p) for i, t in w])
    check("stated final valid ordering of F_17^x & simple",
          is_valid_ordering(fin, p) and set(fin) == set(range(1, p)) and simple(fin, p))
    log("  final V =", verts(fin, p))


def claim3():
    CUR[0] = 3
    p, C = 13, (6, 7)
    b = [9, 8, 12, 11, 1, 3, 2, 4, 10, 5]
    log("== Claim 3: p=13, C={6,7}, b=", b)
    check("valid ordering of F_13^x \\ C", is_valid_ordering(b, p) and set(b) | set(C) == set(range(1, p)))
    check("simple", simple(b, p))
    log("  V =", verts(b, p))
    check("not absorbable", not absorbable(b, p, C))
    good, npairs = cut_pairs(b, p, C)
    log("  arbitrary-cut: ordered pairs =", npairs, "; successful (i,j,t) =", good)
    check("all 90 ordered pairs fail (both signs)", npairs == 90 and not good)
    ss = simple_swaps(b, p)
    log("  simple-preserving transpositions:", ss)
    check("no transposition keeps it simple", not ss)
    r = b[:4] + b[4:8][::-1] + b[8:]
    log("  reversal of positions 5..8:", r, "simple", simple(r, p), "V", verts(r, p),
        "witnesses", absorb_witnesses(r, p, C))
    check("block reversal 5..8 simple and absorbable", simple(r, p) and absorbable(r, p, C))


def claim4():
    CUR[0] = 4
    p = 17
    b = [12, 16, 4, 15, 10, 2, 1, 11, 7, 6, 3, 5, 14, 13]
    missing = sorted(set(range(1, p)) - set(b))
    log("== Claim 4: p=17, b=", b, "; missing from F_17^x:", missing)
    check("missing is an inverse pair", len(missing) == 2 and sum(missing) % p == 0)
    C = tuple(missing)
    check("valid ordering, simple", is_valid_ordering(b, p) and simple(b, p))
    log("  absorbable(b) =", absorbable(b, p, C))
    ss = simple_swaps(b, p)
    log("  simple-preserving transpositions (1-idx):", [(i + 1, j + 1) for i, j in ss])
    check("exactly 1 transposition keeps simple", len(ss) == 1)
    check("and it is not absorbable", all(not absorbable(swap(b, i, j), p, C) for i, j in ss))
    m = len(b)
    hits = []
    for L in range(2, 13):
        for s in range(m):
            idx = [(s + r) % m for r in range(L)]
            nb = list(b)
            vals = [b[k] for k in idx][::-1]
            for k, x in zip(idx, vals):
                nb[k] = x
            if simple(nb, p):
                hits.append((s + 1, L))
    log("  cyclic block reversals (start 1-idx, len 2..12) keeping simple:", hits)
    check("no proper cyclic block reversal keeps it simple", not hits)
    d, path = bfs_dist(b, p, C, maxd=4)
    log("  (extra) BFS distance to absorbable, depth<=4:", d if d is not None else "none within 4 (states=%s)" % path)


# ---------------- Claim 5 -----------------
def D(S, t, p):
    S = set(S)
    return sum(1 for s in S if (s + t) % p in S)


def energy(X, V, p):
    return sum(D(X, t, p) * D(V, t, p) for t in range(1, p))


def local_absorb_general(corder, V, p):
    """Return list of witnesses (rot r, cut j, edge i) for local absorption."""
    k, m = len(corder), len(V)
    S = set(V)
    wits = []
    for r in range(k):
        c = corder[r:] + corder[:r]
        w = verts(c, p)  # w_0..w_{k-1}
        for i in range(m):
            y, z = V[i], V[(i + 1) % m]
            for j in range(1, k):
                new = [(y + w[a]) % p for a in range(1, j + 1)] + [(z + w[a]) % p for a in range(j, k)]
                if all(x not in S for x in new):
                    wits.append((r, j, i, len(set(new)) == len(new)))
    return wits


def min_zero_sum_size(A, p):
    A = list(A)
    for s in range(1, len(A) + 1):
        for comb in itertools.combinations(A, s):
            if sum(comb) % p == 0:
                return s
    return None


def rand_zero_sum(p, k, avoid, rng):
    pool = [x for x in range(1, p) if x not in avoid]
    for _ in range(2000):
        if len(pool) < k:
            return None
        S = rng.sample(pool, k - 1)
        last = (-sum(S)) % p
        if last and last not in S and last not in avoid:
            return S + [last]
    return None


def claim5(ntrials=60000, seed=475):
    CUR[0] = 5
    rng = random.Random(seed)
    log("== Claim 5: low-energy local absorption theorem, random instances, seed", seed)
    stats = {}
    counterex = []
    proof_fail = []
    ntargeted = 150000  # extra trials aimed at k in {4,5} (rare otherwise)
    for trial in range(ntrials + ntargeted):
        p = rng.choice([13, 17, 19, 23, 29, 31])
        k = rng.choice([2, 3, 3, 4, 4, 5, 5])
        if k >= 4:
            p = rng.choice([23, 29, 31])
        if trial >= ntrials:
            p, k = rng.choice([29, 31]), rng.choice([4, 5])
        m = rng.randint(3, min(12, p - 1 - k)) if k == 2 else rng.randint(3, 6 if k == 3 else 5)
        if trial >= ntrials:
            m = rng.choice([k, k + 1, k + 2])  # B zero-sum => need m >= k
        if k == 2:
            c = rng.randint(1, p - 1)
            C = [c, (-c) % p]
        else:
            C = rand_zero_sum(p, k, set(), rng)
            if C is None:
                continue
        B = rand_zero_sum(p, m, set(C), rng)
        if B is None:
            continue
        A = C + B
        if min_zero_sum_size(A, p) != k:
            continue
        # a simple ordering of B
        bord = None
        for _ in range(300):
            rng.shuffle(B)
            if simple(B, p):
                bord = list(B)
                break
        if bord is None:
            continue
        cord = list(C)
        rng.shuffle(cord)
        X, V = verts(cord, p), verts(bord, p)
        assert len(set(X)) == k  # C minimal => simple
        E = energy(X, V, p)
        # proof identity: sum_{x in X, y in V} g_x(y) == E
        Vs = set(V)
        g = {(x, y): len({(xx - x + y) % p for xx in X} & Vs) - 1 for x in X for y in V}
        ident = sum(g.values()) == E
        wits = local_absorb_general(cord, V, p)
        # per (root, edge): failure => g_x(y)+g_x(z) >= 1
        fail_ok = True
        okset = {(r, i) for r, j, i, _ in wits}
        nfail = 0
        for r in range(k):
            x = X[r]
            for i in range(m):
                if (r, i) not in okset:
                    nfail += 1
                    if g[(x, V[i])] + g[(x, V[(i + 1) % m])] < 1:
                        fail_ok = False
        # counting bound: nfail <= sum over edges (g(y)+g(z)) = 2E
        bound_ok = nfail <= 2 * E
        internal_ok = all(d for *_, d in wits)
        key = (k, "E<km/2" if 2 * E < k * m else "E>=km/2")
        st = stats.setdefault(key, [0, 0])
        st[0] += 1
        st[1] += bool(wits)
        if not (ident and fail_ok and bound_ok and internal_ok):
            proof_fail.append((p, cord, bord, E, ident, fail_ok, bound_ok, internal_ok))
        if 2 * E < k * m and not wits:
            counterex.append((p, cord, bord, E))
    for key in sorted(stats):
        log("  k=%d %-8s instances=%5d  locally absorbable=%5d" % (key[0], key[1], *stats[key]))
    log("  proof sanity failures (identity sum g = E; fail=>g(y)+g(z)>=1; #fail<=2E; new vertices distinct):",
        len(proof_fail), proof_fail[:3])
    log("  counterexamples to theorem (E<km/2, not absorbable):", len(counterex), counterex[:3])
    check("identity & per-edge proof step hold in all instances", not proof_fail)
    check("no counterexample with E<km/2", not counterex)
    check("hypothesis E<km/2 exercised for each k in 2..4 (k=5 attempted; see counts)",
          any(k2 == 2 and h == "E<km/2" and v[0] for (k2, h), v in stats.items())
          and all(any(k2 == kk and h == "E<km/2" and v[0] for (k2, h), v in stats.items()) for kk in (3, 4)))


def main():
    claim1()
    claim2()
    claim3()
    claim4()
    claim5()
    log("== SUMMARY")
    for c in sorted(RESULTS):
        log("  Claim %d: %s (%d/%d checks)" % (c, "PASS" if all(RESULTS[c]) else "FAIL", sum(RESULTS[c]), len(RESULTS[c])))
    with open(__file__.replace(".py", ".log"), "w") as f:
        f.write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main()
