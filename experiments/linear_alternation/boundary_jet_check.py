"""Report AB: boundary jet identity.
(1) (T-1)(T-z) G_k(T;z) = T^{k+2} - h_{k+1}(1,z) T + z h_k(1,z), G_k = sum_j h_j(1,z) T^{k-j}.
(3) With r = nontrivial (k+1)-th roots of unity, I_k = E_k(r), J_k = (k+1) L_k(r) - D E_k(r):
    A_0 = +-I_k and (k+1) A_1 = +-((k-1) I_k + J_k), checked mod q against the exact A_0, A_1."""
import itertools
import sympy as sp
from adjacent_marked_check import prim_root, isprime, phi_int

T, z = sp.symbols("T z")
def h(j): return sum(z**i for i in range(j + 1))
ok1 = all(sp.expand((T - 1) * (T - z) * sum(h(j) * T**(k - j) for j in range(k + 1)) - (T**(k + 2) - h(k + 1) * T + z * h(k))) == 0 for k in range(1, 12))
print(f"[(1)] trinomial identity for k = 1..11: {ok1}")

def alt_eval(y, q, fn):
    k = len(y); tot = 0
    for pp in itertools.permutations(range(k)):
        s = (-1) ** sum(1 for i in range(k) for j in range(i + 1, k) if pp[i] > pp[j])
        tot += s * fn([y[i] for i in pp], q)
    D = 1
    for i in range(k):
        for j in range(i + 1, k): D = D * (y[j] - y[i]) % q
    return tot * pow(D, q - 2, q) % q

def parts(y, q):
    k = len(y); S = [0]
    for v in y: S.append((S[-1] + v) % q)
    F = 1
    for i in range(1, k + 1):
        for j in range(i + 1, k + 1): F = F * (S[j] - S[i - 1]) % q
    return F, S
def Efn(y, q):
    F, S = parts(y, q); P = 1
    for j in range(1, len(y)): P = P * S[j] % q
    return F * P % q
def Lfn(y, q):
    F, S = parts(y, q); k = len(y); tot = 0
    for j in range(1, k):
        P = 1
        for l in range(1, k):
            if l != j: P = P * S[l] % q
        tot += P
    return F * tot % q

for n in range(5, 10):
    k = n - 2
    q = next(x for x in range(10**6, 10**7) if isprime(x) and (x - 1) % (k + 1) == 0)
    g = prim_root(q); w = pow(g, (q - 1) // (k + 1), q); r = [pow(w, i, q) for i in range(1, k + 1)]
    I = alt_eval(r, q, Efn); L = alt_eval(r, q, Lfn)
    # D E_k(r): derivative in t of E_k(r + t) at t = 0 (polynomial of degree k-1 in t)
    ts = list(range(1, k + 1)); vals = [alt_eval([(x + t) % q for x in r], q, Efn) for t in ts]
    # Lagrange derivative at 0
    dE = 0
    for i, ti in enumerate(ts):
        # derivative of basis polynomial l_i at 0
        num_terms = 0
        others = [tj for tj in ts if tj != ti]
        den = 1
        for tj in others: den = den * (ti - tj) % q
        # l_i(t) = prod (t - tj)/den ; l_i'(0) = sum_m prod_{j != m} (0 - tj) / den
        s = 0
        for m in others:
            pr = 1
            for tj in others:
                if tj != m: pr = pr * (-tj) % q
            s += pr
        dE += vals[i] * s * pow(den, q - 2, q)
    dE %= q
    J = ((k + 1) * L - dE) % q
    c, _ = phi_int(n); A0, A1 = c[0] % q, c[1] % q
    lhs = (k + 1) * A1 % q; rhs = ((k - 1) * I + J) % q
    s0 = A0 == I or A0 == (-I) % q
    s1 = lhs == rhs or lhs == (-rhs) % q
    sign_consistent = (A0 == I) == (lhs == rhs)
    print(f"[(3)] n={n}: A0 = +-I_k: {s0}; (k+1)A1 = +-((k-1)I_k + J_k): {s1}; common sign: {sign_consistent}", flush=True)
