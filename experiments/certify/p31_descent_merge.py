"""p = 31 dense example: for each minimum atom C, construct a simple cycle of B = A \\ C by report AD's
algorithm (random core-free start -- exists since mu + nu < 2 -- then weighted boundary-swap descent),
then test whether THAT cycle absorbs C: cross-energy merge (E+F<bc), direct single-swap merge, triple Hall."""
import itertools, random
from blocker_core_check import zero_sum_splits, peel, contiguous
from triple_hall_check import hall_deficient
from p31_combination_test import A, p, verts, simple, merge_stats
rng = random.Random(5)

def descent(B):
    Bf = frozenset(B); core, order, pairs = peel(B, p)
    allsplits = [S if min(Bf) in S else Bf - S for S in zero_sum_splits(B, p)]
    n = len(B)
    # weights: removed splits get 2^i in peeling order; core splits get a weight above everything
    w = {S: 2 ** i for i, S in enumerate(order)}; big = 2 ** (len(order) + 1)
    for S in core: w[S] = big
    for _ in range(20000):                       # find a core-free start
        seq = rng.sample(B, n)
        if not any(contiguous(seq, S) for S in core): break
    else: return None, "no core-free start found"
    for _ in range(5000):
        bad = [S for S in allsplits if contiguous(seq, S)]
        if not bad: return seq, "ok"
        S = max(bad, key=lambda X: w[X]); k = len(S)
        pos = [i for i, x in enumerate(seq) if x in S]
        start = next(i for i in pos if seq[(i - 1) % n] not in S)
        seq = seq[start:] + seq[:start]
        cur = sum(w[X] for X in bad); best = None
        for a, b in ((k - 1, k), (0, n - 1)):
            s2 = seq[:]; s2[a], s2[b] = s2[b], s2[a]
            val = sum(w[X] for X in allsplits if contiguous(s2, X))
            if best is None or val < best[0]: best = (val, s2)
        if best[0] >= cur: return None, "descent stalled"
        seq = best[1]
    return None, "step limit"

atoms = [list(c) for c in itertools.combinations(A, 3) if sum(c) % p == 0]
tot = {"runs": 0, "simple": 0, "cert": 0, "merge": 0, "hall": 0}; fails = []
for C in atoms:
    B = [x for x in A if x not in C]
    for _ in range(10):
        seq, msg = descent(B); tot["runs"] += 1
        if seq is None: fails.append((C, msg)); continue
        assert simple(seq); tot["simple"] += 1
        cert = merge = False
        for cw in itertools.permutations(C):
            E, F, succ = merge_stats(seq, list(cw)); cert |= E + F < 36; merge |= succ > 0
        tot["cert"] += cert; tot["merge"] += merge; tot["hall"] += hall_deficient(verts(seq), seq, C, p)
print(f"[descent+merge] runs {tot['runs']}: descent produced a simple B-cycle {tot['simple']}; that cycle merge-certified "
      f"(E+F<bc) {tot['cert']}; single-swap merge exists {tot['merge']}; triple-Hall deficient {tot['hall']}; failures {fails[:5]}")
