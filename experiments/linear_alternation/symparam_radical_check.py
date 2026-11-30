"""Report R (symmetric-parameter ideal C_n): test whether E_n lies in rad(C_n), i.e. whether
V(C_n) avoids E_n != 0.  Candidate witnesses: zero-sum MULTISETS with no ordering having Q_n != 0
(e.g. {a,a,-a,-a}).  Coefficients c_beta(E) are computed by reducing Q_n modulo the
parametrised splitting ideal with a lex Groebner basis (x's > E's)."""
import sys, itertools
import sympy as sp

def run(n, points):
    x = sp.symbols(f"x1:{n+1}"); E = sp.symbols(f"E2:{n+1}")
    ek = lambda k: sum(sp.prod(c) for c in itertools.combinations(x, k))
    gens = [ek(1)] + [ek(k) - E[k - 2] for k in range(2, n + 1)]
    G = sp.groebner(gens, *x, *E, order="lex")
    s = [0] + [sum(x[:j]) for j in range(1, n)]
    Q = sp.prod([s[j] - s[i] for i in range(n) for j in range(i + 1, n) if (j - i) % n not in (1, n - 1)])
    _, rem = G.reduce(sp.expand(Q))
    poly = sp.Poly(rem, *x)
    coeffs = [sp.factor(c) for c in poly.coeffs()]
    print(f"n={n}: {len(coeffs)} nonzero Artin coefficients c_beta(E)")
    for name, pt in points:
        vals = {}
        Ep = {E[k - 2]: sp.expand(sum(sp.prod(c) for c in itertools.combinations(pt, k))) for k in range(2, n + 1)}
        assert sum(pt) == 0
        allzero = all(sp.simplify(c.subs(Ep)) == 0 for c in coeffs)
        print(f"   point {name}: E = {[Ep[e] for e in E]}, all c_beta vanish: {allzero}")

a = sp.Symbol("a")
run(4, [("{a,a,-a,-a}", [a, a, -a, -a]), ("{1,2,-1,-2}", [1, 2, -1, -2])])
run(5, [("{a,a,a,-a,-2a}", [a, a, a, -a, -2*a]), ("{a,a,-a,-a,0}?skip", [1, 2, 3, -2, -4])])

def radical_test(n, mods=(None,)):
    x = sp.symbols(f"x1:{n+1}"); E = sp.symbols(f"E2:{n+1}"); y = sp.Symbol("y")
    ek = lambda k: sum(sp.prod(c) for c in itertools.combinations(x, k))
    G = sp.groebner([ek(1)] + [ek(k) - E[k - 2] for k in range(2, n + 1)], *x, *E, order="lex")
    s = [0] + [sum(x[:j]) for j in range(1, n)]
    Q = sp.prod([s[j] - s[i] for i in range(n) for j in range(i + 1, n) if (j - i) % n not in (1, n - 1)])
    coeffs = sp.Poly(G.reduce(sp.expand(Q))[1], *x).coeffs()
    for md in mods:
        kw = {"modulus": md} if md else {}
        GB = sp.groebner(list(coeffs) + [1 - y * E[-1]], y, *E, order="grevlex", **kw)
        inrad = GB.exprs == [1]
        GC = sp.groebner(list(coeffs), *E, order="grevlex", **kw)
        print(f"[rad] n={n} {'char 0' if not md else 'mod '+str(md)}: E_{n} in rad(C_{n}): {inrad}; "
              f"1 in C_{n}: {GC.exprs == [1]}; C_{n} GB size {len(GC.exprs)}")

radical_test(4, (None, 5, 7))
radical_test(5, (None, 7, 11))
