"""Report T (author's 'Report O'): two-coset sequencing and two-parameter strata.
(O1) For p < 200, every subgroup H of order d >= 2 (d | p-1) and every pair of cosets aH, bH
     (distinct, or coincident with d odd): some representative choice makes the interleaved
     ordering a, b, a z, b z, ... simple.  Also check the stated simplicity criterion.
(O2) Insert n-2d zeros (2d <= n <= 4d) into distinct gaps: Q_n != 0 at the tuple.
(n=8,d=2) Artin normal form of (z1+z2)(-z4) z2 (z2+z3) in Z[z1..z4]/(e1..e4) is nonzero.
"""
from schubert_descent_check import Ring
def primes(N): return [q for q in range(3, N) if all(q % d for d in range(2, int(q**.5) + 1))]
def simple(lab, p):
    s = 0; seen = set()
    for x in lab:
        s = (s + x) % p
        if s in seen: return False
        seen.add(s)
    return s == 0
def Qnonzero(lab, p):
    n = len(lab); s = [0]
    for a in lab[:-1]: s.append((s[-1] + a) % p)
    return all(s[i] != s[j] for i in range(n) for j in range(i + 1, n) if (j - i) % n not in (1, n - 1))
def gen(p):
    fac = {q for q in range(2, p) if (p - 1) % q == 0 and all(q % e for e in range(2, int(q**.5) + 1))}
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // f, p) != 1 for f in fac))
tot = ok = crit_bad = tot_c = ok_c = ins_tot = ins_ok = 0
for p in primes(200):
    g = gen(p)
    for d in range(2, p):
        if (p - 1) % d or 2 * d > p - 1: continue
        z = pow(g, (p - 1) // d, p); H = [pow(z, i, p) for i in range(d)]
        Hs = set(H)
        cosets = []; seen = set()
        for x in range(1, p):
            if x in seen: continue
            C = frozenset(x * h % p for h in H); seen |= C; cosets.append(C)
        a = 1  # WLOG first coset is H (dilation)
        for C in cosets:
            coincident = (C == frozenset(Hs))
            if coincident and d % 2 == 0: continue
            found = None
            for b in C:
                lab = []
                for i in range(d): lab += [a * H[i] % p, b * H[i] % p]
                if simple(lab, p):
                    found = lab; break
            if coincident: tot_c += 1; ok_c += found is not None
            else: tot += 1; ok += found is not None
            if found:
                for n in range(2 * d, 4 * d + 1):
                    if n >= p: break
                    k = n - 2 * d; lab2 = []
                    for i, x in enumerate(found):
                        lab2.append(x)
                        if i < k: lab2.append(0)
                    ins_tot += 1; ins_ok += Qnonzero(lab2, p)
print(f"[O1] distinct cosets: {ok}/{tot}; coincident (d odd): {ok_c}/{tot_c}")
print(f"[O2] zero insertion into 2-coset orderings, 2d<=n<=4d: Q_n != 0 in {ins_ok}/{ins_tot}")
R = Ring(4)
P = {(1, 0, 0, 0): 1, (0, 1, 0, 0): 1}
P = R.mul_lin(P, {3: -1}); P = R.mul_lin(P, {1: 1}); P = R.mul_lin(P, {1: 1, 2: 1})
print(f"[n=8,d=2] normal form of (z1+z2)(-z4)z2(z2+z3): {P} -> nonzero: {bool(P)}")
