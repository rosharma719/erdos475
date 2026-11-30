"""Reports Q/R (algebra, 2026-11-30): boundary certificates B_m, Ann(t) = (K_n) in the split
Grassmannian ring G_n = Z[t,u]/(h_{n-1},h_n), the parity statement, and the Groebner basis
{u^j h_{n-1-j}}."""
import sys, itertools
from math import gcd
from functools import reduce
import sympy as sp
from schubert_descent_check import Ring, content

def chord_poly_terms(m):
    x = sp.symbols(f"x1:{m+1}")
    S = [0] + [sum(x[:j]) for j in range(1, m)]
    Q = [S[j] - S[i] for i in range(m) for j in range(i + 1, m) if (j - i) % m not in (1, m - 1)]
    Z = sp.Symbol("Z")
    H = sp.prod([S[j] - Z for j in range(2, m)])
    J = sp.cancel((H.subs(Z, x[0]) - H.subs(Z, 0)) / x[0])
    return x, Q, sp.Poly(sp.expand(J), *x)

def boundary(m):
    R = Ring(m); x, Qf, J = chord_poly_terms(m)
    P = {tuple([0] * m): 1}
    for L in Qf:
        lp = sp.Poly(L, *x)
        P = R.mul_lin(P, {mon.index(1): int(c) for mon, c in zip(lp.monoms(), lp.coeffs())})
    gq = content(P)
    out = {}
    for mon, c in zip(J.monoms(), J.coeffs()):
        for k, v in P.items():
            nm = tuple(a + b for a, b in zip(k, mon)); out[nm] = out.get(nm, 0) + int(c) * v
    B = R.reduce(out)
    tB = R.mul_lin(B, {0: 1})
    print(f"[B] m={m}: cont(Q_m)={gq}, cont(B_m)={content(B) if B else 0}, cont(t B_m)={content(tB) if tB else 0}", flush=True)

def grass(n, p=101):
    t, u = sp.symbols("t u")
    h = [sp.Integer(1), t]
    for j in range(2, n + 1): h.append(sp.expand(t * h[-1] - u * h[-2]))
    G = sp.groebner([h[n - 1], h[n]], t, u, order="lex", modulus=p)
    claimed = [sp.expand(u**j * h[n - 1 - j]) for j in range(n)]
    gb_ok = all(G.contains(c) for c in claimed) and sp.groebner(claimed, t, u, order="lex", modulus=p).exprs == G.exprs
    o = n - 1 if (n - 1) % 2 else n
    K = sp.cancel(h[o] / t)
    # annihilator of t degree by degree: standard monomials t^i u^j, i+j <= n-2 (weighted deg i+2j)
    std = [(i, j) for i in range(n - 1) for j in range(n - 1) if i + j <= n - 2]
    def nf(f):
        return sp.Poly(G.reduce(sp.expand(f))[1], t, u, modulus=p)
    res = []
    for d in range(0, 2 * (n - 2) + 1):
        basis = [(i, j) for (i, j) in std if i + 2 * j == d]
        if not basis: continue
        # matrix of multiplication by t from degree d to d+1
        tgt = [(i, j) for (i, j) in std if i + 2 * j == d + 1]
        M = sp.zeros(len(tgt), len(basis))
        for c, (i, j) in enumerate(basis):
            pol = nf(t * t**i * u**j)
            for mon, cf in zip(pol.monoms(), pol.coeffs()):
                if mon in tgt: M[tgt.index(mon), c] = cf
        ker = len(basis) - (M.rank(iszerofunc=lambda e: sp.Mod(e, p) == 0) if tgt else 0)
        # dimension of (K) in degree d
        kd = (o - 1)
        if d >= kd:
            gens = [nf(K * t**i * u**j) for (i, j) in std if i + 2 * j == d - kd]
            N = sp.zeros(len(basis), max(1, len(gens)))
            for c, g in enumerate(gens):
                for mon, cf in zip(g.monoms(), g.coeffs()):
                    if mon in basis: N[basis.index(mon), c] = cf
            kdim = N.rank(iszerofunc=lambda e: sp.Mod(e, p) == 0) if gens else 0
        else:
            kdim = 0
        res.append((d, ker, kdim))
    first_layer = sp.Poly(G.reduce(sp.expand(K))[1], t, u)
    print(f"[G] n={n}: GB {{u^j h_(n-1-j)}} correct: {gb_ok}; deg K_n={o-1}; (deg, dim ker t, dim (K)_d) nonzero: "
          f"{[r for r in res if r[1] or r[2]]}; all equal: {all(r[1] == r[2] for r in res)}; K_n mod u divisible: {sp.Poly(first_layer.as_expr().subs(u,0), t).as_expr()}", flush=True)

if __name__ == "__main__":
    for n in range(4, 10): grass(n)
    for m in range(3, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 8): boundary(m)
