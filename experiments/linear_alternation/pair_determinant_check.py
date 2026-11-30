"""Report W: pair-block determinant formula.
(Thm 1) Q_{2m} = +-Delta(v) Delta(w) prod_i G_i(w_i) on random zero-sum tuples mod p.
(Ex)    p = 17, ordering (15,6,5,7,4,14): orientation table, unweighted alternation, and the
        extracted coefficients C_S = D_m(Q prod_{i not in S} (-b_i)) evaluated at the point.
"""
import itertools, random
def verts(lab, p):
    s = [0]
    for x in lab[:-1]: s.append((s[-1] + x) % p)
    return s
def Q(lab, p):
    n = len(lab); s = verts(lab, p); r = 1
    for i in range(n):
        for j in range(i + 1, n):
            if (j - i) % n not in (1, n - 1): r = r * (s[j] - s[i]) % p
    return r
def thm1(lab, p):
    n = len(lab); m = n // 2; s = verts(lab, p)
    v = [s[2 * i] for i in range(m)]; w = [s[2 * i + 1] for i in range(m)]
    d = lambda xs: __import__('math').prod((xs[j] - xs[i]) for i in range(len(xs)) for j in range(i + 1, len(xs)))
    G = 1
    for i in range(m):
        for j in range(m):
            if j not in (i, (i + 1) % m): G = G * (w[i] - v[j]) % p
    return d(v) * d(w) * G % p
rng = random.Random(1); ok = tot = 0
for _ in range(300):
    p = rng.choice([101, 103, 107, 109]); m = rng.randint(2, 6); n = 2 * m
    lab = rng.sample(range(1, p), n - 1); last = (-sum(lab)) % p
    if last == 0 or last in lab: continue
    lab.append(last); tot += 1
    a, b = Q(lab, p), thm1(lab, p)
    ok += a in (b, (-b) % p)
print(f"[Thm1] Q_2m = +-Delta(v)Delta(w)prod G_i(w_i): {ok}/{tot}")
p = 17; base = [15, 6, 5, 7, 4, 14]; assert sum(base) % p == 0
def orient(eps):
    lab = list(base)
    for i, e in enumerate(eps):
        if e: lab[2 * i], lab[2 * i + 1] = lab[2 * i + 1], lab[2 * i]
    return lab
tab = {eps: Q(orient(eps), p) for eps in itertools.product((0, 1), repeat=3)}
print("[Ex] orientation table:", {''.join(map(str, k)): v for k, v in tab.items()})
alt = sum((-1) ** sum(e) * v for e, v in tab.items()) % p
print("[Ex] unweighted alternation mod 17:", alt)
inv = lambda x: pow(x % p, p - 2, p)
den = 1
for i in range(3): den = den * (base[2 * i] - base[2 * i + 1]) % p
res = []
for S in itertools.product((0, 1), repeat=3):   # S_i = 1 means i in S
    tot_ = 0
    for e in itertools.product((0, 1), repeat=3):
        lab = orient(e); val = Q(lab, p)
        for i in range(3):
            if not S[i]: val = val * (-lab[2 * i + 1]) % p
        tot_ += (-1) ** sum(e) * val
    res.append(tot_ * inv(den) % p)
print("[Ex] extracted C_S at the point, S in lexicographic 0/1 order:", res)
