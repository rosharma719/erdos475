"""Report AG: escape from the exceptional inverse-pair configuration.
(Ex1) p=17, a=1: U, B, W as stated; final ordering simple.
(Ex2) p=29, a=1: alternating, no simplicity-preserving adjacent swap; 3-edge reversal ordering simple.
(Thm) in constructed exceptional configurations, EVERY simplicity-preserving adjacent swap is followed by a
      successful wrap insertion; count rigid configurations (no such swap) and whether a reversal of three
      consecutive labels (or any block reversal) then allows insertion."""
import random
from inverse_pair_check import verts, simple, wrap_ok, any_placement
def labels(U, p): return [(U[(i + 1) % len(U)] - U[i]) % p for i in range(len(U))]
def alternating(U, a, p):
    Us = set(U); m = len(U); T = {u for u in U if (u + a) % p in Us}
    return 2 * len(T) == m and all((U[i] in T) != (U[(i + 1) % m] in T) for i in range(m))
def swaps(w, p):
    m = len(w); out = []
    for i in range(m):
        w2 = w[:]; w2[i], w2[(i + 1) % m] = w2[(i + 1) % m], w2[i]
        if simple(w2, p): out.append(w2)
    return out
# Ex1
p, a = 17, 1; U = [8, 15, 0, 12, 4, 1, 11, 9, 14, 5]; B = labels(U, p)
print("[Ex1] labels", B, "== stated:", B == [7, 2, 12, 9, 14, 10, 15, 5, 8, 3], "alternating:", alternating(U, a, p),
      "final simple:", simple([1, 8, 16, 3, 2, 7, 12, 9, 14, 10, 15, 5], p))
W = [(U[i - 1] + U[(i + 1) % 10] - U[i]) % p for i in range(10)]
print("[Ex1] W", W, "== stated:", W == [12, 10, 10, 9, 9, 14, 16, 16, 0, 0])
# Ex2
p, a = 29, 1; U = [3, 20, 23, 1, 19, 24, 6, 27, 11, 17, 26, 7, 0, 4, 16, 12]; B = labels(U, p)
print("[Ex2] labels == stated:", B == [17, 3, 7, 18, 5, 11, 21, 13, 6, 9, 10, 22, 4, 12, 25, 20], "alternating:", alternating(U, a, p),
      "wrap fails:", not wrap_ok(B, a, p), "simple adjacent swaps:", len(swaps(B, p)),
      "reversal ordering simple:", simple([28, 7, 1, 3, 17, 18, 5, 11, 21, 13, 6, 9, 10, 22, 4, 12, 25, 20], p))
# constructed configurations
rng = random.Random(11); n = thm_ok = thm_tot = rigid = rigid_rev3 = rigid_anyrev = 0
while n < 2000:
    p = rng.choice([17, 19, 23, 29, 31, 37, 41, 53]); h = rng.randint(3, min(8, (p - 3) // 4)); a = rng.randrange(1, p)
    T = rng.sample(range(p), h); H = [(t + a) % p for t in T]
    if len(set(T) | set(H)) != 2 * h: continue
    oh = rng.sample(H, h); U = []
    for t, x in zip(T, oh): U += [t, x]
    m = 2 * h; w = labels(U, p)
    if 0 in w or len(set(w)) != m or a in w or (p - a) % p in w: continue
    Us = set(U)
    if sum(1 for u in U if (u + a) % p in Us) != h or wrap_ok(w, a, p): continue
    n += 1; sw = swaps(w, p)
    for w2 in sw:
        thm_tot += 1; thm_ok += wrap_ok(w2, a, p)
    if not sw:
        rigid += 1
        r3 = any(simple(w[:i] + w[i:i + 3][::-1] + w[i + 3:], p) and any_placement(w[:i] + w[i:i + 3][::-1] + w[i + 3:], a, p) for i in range(m - 2))
        rigid_rev3 += r3
        ra = r3 or any(simple(w[:i] + w[i:j][::-1] + w[j:], p) and any_placement(w[:i] + w[i:j][::-1] + w[j:], a, p) for i in range(m) for j in range(i + 2, m + 1))
        rigid_anyrev += ra
print(f"[Thm] exceptional configs {n}: after each simplicity-preserving adjacent swap, wrap insertion works {thm_ok}/{thm_tot}")
print(f"[rigid] configs with no simplicity-preserving adjacent swap: {rigid}; rescued by a 3-label reversal: {rigid_rev3}; by some block reversal: {rigid_anyrev}")
