"""Report AF: sharp inverse-pair absorption into a FIXED simple cycle.
U = vertex set of a simple cycle of zero-sum B (|B| = m), a with a, -a not in B, r(a) = |U cap (U+a)|.
(i)   r(a) < m/2  =>  some 'wrap' insertion (a, v-u, -a) or (-a, v-u, a) at an edge u->v is simple.
(ii)  r(a) = m/2 and wrap insertion fails  =>  U = T u (T+a) alternating around the cycle.
(iii) exceptional configuration  =>  NO placement of a and -a anywhere in the fixed cycle works.
(iv)  escape condition (one adjacent transposition) found in exceptional cases."""
import random
def verts(w, p):
    s = 0; V = []
    for x in w: V.append(s); s = (s + x) % p
    return V
def simple(w, p):
    V = verts(w, p); return len(set(V)) == len(w) and sum(w) % p == 0
def any_placement(w, a, p):
    m = len(w)
    for i in range(m + 1):
        for j in range(m + 2):
            for sa in (a, (-a) % p):
                w2 = w[:i] + [sa] + w[i:]
                w3 = w2[:j] + [(-sa) % p] + w2[j:]
                if simple(w3, p): return True
    return False
def wrap_ok(w, a, p):
    m = len(w)
    for i in range(m):
        for sa in (a, (-a) % p):
            w2 = w[:i] + [sa, w[i], (-sa) % p] + w[i + 1:]
            if simple(w2, p): return True
    return False
rng = random.Random(4); c = {"lt": 0, "lt_ok": 0, "eq": 0, "eq_fail": 0, "eq_fail_alt": 0, "exc_noplace": 0, "exc_escape": 0}
for _ in range(60000):
    p = rng.choice([11, 13, 17, 19, 23, 29, 31, 37]); m = rng.randint(3, min(10, p - 4))
    B = rng.sample(range(1, p), m - 1); last = (-sum(B)) % p
    if last == 0 or last in B: continue
    B.append(last)
    w = None
    for _ in range(300):
        t = rng.sample(B, m)
        if simple(t, p): w = t; break
    if w is None: continue
    cand = [x for x in range(1, p) if x not in B and (p - x) % p not in B and x != (p - x) % p]
    if not cand: continue
    a = rng.choice(cand); U = verts(w, p); Us = set(U)
    r = sum(1 for u in U if (u + a) % p in Us)
    if 2 * r < m:
        c["lt"] += 1; c["lt_ok"] += wrap_ok(w, a, p)
    elif 2 * r == m:
        c["eq"] += 1
        if not wrap_ok(w, a, p):
            c["eq_fail"] += 1
            T = {u for u in U if (u + a) % p in Us}; H = {(t + a) % p for t in T}
            alt = (T | H == Us) and all((U[i] in T) != (U[(i + 1) % m] in T) for i in range(m))
            c["eq_fail_alt"] += alt
            if alt:
                c["exc_noplace"] += not any_placement(w, a, p)
                # escape: some adjacent transposition gives a simple cycle w' admitting insertion
                esc = False
                for i in range(m):
                    w2 = w[:]; w2[i], w2[(i + 1) % m] = w2[(i + 1) % m], w2[i]
                    if simple(w2, p) and wrap_ok(w2, a, p): esc = True; break
                c["exc_escape"] += esc
print(f"[i]   r(a) < m/2: wrap insertion succeeds {c['lt_ok']}/{c['lt']}")
print(f"[ii]  r(a) = m/2: {c['eq']} cases; wrap fails {c['eq_fail']}, all of them alternating {c['eq_fail_alt']}")
print(f"[iii] exceptional: no placement anywhere {c['exc_noplace']}/{c['eq_fail_alt']}")
print(f"[iv]  exceptional: one adjacent transposition then wrap insertion works {c['exc_escape']}/{c['eq_fail_alt']}")

# constructed exceptional configurations: vertices alternate T, T+a around the cycle
rng = random.Random(9); n_exc = noplace = esc_ok = 0
for _ in range(400000):
    p = rng.choice([13, 17, 19, 23, 29, 31, 37, 41, 53, 61, 101]); h = rng.randint(2, min(6, (p - 3) // 4))
    a = rng.randrange(1, p)
    T = rng.sample(range(p), h); H = [(t + a) % p for t in T]
    if len(set(T) | set(H)) != 2 * h: continue
    order_H = rng.sample(H, h)
    U = []
    for t, hh in zip(T, order_H): U += [t, hh]
    U = [(u - U[0]) % p for u in U]                 # root at 0
    m = 2 * h
    w = [(U[(i + 1) % m] - U[i]) % p for i in range(m)]
    if 0 in w or len(set(w)) != m or a in w or (p - a) % p in w: continue
    Us = set(U)
    if sum(1 for u in U if (u + a) % p in Us) != h: continue   # r(a) exactly m/2
    if wrap_ok(w, a, p): continue                                  # theorem says it must fail; count separately
    n_exc += 1
    noplace += not any_placement(w, a, p)
    for i in range(m):
        w2 = w[:]; w2[i], w2[(i + 1) % m] = w2[(i + 1) % m], w2[i]
        if simple(w2, p) and any_placement(w2, a, p): esc_ok += 1; break
    if n_exc >= 3000: break
print(f"[iii'] constructed exceptional configurations: {n_exc}; no placement of a, -a anywhere: {noplace}")
print(f"[iv']  one adjacent transposition of B then some placement works: {esc_ok}/{n_exc}")
