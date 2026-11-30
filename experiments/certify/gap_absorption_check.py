"""Checks for incoming report K (audit; cyclic-gap absorption).

Insertion model: complement cycle B = (b_1..b_m), vertices v_j = b_1+..+b_j
(v_m = 0), host edge v_{j-1} -> v_j with label d = b_j.  Atom ordering
(c_1..c_k), partial sums w.  Cut t in 1..k-1: replace d by
c_1..c_t, d, c_{t+1}..c_k.  New vertices: y+w_1..y+w_t, z+w_t..z+w_{k-1}.

Checks:
 (A) exact count of successful cuts = (g+ + g- - k - 1)_+   (Theorem A)
 (B) W >= k(2|V-X| - (k+1)m)                                 (Theorem B)
 (C) total failure => sum_{j>=t} N_j <= sum_{j<=k+1-t} N_j   (Theorem C)
 (D) equal grid entries => a <= b <= a+m-k                   (Theorem D)
 (S) |V-X| = km - E/2 + sum C(r-1,2)                          (Section 5)
 (P31) the report's fixed-cycle triple counterexample.
"""
import itertools, random
from math import comb


def vertices(seq, p):
    s, out = 0, []
    for x in seq:
        s = (s + x) % p; out.append(s)
    return out


def min_atom_size(A, p, kmax):
    for k in range(1, kmax + 1):
        for S in itertools.combinations(A, k):
            if sum(S) % p == 0:
                return k
    return None


def cut_successes(B, Cord, p, j):
    """number of successful cuts at host edge j (label B[j]) for atom order Cord"""
    m, k = len(B), len(Cord)
    V = vertices(B, p); Vs = set(V)
    y = V[j - 1] if j > 0 else 0  # vertex before edge j (v_0 = 0 = v_m)
    z = (y + B[j]) % p
    w = [0] + vertices(Cord, p)
    cnt = 0
    for t in range(1, k):
        new = [(y + w[i]) % p for i in range(1, t + 1)] + [(z + w[i]) % p for i in range(t, k)]
        if len(set(new)) == len(new) and not (set(new) & Vs):
            cnt += 1
    return cnt


def gaps(B, Cord, p, j):
    """g+ and g- per the report: X = atom cycle vertices rooted at x = 0 position."""
    k = len(Cord)
    V = vertices(B, p); Vs = set(V)
    y = V[j - 1] if j > 0 else 0
    z = (y + B[j]) % p
    w = [0] + vertices(Cord, p)  # w_0..w_k, w_k = 0
    gp = next((i for i in range(1, k + 1) if (y + w[i]) % p in Vs), k)
    gm = next((k - i for i in range(k - 1, -1, -1) if (z + w[i]) % p in Vs), k)
    return gp, gm


def cyc_orders(C):
    """all orders (rotations x orientations) = all permutations, for distinct roots"""
    return list(itertools.permutations(C))


def stats(B, C, p):
    """support |V-X|, energy E, multiplicities, gap counts N_j for a fixed atom cycle."""
    k, m = len(C), len(B)
    X = [0] + vertices(C, p)[:-1]
    V = vertices(B, p)
    r = {}
    for v in V:
        for x in X:
            u = (v - x) % p; r[u] = r.get(u, 0) + 1
    S = len(r); E = sum(c * (c - 1) for c in r.values())
    hi = sum(comb(c - 1, 2) for c in r.values())
    Vs = set(V); N = [0] * (k + 1)
    for u in r:
        marks = [i for i in range(k) if (X[i] + u) % p in Vs]
        if len(marks) == 1:
            N[k] += 1
        else:
            for a, b in zip(marks, marks[1:] + [marks[0] + k]):
                N[b - a] += 1
    return S, E, hi, N, r


def rand_zero_sum(p, n, rng):
    while True:
        A = rng.sample(range(1, p), n - 1); last = (-sum(A)) % p
        if last and last not in A:
            return A + [last]


def simple_order(B, p, rng, tries=2000):
    for _ in range(tries):
        b = B[:]; rng.shuffle(b)
        V = vertices(b, p)
        if len(set(V)) == len(V):
            return b
    return None


def main():
    rng = random.Random(7)
    nA = nB = nC = nD = nS = 0; badA = badB = badC = badD = badS = 0; failures = 0
    for trial in range(3000):
        p = rng.choice([17, 19, 23, 29, 31, 37])
        n = rng.randint(6, min(14, p - 3))
        A = rand_zero_sum(p, n, rng)
        k = min_atom_size(A, p, 5)
        if k is None or k < 2 or k == n:
            continue
        atoms = [S for S in itertools.combinations(A, k) if sum(S) % p == 0]
        C = list(rng.choice(atoms)); B = [x for x in A if x not in C]
        if sum(B) % p:  # cannot happen
            continue
        b = simple_order(B, p, rng)
        if b is None:
            continue
        m = len(b)
        W = 0
        for Cord in cyc_orders(C):
            for j in range(m):
                s = cut_successes(b, Cord, p, j)
                gp, gm = gaps(b, Cord, p, j)
                nA += 1
                if s != max(gp + gm - k - 1, 0):
                    badA += 1
                W += s
        # Theorem B: per fixed atom cycle orientation (k roots each); report sums over roots
        for Cyc in {tuple(c) for c in [C, C[::-1]]}:
            S, E, hi, N, r = stats(b, list(Cyc), p)
            nS += 1
            if S != k * m - E // 2 + hi:
                badS += 1
            Wc = sum(cut_successes(b, Cyc[i:] + Cyc[:i], p, j) for i in range(k) for j in range(m))
            nB += 1
            if Wc < k * (2 * S - (k + 1) * m):
                badB += 1
            if Wc == 0:
                failures += 1
                for t in range(1, k + 1):
                    nC += 1
                    if sum(N[t:k + 1]) > sum(N[1:k + 2 - t]):
                        badC += 1
            # Theorem D
            X = [0] + vertices(list(Cyc), p)[:-1]; V = vertices(b, p)
            cells = {}
            for i in range(k):
                for jj in range(m):
                    cells.setdefault((V[jj] - X[i]) % p, []).append((i, jj))
            for lst in cells.values():
                for (i, jj), (i2, j2) in itertools.permutations(lst, 2):
                    if i == i2 or jj == j2:
                        continue
                    a = (i2 - i) % k; bb = (j2 - jj) % m
                    nD += 1
                    if not (a <= bb <= a + m - k):
                        badD += 1
    print(f"[A] cut-count formula: {nA - badA}/{nA}")
    print(f"[S] support identity: {nS - badS}/{nS}")
    print(f"[B] W >= k(2|V-X|-(k+1)m): {nB - badB}/{nB}")
    print(f"[C] gap inequalities on {failures} total-failure fixed cycles: {nC - badC}/{nC}")
    print(f"[D] collision-distance band: {nD - badD}/{nD}")

    # P31 counterexample
    p = 31
    A = [1, 4, 6, 9, 12, 13, 15, 17, 20, 21, 23, 24, 26, 28, 29]
    C = [12, 21, 29]; B = [1, 13, 6, 23, 17, 26, 9, 20, 4, 15, 24, 28]
    assert sum(A) % p == 0 and sorted(C + B) == sorted(A) and sum(C) % p == 0
    assert min_atom_size(A, p, 3) == 3
    V = vertices(B, p); assert len(set(V)) == 12
    tot = sum(cut_successes(B, list(o), p, j) for o in itertools.permutations(C) for j in range(12))
    totr = sum(cut_successes(B[::-1], list(o), p, j) for o in itertools.permutations(C) for j in range(12))
    print(f"[P31] fixed cycle: {tot} successes over 12*6*2 insertions; reversed cycle: {totr}")
    cyc = [21, 29, 13, 12, 1, 6, 23, 17, 26, 9, 20, 4, 15, 24, 28]
    Vc = vertices(cyc, p)
    print(f"[P31] repaired ordering: multiset ok={sorted(cyc) == sorted(A)}, simple={len(set(Vc)) == 15}")
    S, E, hi, N, r = stats(B, C, p)
    print(f"[P31] stats C=(12,21,29): |V-X|={S}, E={E}, N={N[1:]}, N_k<=N_1: {N[3] <= N[1]}")


if __name__ == "__main__":
    main()
