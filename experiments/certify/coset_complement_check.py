"""Report Z (complement-five): quotient-skip constructions for complements of order-5 cosets.
(R3) For primes p < 10^4 with 5 | p-1: search g (generating F_p^*/H) and omega in H with
     zeta = omega g^q generating H and (omega g^2 - 1)/(g - 1) in H u gH; build and verify the cycle.
(R4) Verify the reported p = 8821 witness: q=1764, g=585, h=2309, omega=6823, j=155.
"""
import sys

def primes(N):
    s = bytearray([1]) * (N + 1); s[0] = s[1] = 0
    for i in range(2, int(N**.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(N + 1) if s[i]]

def order(x, p):
    k, y = 1, x % p
    while y != 1: y = y * x % p; k += 1
    return k

def cycle_ok(path, zeta, p, d, hole_coset_rep):
    """lift path (list of vertices, last = zeta * first) by zeta^i; check simple cycle on complement of a coset"""
    labels = [(path[i + 1] - path[i]) % p for i in range(len(path) - 1)]
    seq = [l * pow(zeta, i, p) % p for i in range(d) for l in labels]
    s = 0; seen = set()
    for x in seq:
        s = (s + x) % p
        if s in seen or x == 0: return False
        seen.add(s)
    if s != 0 or len(set(seq)) != len(seq) or len(seq) != p - 1 - d: return False
    missing = set(range(1, p)) - set(seq)
    return len(missing) == d and all(pow(m * pow(min(missing), p - 2, p), d, p) == 1 for m in missing)

def r3(p, d=5):
    q = (p - 1) // d
    H = {pow(x, q, p) for x in range(1, p)}           # subgroup of order d (q-th powers)
    qf = [f for f in range(2, q + 1) if q % f == 0 and all(f % e for e in range(2, int(f**.5) + 1))]
    for g in range(2, p):
        gd = pow(g, d, p)
        if pow(gd, q, p) != 1 or any(pow(gd, q // f, p) == 1 for f in qf): continue   # g generates F_p^*/H
        gH = {g * x % p for x in H}
        for w in sorted(H):
            zeta = w * pow(g, q, p) % p
            if order(zeta, p) != d: continue
            val = (w * g * g - 1) * pow(g - 1, p - 2, p) % p
            if val in H or val in gH:
                path = [pow(g, i, p) for i in range(q - 1)] + [zeta]
                if cycle_ok(path, zeta, p, d, None): return (g, w)
    return None

def r4_witness():
    p, q, g, h, w, j, d = 8821, 1764, 585, 2309, 6823, 155, 5
    zeta = h * w * pow(g, q, p) % p
    path = [pow(g, i, p) for i in range(j)] + [h * pow(g, i, p) % p for i in range(j + 1, q)] + [zeta]
    ok = order(zeta, p) == d and pow(h, d, p) == 1 and pow(w, d, p) == 1 and cycle_ok(path, zeta, p, d, None)
    labels = [(path[i + 1] - path[i]) % p for i in range(len(path) - 1)]
    nverts = len(labels) * d
    print(f"[R4] p=8821 witness: zeta order 5: {order(zeta, p) == d}; h,omega in H: {pow(h, d, p) == 1 and pow(w, d, p) == 1}; "
          f"lifted cycle valid: {ok}; cycle length {nverts}")

if __name__ == "__main__":
    r4_witness()
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
    tot = ok = 0; fails = []
    for p in primes(N):
        if p < 11 or (p - 1) % 5: continue
        tot += 1
        if r3(p): ok += 1
        else: fails.append(p)
    print(f"[R3] primes p < {N}, 5 | p-1: {tot}; certified by quotient-skip (R3, all g): {ok}; uncertified: {fails}")
