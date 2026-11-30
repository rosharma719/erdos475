"""Report X (author's 'Report Q'): Theorem Q2 (dense relation-space saturation).
If A is zero-sum and |A cap -A| >= (2p+4)/3, the F_p-span of zero-sum incidence vectors has dim n-1.
We exhibit n-1 independent zero-sum incidence vectors by random subset sampling (dim <= n-1 always)."""
import random
def rank_mod(rows, p):
    basis = []
    for r in rows:
        r = [x % p for x in r]
        for piv, b in basis:
            if r[piv]:
                f = r[piv]; r = [(x - f * y) % p for x, y in zip(r, b)]
        nz = next((i for i, x in enumerate(r) if x), None)
        if nz is not None:
            inv = pow(r[nz], p - 2, p); basis.append((nz, [x * inv % p for x in r]))
    return len(basis)
rng = random.Random(5); tested = full = 0
for p in (23, 29, 31, 37):
    thr = -(-(2 * p + 4) // 3)
    for _ in range(40):
        # symmetric core S of size >= thr (pairs), plus a few extra elements, zero-sum overall
        pairs = list(range(1, (p - 1) // 2 + 1)); rng.shuffle(pairs)
        k = -(-thr // 2); S = set()
        for x in pairs[:k]: S |= {x, p - x}
        rest = [x for x in range(1, p) if x not in S]
        extra = rng.sample(rest, rng.randint(0, min(3, len(rest))))
        A = sorted(S | set(extra))
        s = sum(A) % p
        if s:
            cand = [x for x in A if x in S and (x - s) % p and (x - s) % p not in A]
            if not cand: continue
            x = cand[0]; A = sorted((set(A) - {x}) | {(x - s) % p})
        if sum(A) % p or len(set(A) & {(p - a) % p for a in A}) < thr: continue
        n = len(A); rows = []
        for _ in range(60 * n):
            mask = [rng.random() < 0.5 for _ in range(n - 1)]
            part = sum(a for a, m in zip(A, mask) if m) % p
            # complete with last element if it fixes the sum
            if part == 0 and any(mask): rows.append([int(m) for m in mask] + [0])
            elif (part + A[-1]) % p == 0: rows.append([int(m) for m in mask] + [1])
        rows.append([1] * n)
        r = rank_mod(rows, p); tested += 1; full += (r == n - 1)
print(f"[Q2] sets with |A cap -A| >= (2p+4)/3 (p in 23..37): zero-sum relation rank = n-1 in {full}/{tested}")
