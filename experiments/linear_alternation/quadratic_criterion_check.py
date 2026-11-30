"""Report AA: (a) identity Phi_{n,1}(1,z) = +-(1+z) * A_k(1+z, z; z), where
A_k(Z) = Alt_y[F*_k(y) prod_{j<k}(Z + s_j)]/Delta(y), F_k = e_1(y) F*_k, k = n-2, evaluated with y = the
n-th roots of unity other than 1, z (so e_l(y) = (-1)^l h_l(1,z)).
(b) gcd of the first two coefficients A_0, A_1 of Phi_{n,1}(1,z) (the report's two-coefficient certificate)."""
import itertools
from math import gcd
from adjacent_marked_check import prim_root, isprime, Qval, phi_int

def check_identity(n, q):
    g = prim_root(q); w = pow(g, (q - 1) // n, q); roots = [pow(w, k, q) for k in range(n)]
    k = n - 2; perms = list(itertools.permutations(range(k)))
    sg = [(-1) ** sum(1 for i in range(k) for j in range(i + 1, k) if pp[i] > pp[j]) for pp in perms]
    res = []
    for idx in range(1, n):
        z = roots[idx]; Y = [r for i, r in enumerate(roots) if i not in (0, idx)]
        D = 1
        for i in range(k):
            for j in range(i + 1, k): D = D * (Y[j] - Y[i]) % q
        phi = A = 0
        for pp, s in zip(perms, sg):
            y = [Y[i] for i in pp]
            phi += s * Qval(y + [1, z], q)
            S = [0]
            for v in y: S.append((S[-1] + v) % q)
            F = 1
            for i in range(1, k + 1):
                for j in range(i + 1, k + 1):
                    if (i, j) != (1, k): F = F * (S[j] - S[i - 1]) % q   # interval y_i..y_j, minus the full sum
            Pz = 1
            for j in range(1, k): Pz = Pz * (z + S[j]) % q
            A += s * F * Pz
        inv = pow(D, q - 2, q)
        phi = phi * inv % q; A = A * inv % q
        rhs = (1 + z) * A % q
        res.append(phi == rhs or phi == (-rhs) % q)
    return all(res)

if __name__ == "__main__":
    for n in range(4, 10):
        q = next(x for x in range(10**6, 10**7) if isprime(x) and (x - 1) % n == 0)
        print(f"[(1)] n={n}: Phi = +-(1+z) A_k(z) at all roots: {check_identity(n, q)}", flush=True)
    for n in range(4, 11):
        c, _ = phi_int(n)
        print(f"[A0,A1] n={n}: gcd(A_0, A_1) = {gcd(c[0], c[1])}, full content = {__import__('functools').reduce(gcd, [abs(x) for x in c])}", flush=True)
