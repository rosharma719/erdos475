"""Report S: boundary certificates via alternation at an integer point.

c_M = Alt(M * B_m)(a) / Delta(a) at a_i = 2i - m - 1, for cubic monomials M.
cont(B_m) = gcd_M c_M ; cont(T_m) = gcd_{M : x_1 | M} c_M  (t = x_1).
Exact integers via numpy modular arithmetic over many 31-bit primes + CRT.
Also: Alt(Delta(S)) for small m, and dim (R_m)_3.
"""
import sys, itertools, math
import numpy as np
from math import gcd
from functools import reduce

PRIMES = [2147483647, 2147483629, 2147483587, 2147483579, 2147483563, 2147483549, 2147483543,
          2147483497, 2147483489, 2147483477, 2147483423, 2147483399, 2147483353, 2147483323,
          2147483269, 2147483249, 2147483237, 2147483179, 2147483171, 2147483137, 2147483123,
          2147483077, 2147483069, 2147483059, 2147483053, 2147483033, 2147483029, 2147482951,
          2147482949, 2147482943, 2147482937, 2147482921, 2147482877, 2147482873, 2147482867,
          2147482859, 2147482819, 2147482817, 2147482811, 2147482801]


def perms_with_sign(m):
    P = np.array(list(itertools.permutations(range(m))), dtype=np.int8)
    inv = np.zeros(len(P), dtype=np.int64)
    for i in range(m):
        for j in range(i + 1, m):
            inv += (P[:, i] > P[:, j])
    return P, np.where(inv % 2 == 0, 1, -1).astype(np.int64)


def mulmod(a, b, q):
    # a, b int64 arrays < q < 2^31 ; product < 2^62 fits
    return (a * b) % q


def run(m, markers_limit=None, which="all"):
    a = np.array([2 * i - m - 1 for i in range(1, m + 1)], dtype=np.int64)
    P, sgn = perms_with_sign(m)
    X = a[P.astype(np.int64)]                       # rows: x values (labels) under permutation
    S = np.zeros((len(P), m), dtype=np.int64)       # vertices S_0..S_{m-1}
    for j in range(1, m):
        S[:, j] = S[:, j - 1] + X[:, j - 1]
    chords = [(i, j) for i in range(m) for j in range(i + 1, m) if (j - i) % m not in (1, m - 1)]
    t = X[:, 0]
    cubics = list(itertools.combinations_with_replacement(range(m), 3))
    if which == "T": cubics = [c for c in cubics if 0 in c]
    if markers_limit: cubics = cubics[:markers_limit]
    Delta = 1
    for i in range(m):
        for j in range(i + 1, m):
            Delta *= int(a[j] - a[i])
    # bound for CRT
    logB = sum(math.log(max(1, int(np.max(np.abs(S[:, j] - S[:, i]))))) for i, j in chords)
    logB += (m - 2) * math.log(4 * m * m) + 3 * math.log(m + 1) + math.log(len(P))
    need = int((logB - math.log(abs(Delta))) / math.log(2 ** 30)) + 3
    primes = PRIMES[:need]
    assert need <= len(PRIMES), need
    residues = {c: [] for c in cubics}
    for q in primes:
        Bv = np.ones(len(P), dtype=np.int64)
        for i, j in chords:
            Bv = mulmod(Bv, (S[:, j] - S[:, i]) % q, q)
        # (H(t) - H(0))/t with H(Z) = prod_{j=2}^{m-1} (S_j - Z): divided difference, computed exactly via
        # sum_{k} t^{k-1} * coeff_k  -> evaluate as  sum over k>=1 of e-terms; use recursion:
        # D(Z) = (H(Z)-H(0))/Z ; H_{j+1}(Z) = H_j(Z)(S - Z) => D_{j+1} = D_j*(S - t) - H_j(0)
        D = np.zeros(len(P), dtype=np.int64); H0 = np.ones(len(P), dtype=np.int64)
        for j in range(2, m):
            Sj = S[:, j] % q
            D = (mulmod(D, (Sj - t) % q, q) - H0) % q
            H0 = mulmod(H0, Sj, q)
        Bv = mulmod(Bv, D, q)
        Bv = (Bv * (sgn % q)) % q
        Xq = X % q
        dinv = pow(Delta % q, q - 2, q)
        for c in cubics:
            Mv = np.ones(len(P), dtype=np.int64)
            for v in c: Mv = mulmod(Mv, Xq[:, v], q)
            tot = int(np.sum(mulmod(Mv, Bv, q) % q) % q)   # sum may overflow? each < 2^31, n < 4e7 -> < 2^57 ok
            residues[c].append(tot * dinv % q)
    # CRT
    M = 1
    for q in primes: M *= q
    vals = {}
    for c, rs in residues.items():
        x = 0
        for q, r in zip(primes, rs):
            Mi = M // q; x = (x + r * Mi * pow(Mi, q - 2, q)) % M
        if x > M // 2: x -= M
        vals[c] = x
    return vals, len(primes)


def content_report(m, limit=None):
    vals, k = run(m, limit)
    gB = reduce(gcd, [abs(v) for v in vals.values()], 0)
    gT = reduce(gcd, [abs(v) for c, v in vals.items() if 0 in c], 0)
    nz = sum(1 for v in vals.values() if v)
    print(f"[alt] m={m} (chord rank {m+1}): {len(vals)} cubic markers ({nz} nonzero), primes used {k}: "
          f"gcd (cont B_m) = {gB}, gcd over x1|M (cont T_m) = {gT}", flush=True)
    return vals


def alt_disc(m):
    a = [2 * i - m - 1 for i in range(1, m + 1)]
    tot = 0
    for perm in itertools.permutations(range(m)):
        inv = sum(1 for i in range(m) for j in range(i + 1, m) if perm[i] > perm[j])
        x = [a[p] for p in perm]; S = [0]
        for v in x[:-1]: S.append(S[-1] + v)
        d = 1
        for i in range(m):
            for j in range(i + 1, m): d *= S[j] - S[i]
        tot += (-1) ** inv * d
    return tot


def dim3(m):
    poly = [1]
    for j in range(1, m + 1):
        new = [0] * (len(poly) + j - 1)
        for d, c in enumerate(poly):
            for e in range(j): new[d + e] += c
        poly = new
    return poly[3]


if __name__ == "__main__":
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    for m in range(3, 8):
        print(f"[disc] m={m}: Alt(Delta(S)) at a = {alt_disc(m)}", flush=True)
    print(f"[dim] dim (R_10)_3 = {dim3(10)}")
    for m in range(4, mmax + 1):
        content_report(m)
