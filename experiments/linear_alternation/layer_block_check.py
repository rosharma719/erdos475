"""Report V: chord-layer survival via block alternation.

(T1) P_{n,k} = prod_i (x_i + ... + x_{i+k-1}) is nonzero in R_n: content of its Artin normal form
     for n <= 8, all 2 <= k <= n-2 (content with no prime factor > n means survival for p > n).
(1)  Alt_5 G_5 / Delta_5 = -6 e_3   (zero-boundary block, layers 2,3).
(T3) Alt_8 G_8 / Delta_8 = -4172 e_1^2 + 43548 e_2   (layers 2,3,4).
(T4) Alt_10 G_10 = 0, and the first-boundary matrix C of U_q (q = 1..4) in the basis
     (e1^4, e1^2 e2, e2^2, e1 e3, e4) has rank 4 and gcd of maximal minors 24.
G_{L,r}: product over layers k = 2..r+1 of all length-k windows meeting a block of L labels, with
the labels outside the block set to zero.
"""
import itertools, sys
from math import gcd, comb
from functools import reduce
import numpy as np
import sympy as sp
from schubert_descent_check import Ring, content


def windows(L, r):
    W = []
    for k in range(2, r + 2):
        for start in range(-(k - 1), L):
            idx = [i for i in range(start, start + k) if 0 <= i < L]
            W.append(idx)
    return W


def check_T1(nmax=8):
    for n in range(4, nmax + 1):
        R = Ring(n); res = []
        for k in range(2, n - 1):
            P = {tuple([0] * n): 1}
            for i in range(n):
                P = R.mul_lin(P, {(i + j) % n: 1 for j in range(k)})
            res.append(content(P) if P else 0)
        print(f"[T1] n={n}: contents of P_(n,k), k=2..{n-2}: {res}", flush=True)


PR = [2147483647, 2147483629, 2147483587, 2147483579, 2147483563, 2147483549, 2147483543, 2147483497]


def alt_quotient_values(L, W, points, drop=None, q=None):
    """exact Alt_L(G)/Delta_L at integer points, via numpy mod primes + CRT"""
    perms = np.array(list(itertools.permutations(range(L))), dtype=np.int64)
    inv = np.zeros(len(perms), dtype=np.int64)
    for i in range(L):
        for j in range(i + 1, L): inv += perms[:, i] > perms[:, j]
    sgn = np.where(inv % 2 == 0, 1, -1)
    Wd = list(W)
    if drop is not None: Wd.remove(drop)
    out = []
    for pt in points:
        pt = np.array(pt, dtype=np.int64); X = pt[perms]
        Delta = 1
        for i in range(L):
            for j in range(i + 1, L): Delta *= int(pt[j] - pt[i])
        res = []
        for pr in PR:
            v = np.ones(len(perms), dtype=np.int64)
            for w in Wd:
                v = (v * (X[:, w].sum(1) % pr)) % pr
            tot = int(((v * (sgn % pr)) % pr).sum() % pr)
            res.append(tot * pow(Delta % pr, pr - 2, pr) % pr)
        M = 1
        for pr in PR: M *= pr
        x = 0
        for pr, r_ in zip(PR, res):
            Mi = M // pr; x = (x + r_ * Mi * pow(Mi, pr - 2, pr)) % M
        if x > M // 2: x -= M
        out.append(x)
    return out


def esym(pt, k):
    return sum(np.prod(c) for c in itertools.combinations([int(v) for v in pt], k)) if k else 1


def fit(L, W, basis_exps, drop=None):
    # basis: list of tuples of e-indices (e.g. (1,1) = e1^2)
    pts = [[(i + 1) ** 2 + s * i + 3 * s for i in range(L)] for s in range(1, len(basis_exps) + 3)]
    vals = alt_quotient_values(L, W, pts, drop=drop)
    A = sp.Matrix([[sp.prod([esym(pt, k) for k in b]) for b in basis_exps] for pt in pts])
    sol = A[:len(basis_exps), :].LUsolve(sp.Matrix(vals[:len(basis_exps)]))
    ok = all(sum(A[i, j] * sol[j] for j in range(len(basis_exps))) == vals[i] for i in range(len(pts)))
    return [sp.nsimplify(s) for s in sol], ok


if __name__ == "__main__":
    check_T1()
    W5 = windows(5, 2)
    print(f"[(1)] L=5 layers 2,3: {len(W5)} factors; Alt/Delta in (e1^3, e1 e2, e3):", fit(5, W5, [(1, 1, 1), (1, 2), (3,)]), flush=True)
    W8 = windows(8, 3)
    print(f"[T3] L=8 layers 2-4: {len(W8)} factors; Alt/Delta in (e1^2, e2):", fit(8, W8, [(1, 1), (2,)]), flush=True)
    if len(sys.argv) > 1 and sys.argv[1] == "ten":
        W10 = windows(10, 4)
        basis = [(1, 1, 1, 1), (1, 1, 2), (2, 2), (1, 3), (4,)]
        z = alt_quotient_values(10, W10, [[(i + 1) ** 2 + 7 * i for i in range(10)]])
        print(f"[T4] L=10 layers 2-5: {len(W10)} factors; Alt_10 G_10 at a point: {z}", flush=True)
        rows = []
        for qq in range(1, 5):
            drop = list(range(qq))        # window x_1 + ... + x_q (boundary-truncated factor)
            sol, ok = fit(10, W10, basis, drop=drop)
            rows.append([int(s) for s in sol]); print(f"   U_{qq}: {sol} consistent={ok}", flush=True)
        C = sp.Matrix(rows)
        minors = [C[:, list(c)].det() for c in itertools.combinations(range(5), 4)]
        print(f"[T4] rank C = {C.rank()}, gcd of maximal minors = {reduce(gcd, [abs(int(m)) for m in minors], 0)}")
