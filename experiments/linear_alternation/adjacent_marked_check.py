"""Report Y: content of the adjacent two-marked certificate Phi_{n,1}(a,b).
Phi(1,z) is computed at every n-th root of unity z != 1 (in F_q, q = 1 mod n) as
Alt_Y(Q_n)/Delta(Y), with the labels ordered (perm(Y), a=1, b=z) and Y = the other n-2 roots.
Phi(1,z) has degree n-3 in z, so its n-2 coefficients follow from the n-1 values; CRT over
several q gives the integer polynomial (bounded by 2 (n-2)! ceil(n/2)^D)."""
import itertools, sys, math
from math import gcd
from functools import reduce

def isprime(x): return x > 1 and all(x % d for d in range(2, int(x**.5) + 1))

def prim_root(q):
    fac = [f for f in range(2, q) if (q - 1) % f == 0 and isprime(f)]
    return next(g for g in range(2, q) if all(pow(g, (q - 1) // f, q) != 1 for f in fac))

def Qval(lab, q):
    n = len(lab); s = [0]
    for x in lab[:-1]: s.append((s[-1] + x) % q)
    r = 1
    for i in range(n):
        for j in range(i + 1, n):
            if (j - i) % n not in (1, n - 1): r = r * (s[j] - s[i]) % q
    return r

def phi_mod(n, q):
    g = prim_root(q); w = pow(g, (q - 1) // n, q)
    roots = [pow(w, k, q) for k in range(n)]
    perms = list(itertools.permutations(range(n - 2)))
    sg = [(-1) ** sum(1 for i in range(len(pp)) for j in range(i + 1, len(pp)) if pp[i] > pp[j]) for pp in perms]
    vals = []
    for k in range(1, n):
        z = roots[k]; Y = [r for i, r in enumerate(roots) if i not in (0, k)]
        D = 1
        for i in range(len(Y)):
            for j in range(i + 1, len(Y)): D = D * (Y[j] - Y[i]) % q
        tot = 0
        for pp, s in zip(perms, sg):
            tot += s * Qval([Y[i] for i in pp] + [1, z], q)
        vals.append((z, tot * pow(D, q - 2, q) % q))
    # solve Vandermonde for coefficients c_0..c_{n-3}
    m = n - 2
    A = [[pow(z, j, q) for j in range(m)] + [v] for z, v in vals[:m]]
    for c in range(m):
        piv = next(r for r in range(c, m) if A[r][c] % q)
        A[c], A[piv] = A[piv], A[c]
        inv = pow(A[c][c], q - 2, q); A[c] = [x * inv % q for x in A[c]]
        for r in range(m):
            if r != c and A[r][c]:
                f = A[r][c]; A[r] = [(x - f * y) % q for x, y in zip(A[r], A[c])]
    coeffs = [A[r][m] for r in range(m)]
    z, v = vals[-1]
    assert sum(cf * pow(z, j, q) for j, cf in enumerate(coeffs)) % q == v, "degree check failed"
    return coeffs

def phi_int(n):
    D = n * (n - 3) // 2
    bound = 2 * math.factorial(n - 2) * (-(-n // 2)) ** D
    qs = []; q = 1000000
    M = 1
    while M <= 2 * bound * 4:
        q += 1
        while not (isprime(q) and (q - 1) % n == 0): q += 1
        qs.append(q); M *= q
    res = [phi_mod(n, q) for q in qs]
    out = []
    for j in range(n - 2):
        x = 0
        for q, r in zip(qs, res):
            Mi = M // q; x = (x + r[j] * Mi * pow(Mi, q - 2, q)) % M
        if x > M // 2: x -= M
        out.append(x)
    return out, len(qs)

if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    for n in range(4, nmax + 1):
        c, k = phi_int(n)
        print(f"[Phi] n={n}: content {reduce(gcd, [abs(x) for x in c], 0)}  ({k} primes; coeffs {c if n <= 7 else '...'})", flush=True)
