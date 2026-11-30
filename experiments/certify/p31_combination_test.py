"""p = 31 dense example (Prop. 180 set): combine the deterministic tools.

Part 1 (per minimum atom C, |C| = 3): blocker core of B = A \\ C (report AD, exact).
Part 2: cross-energy merging (report AE, Thm 1): over sampled simple cycles of B and all orderings of C,
        does E + F < |B||C| certify a merge?  Also: does some cut pair actually merge (direct count)?
Part 3: triple-Hall certificate (report L, Thm 3) on the same B cycles.
Part 4: two-swap blocker extension on the 528-split core of A -- SAMPLED (heuristic, not a proof):
        a core split S is marked removable if, in every sampled arrangement with S bad, some sequence of
        at most two adjacent swaps destroys S and newly creates no split that is still alive.
"""
import itertools, random, sys
from collections import Counter
from blocker_core_check import zero_sum_splits, peel, mu_nu, contiguous
from triple_hall_check import hall_deficient

p = 31
A = [1, 4, 6, 9, 12, 13, 15, 17, 20, 21, 23, 24, 26, 28, 29]
rng = random.Random(31)

def verts(word):
    s = 0; V = []
    for x in word: V.append(s); s = (s + x) % p
    return V

def simple(word):
    V = verts(word); return len(set(V)) == len(word) and sum(word) % p == 0

def sample_cycles(B, k):
    out = set(); tries = 0
    while len(out) < k and tries < 400 * k:
        tries += 1; w = rng.sample(B, len(B))
        if simple(w):
            i = w.index(min(w)); out.add(tuple(w[i:] + w[:i]))
    return [list(w) for w in out]

def merge_stats(bw, cw):
    U = verts(bw); V = verts(cw); b, c = len(bw), len(cw)
    rU = Counter((y - x) % p for x in U for y in U if x != y)
    rV = Counter((y - x) % p for x in V for y in V if x != y)
    E = sum(rU[d] * rV[d] for d in rU)
    F = sum(rU[x] for x in cw) + sum(rV[x] for x in bw)
    succ = 0
    for i in range(b):
        Bw = bw[i:] + bw[:i]
        for j in range(c):
            Cw = cw[j:] + cw[:j]
            succ += simple(Bw[:-1] + [Cw[0], Bw[-1]] + Cw[1:])
    return E, F, succ

def part123(ncyc=400):
    atoms = [list(c) for c in itertools.combinations(A, 3) if sum(c) % p == 0]
    print(f"[atoms] {len(atoms)} minimum atoms (size 3)", flush=True)
    rows = []
    for C in atoms:
        B = [x for x in A if x not in C]
        core, order, pairs = peel(B, p)
        nspl = len(zero_sum_splits(B, p))
        mu, nu = mu_nu(B, core, pairs) if core else (0, 0)
        cyc = sample_cycles(B, ncyc)
        cert = direct = hall = 0
        for bw in cyc:
            best_cert = any_merge = False
            for cw in itertools.permutations(C):
                E, F, succ = merge_stats(bw, list(cw))
                best_cert |= (E + F < len(B) * 3); any_merge |= succ > 0
            cert += best_cert; direct += any_merge
            hall += hall_deficient(verts(bw), bw, C, p)
        rows.append((C, nspl, len(core), float(mu + nu), len(cyc), cert, direct, hall))
        print(f"  C={C}: B splits {nspl}, B core {len(core)} (mu+nu={float(mu+nu):.3f}); "
              f"B-cycles {len(cyc)}: merge-certified (E+F<bc) {cert}, some single-swap merge {direct}, "
              f"triple-Hall deficient {hall}", flush=True)
    return rows

def two_swap_probe(samples=60, maxS=None):
    core, order, pairs = peel(A, p)
    alive = set(core); n = len(A); Af = frozenset(A)
    canon = lambda S: S if min(Af) in S else Af - S
    removed = []; changed = True; rounds = 0
    while changed and rounds < 6:
        changed = False; rounds += 1
        for S in list(alive):
            ok_all = True
            for _ in range(samples):
                ps = rng.sample(sorted(S), len(S)); pc = rng.sample(sorted(Af - S), n - len(S))
                seq = ps + pc
                pre = {T for T in alive if T != S and contiguous(seq, T)}
                found = False
                moves1 = [(i, (i + 1) % n) for i in range(n)]
                for (a, b) in moves1:
                    s1 = seq[:]; s1[a], s1[b] = s1[b], s1[a]
                    if not contiguous(s1, S) and not any(contiguous(s1, T) and T not in pre for T in alive if T != S):
                        found = True; break
                    for (c, d) in moves1:
                        s2 = s1[:]; s2[c], s2[d] = s2[d], s2[c]
                        if not contiguous(s2, S) and not any(contiguous(s2, T) and T not in pre for T in alive if T != S):
                            found = True; break
                    if found: break
                if not found: ok_all = False; break
            if ok_all:
                alive.discard(S); removed.append(S); changed = True
        print(f"  [two-swap probe] round {rounds}: core size now {len(alive)}", flush=True)
    return len(core), len(alive)

if __name__ == "__main__":
    part123(int(sys.argv[1]) if len(sys.argv) > 1 else 300)
    if len(sys.argv) > 2 and sys.argv[2] == "twoswap":
        c0, c1 = two_swap_probe()
        print(f"[two-swap probe] core {c0} -> {c1} (sampled, heuristic)")
