"""Checks for incoming report P (author's 'Report M'): balanced greedy + degree-three templates.

(M4) chain replacement of a degree-d slot by d slots + (d-1) fixed pairs is matching-equivalent
     under every deletion of ell flexible pairs (exhaustive on random small templates).
(M5) degree-two impossibility: exhaustive search over small templates with max slot degree 2
     for one robust against all ell-deletions (2 <= ell < |X|).
(M1) support-preserving balancing Q_ij = P_ij (1 + v_j - (Pv)_i) with (I-H)v = b,
     H = C^{-1} P^T P, b_j = (1-c_j)/c_j: on restricted Cayley walks, check row/column sums,
     entrywise ratio, and compressed spectral norm.
"""
import itertools, random
import numpy as np


def perfect(slots_adj, pairs):
    """slots_adj: list of lists of pair ids; perfect bijection slots <-> pairs?"""
    if len(slots_adj) != len(pairs): return False
    pairs = set(pairs); match = {}
    def aug(s, seen):
        for q in slots_adj[s]:
            if q not in pairs or q in seen: continue
            seen.add(q)
            if q not in match or aug(match[q], seen):
                match[q] = s; return True
        return False
    return all(aug(s, set()) for s in range(len(slots_adj)))


def chain_transform(slots_adj, next_id):
    new_adj = []
    for nb in slots_adj:
        d = len(nb)
        if d <= 1:
            new_adj.append(list(nb)); continue
        B = list(range(next_id, next_id + d - 1)); next_id += d - 1
        for j in range(d):
            adj = [nb[j]]
            if j - 1 >= 0: adj.append(B[j - 1])
            if j < d - 1: adj.append(B[j])
            new_adj.append(adj)
    return new_adj, next_id


def check_m4(trials=400, seed=1):
    rng = random.Random(seed); tested = agree = robust_found = 0; maxdeg = 0
    for _ in range(trials):
        nflex = rng.randint(3, 6); nfixed = rng.randint(0, 3); ell = rng.randint(1, min(2, nflex - 1))
        X = list(range(nflex)); Y = list(range(nflex, nflex + nfixed))
        nslots = nflex + nfixed - ell
        if nslots <= 0: continue
        adj = [sorted(rng.sample(X + Y, rng.randint(1, min(5, nflex + nfixed)))) for _ in range(nslots)]
        new_adj, nid = chain_transform(adj, nflex + nfixed)
        maxdeg = max(maxdeg, max(len(a) for a in new_adj))
        newfixed = list(range(nflex + nfixed, nid))
        rob = True
        for D in itertools.combinations(X, ell):
            rem = [x for x in X if x not in D] + Y
            o = perfect(adj, rem); n = perfect(new_adj, rem + newfixed)
            tested += 1; agree += (o == n); rob &= o
        robust_found += rob
    print(f"[M4] matching-equivalence under deletions: {agree}/{tested}; robust templates among samples: {robust_found}; max new slot degree {maxdeg}")


def check_m5(max_pairs=5):
    """exhaustive: templates with flexible X (no fixed pairs needed? allow fixed), slot degree <= 2."""
    found = 0; checked = 0
    for nflex in range(3, max_pairs + 1):
        for nfixed in range(0, 2):
            P = list(range(nflex + nfixed))
            for ell in range(2, nflex):
                nslots = nflex + nfixed - ell
                cands = [(a,) for a in P] + list(itertools.combinations(P, 2))
                for slots in itertools.combinations_with_replacement(cands, nslots):
                    checked += 1
                    adj = [list(s) for s in slots]
                    if all(perfect(adj, [x for x in P if x not in D]) for D in itertools.combinations(range(nflex), ell)):
                        found += 1
    print(f"[M5] degree<=2 templates checked: {checked}; robust ones found (should be 0): {found}")


def check_m1(trials=30, seed=2):
    rng = random.Random(seed); res = []
    for _ in range(trials):
        p = rng.choice([101, 151, 211]); r = int(rng.uniform(0.2, 0.5) * p); f = int(rng.uniform(0.4, 0.8) * p)
        R = rng.sample(range(1, p), r); W = sorted(rng.sample(range(p), f)); idx = {w: i for i, w in enumerate(W)}
        m = len(W); A = np.zeros((m, m))
        for i, y in enumerate(W):
            for a in R:
                z = (y + a) % p
                if z in idx: A[i, idx[z]] = 1
        if (A.sum(1) == 0).any(): continue
        P = A / A.sum(1, keepdims=True); c = P.sum(0)
        if (c == 0).any(): continue
        H = np.diag(1 / c) @ P.T @ P; b = (1 - c) / c
        v = np.linalg.lstsq(np.eye(m) - H, b, rcond=None)[0]
        Q = P * (1 + v[None, :] - (P @ v)[:, None])
        Pi = np.eye(m) - np.ones((m, m)) / m
        ratio = Q[P > 0] / P[P > 0]
        tau = np.abs(c - 1).max()
        res.append((p, m, tau, np.abs(Q.sum(1) - 1).max(), np.abs(Q.sum(0) - 1).max(), ratio.min(), ratio.max(),
                    np.linalg.norm(Pi @ P @ Pi, 2), np.linalg.norm(Pi @ Q @ Pi, 2)))
    for r_ in res[:8]:
        print("[M1] p=%d m=%d tau=%.3f rowerr=%.1e colerr=%.1e Q/P in [%.3f,%.3f] |PiPPi|=%.3f |PiQPi|=%.3f" % r_)
    ok = sum(1 for r_ in res if r_[3] < 1e-8 and r_[4] < 1e-8 and r_[5] >= 0.5 and r_[6] <= 1.5)
    print(f"[M1] doubly stochastic with Q/P in [1/2,3/2]: {ok}/{len(res)}; max tau {max(r_[2] for r_ in res):.3f}")


if __name__ == "__main__":
    check_m4(); check_m5(); check_m1()
