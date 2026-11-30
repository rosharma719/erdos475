"""Report R, Theorem N2 witness: for ceil(n/2) <= j <= n, the tuple formed by the j-th roots of
unity in geometric order with n-j zero labels inserted into distinct gaps has Q_n != 0
(checked over C, and over F_p for primes p = 1 mod j, p > n)."""
import cmath, itertools
def Qval(labels, eq):
    n = len(labels); s = [0]
    for a in labels[:-1]: s.append(s[-1] + a)
    return all(not eq(s[i], s[j]) for i in range(n) for j in range(i + 1, n) if (j - i) % n not in (1, n - 1))
bad = 0; tot = 0
for n in range(4, 13):
    for j in range((n + 1) // 2, n + 1):
        roots = [cmath.exp(2j * cmath.pi * k / j) for k in range(j)]
        for gaps in itertools.combinations(range(j), n - j):
            lab = []
            for k in range(j):
                lab.append(roots[k])
                if k in gaps: lab.append(0)
            tot += 1; bad += not Qval(lab, lambda a, b: abs(a - b) < 1e-9)
        # finite field version
        for p in [q for q in range(n + 2, 400) if all(q % d for d in range(2, int(q**.5) + 1)) and (q - 1) % j == 0][:3]:
            g = next(g for g in range(2, p) if all(pow(g, (p - 1) // f, p) != 1 for f in {d for d in range(2, p) if (p - 1) % d == 0 and all(d % e for e in range(2, int(d**.5) + 1))}))
            z = pow(g, (p - 1) // j, p); roots_p = [pow(z, k, p) for k in range(j)]
            lab = []
            for k in range(j):
                lab.append(roots_p[k])
                if k < n - j: lab.append(0)
            tot += 1; bad += not Qval(lab, lambda a, b: (a - b) % p == 0)
print(f"[N2] coordinate-axis witnesses with Q_n != 0: {tot - bad}/{tot} (n = 4..12)")
