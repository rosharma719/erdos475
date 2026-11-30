"""Report J follow-up: start from a greedy low-collision ordering instead of a
uniform one, then apply one round of unrestricted 2-SAT repair (Theorem 2)."""
import random, sys
from unrestricted_repair_check import rand_tuple, verts, alts, repair_2sat

def greedy_order(A, p, rng):
    rem = list(A); rng.shuffle(rem); used = {0}; s = 0; out = []
    while rem:
        # pick a random remaining label whose partial sum is new (last step is forced to 0)
        cand = [k for k, x in enumerate(rem) if (s + x) % p not in used] if len(rem) > 1 else [0]
        k = rng.choice(cand) if cand else rng.randrange(len(rem))
        x = rem.pop(k); s = (s + x) % p; used.add(s); out.append(x)
    return out

def run(p, n, trials, seed=0):
    rng = random.Random(seed); ok = coll = 0
    for _ in range(trials):
        A = rand_tuple(p, n, rng)
        a = greedy_order(A, p, rng)
        v = verts(a, p); w = alts(v, p)
        coll += n - len(set(v))
        ok += repair_2sat(v, w)
    print(f"p={p} n={n} dens={n/p:.2f}: greedy+repair {ok}/{trials}, mean collisions {coll/trials:.1f}", flush=True)

if __name__ == "__main__":
    for p, ns, T in ((1009, (300, 400, 500, 600, 700, 800), 100), (5003, (1500, 2000, 2500, 3000), 30), (10007, (3000, 4000, 5000), 15)):
        for n in ns: run(p, n, T)
