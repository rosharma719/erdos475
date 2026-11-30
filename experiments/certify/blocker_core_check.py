"""Report AD: singleton-conflict blocker core.

(T1/T2) brute force: a boundary swap of a bad split S creates a split T only if some intersection cell is a
        singleton; distinct splits share at most one singleton cell (inverse-free zero-sum sets).
(T4)    compatibility formula (1)/(2) vs brute force over all arrangements realizing S, small n.
(T5/T6) peeling census over all inverse-free zero-sum subsets of F_p^*, p <= 19 (core empty / core mu < 1 /
        combined mu + nu < 2), and the dense p = 31 example.
(desc)  run the weighted descent of Theorem 5 from random orderings for sets with empty core and check
        that it terminates in a simple ordering.
"""
import itertools, random, sys
from fractions import Fraction
from math import comb, factorial

def zero_sum_splits(A, p):
    A = list(A); n = len(A); a0 = A[0]; rest = A[1:]; out = []
    for r in range(0, n - 1):
        for c in itertools.combinations(rest, r):
            S = frozenset((a0,) + c)
            if len(S) < n and sum(S) % p == 0: out.append(S)
    return out  # each split represented by its side containing A[0]

def contiguous(seq, T):
    n = len(seq); pos = sorted(i for i, x in enumerate(seq) if x in T)
    if not pos or len(pos) == n: return False
    gaps = sum(1 for i in range(len(pos)) if (pos[(i + 1) % len(pos)] - pos[i]) % n != 1)
    return gaps == 1

def is_bad(seq, splits):
    return [S for S in splits if contiguous(seq, S)]

def neighbor_rep(S, T, A):
    """return (x, R, side_of_x) with T or its complement = {x} u R, x in one side of S, R in the other; else None"""
    A = frozenset(A); Sc = A - S
    for TT in (T, A - T):
        for side, other in ((S, Sc), (Sc, S)):
            inter = TT & side
            if len(inter) == 1 and TT - inter <= other:
                return (next(iter(inter)), frozenset(TT - inter), side)
    return None

def compat_formula(S, T, U, A):
    A = frozenset(A); Sc = A - S
    rt = neighbor_rep(S, T, A); ru = neighbor_rep(S, U, A)
    if rt is None or ru is None: return False
    x, R, sx = rt; y, Q, sy = ru
    if x == y: return False
    if sx == sy:
        m = len(A - sx)
        return len(R & Q) == max(0, len(R) + len(Q) - (m - 2))
    return (y not in R) and (x not in Q)

def compat_brute(S, T, U, A):
    A = frozenset(A); Sc = sorted(A - S); Ss = sorted(S)
    for ps in itertools.permutations(Ss):
        for pc in itertools.permutations(Sc):
            seq = list(ps) + list(pc); n = len(seq); k = len(ps)
            s1 = seq[:]; s1[k - 1], s1[k] = s1[k], s1[k - 1]          # swap across boundary s_k | b_1
            s2 = seq[:]; s2[0], s2[n - 1] = s2[n - 1], s2[0]          # swap across boundary b_m | s_1
            preT, preU = contiguous(seq, T), contiguous(seq, U)          # count only NEWLY created splits
            a1T, a1U = contiguous(s1, T) and not preT, contiguous(s1, U) and not preU
            a2T, a2U = contiguous(s2, T) and not preT, contiguous(s2, U) and not preU
            if (a1T and a2U) or (a1U and a2T): return True
    return False

def inverse_free_zero_sum_sets(p):
    reps = list(range(1, (p - 1) // 2 + 1))
    for choice in itertools.product((0, 1, 2), repeat=len(reps)):
        A = [r if c == 1 else p - r for r, c in zip(reps, choice) if c]
        if A and sum(A) % p == 0: yield A

def peel(A, p, splits=None):
    if splits is None: splits = zero_sum_splits(A, p)
    A = frozenset(A)
    canon = lambda S: S if min(A) in S else A - S
    splits = [canon(S) for S in splits]
    nb = {S: [T for T in splits if T != S and neighbor_rep(S, T, A)] for S in splits}
    pairs = {S: [(T, U) for T, U in itertools.combinations(nb[S], 2) if compat_formula(S, T, U, A)] for S in splits}
    alive = set(splits); order = []
    changed = True
    while changed:
        changed = False
        for S in list(alive):
            if not any(T in alive and U in alive for T, U in pairs[S]):
                alive.discard(S); order.append(S); changed = True
    return alive, order, pairs

def mu_nu(A, core, pairs):
    A = frozenset(A); n = len(A); mu = Fraction(0); nu = Fraction(0)
    for S in core:
        k = len(S); m = n - k
        pb = Fraction(n, comb(n, k)); mu += pb
        for T, U in pairs[S]:
            if T not in core or U not in core: continue
            x, R, sx = neighbor_rep(S, T, A); y, Q, sy = neighbor_rep(S, U, A)
            if sx == sy:
                kk = len(sx); mm = n - kk; r, q, o = len(R), len(Q), len(R & Q)
                pr = Fraction(2 * factorial(o) * factorial(r - o) * factorial(q - o) * factorial(mm - r - q + o), kk * (kk - 1) * factorial(mm))
            else:
                kk = len(sx); mm = n - kk; r, q = len(R), len(Q)
                # report formula (5): 2 / (k m C(m-1, r) C(k-1, q)), r = |R| (R in the side of size m), q = |Q|
                pr = Fraction(2, kk * mm * comb(mm - 1, r) * comb(kk - 1, q))
            nu += pb * pr
    return mu, nu

def check_local(trials=3000, seed=7):
    rng = random.Random(seed); t1 = t1b = t2 = t2b = tested = agree = 0
    for _ in range(trials):
        p = rng.choice([13, 17, 19, 23]); n = rng.randint(6, 9)
        A = rng.sample(range(1, p), n - 1); last = (-sum(A)) % p
        if last == 0 or last in A: continue
        A.append(last)
        if any((p - a) % p in A for a in A): continue
        splits = zero_sum_splits(A, p)
        if len(splits) < 2: continue
        Af = frozenset(A)
        for S in splits[:4]:
            others = [T for T in splits if T != S]
            # T1: brute force a few arrangements
            Sc = sorted(Af - S)
            for _ in range(20):
                ps = rng.sample(sorted(S), len(S)); pc = rng.sample(Sc, len(Sc)); seq = ps + pc; k = len(ps)
                s1 = seq[:]; s1[k - 1], s1[k] = s1[k], s1[k - 1]
                for T in others:
                    if contiguous(s1, T) and not contiguous(seq, T):   # newly created only
                        t1 += 1; t1b += neighbor_rep(S, T, Af) is None
            for T in others:
                cells = [len(S & T), len(S - T), len(T - S), len(Af - S - T)]
                t2 += 1; t2b += sum(1 for c in cells if c == 1) > 1
            nbs = [T for T in others if neighbor_rep(S, T, Af)]
            for T, U in itertools.combinations(nbs, 2):
                if len(A) > 8: continue
                tested += 1; agree += compat_formula(S, T, U, A) == compat_brute(S, T, U, A)
    print(f"[T1] created splits lacking a singleton cell: {t1b}/{t1}; [T2] split pairs with >1 singleton cell: {t2b}/{t2}")
    print(f"[T4] compatibility formula vs brute force: {agree}/{tested}", flush=True)

def census(plist):
    for p in plist:
        tot = empty = mu1 = comb_ok = 0
        for A in inverse_free_zero_sum_sets(p):
            tot += 1
            core, order, pairs = peel(A, p)
            if not core: empty += 1; mu1 += 1; comb_ok += 1; continue
            mu, nu = mu_nu(A, core, pairs)
            mu1 += mu < 1; comb_ok += (mu < 1) or (mu + nu < 2)
        print(f"[census] p={p}: sets {tot}, empty core {empty}, core mu<1 {mu1}, combined {comb_ok}", flush=True)

def descent_check(trials=3000, seed=3):
    rng = random.Random(seed); ok = tot = 0
    for _ in range(trials):
        p = rng.choice([19, 23, 29, 31]); n = rng.randint(8, 13)
        A = rng.sample(range(1, p), n - 1); last = (-sum(A)) % p
        if last == 0 or last in A or any((p - a) % p in A + [last] for a in A + [last]): continue
        A.append(last); Af = frozenset(A)
        core, order, pairs = peel(A, p)
        if core: continue
        canon = lambda S: S if min(Af) in S else Af - S
        w = {S: 2 ** i for i, S in enumerate(order)}
        splits = list(w)
        seq = rng.sample(A, n); steps = 0
        while True:
            bad = [S for S in splits if contiguous(seq, S)]
            if not bad: break
            S = max(bad, key=lambda X: w[X])
            # rotate so S is the leading block
            pos = [i for i, x in enumerate(seq) if x in S]
            start = next(i for i in pos if seq[(i - 1) % n] not in S)
            seq = seq[start:] + seq[:start]; k = len(S)
            cur = sum(w[X] for X in bad); best = None
            for sw in ((k - 1, k), (0, n - 1)):
                s2 = seq[:]; s2[sw[0]], s2[sw[1]] = s2[sw[1]], s2[sw[0]]
                val = sum(w[X] for X in splits if contiguous(s2, X))
                if best is None or val < best[0]: best = (val, s2)
            if best[0] >= cur: break
            seq = best[1]; steps += 1
            if steps > 10000: break
        tot += 1
        s = 0; vs = set(); simple = True
        for x in seq:
            s = (s + x) % p
            if s in vs: simple = False
            vs.add(s)
        ok += simple
    print(f"[descent] empty-core sets: weighted descent ended in a simple ordering {ok}/{tot}")

if __name__ == "__main__":
    check_local()
    descent_check()
    census([7, 11, 13, 17, 19])
    A = [1, 4, 6, 9, 12, 13, 15, 17, 20, 21, 23, 24, 26, 28, 29]
    core, order, pairs = peel(A, 31)
    mu, nu = mu_nu(A, core, pairs)
    print(f"[p31] splits {len(zero_sum_splits(A, 31))}, core size {len(core)}, mu = {mu} = {float(mu):.7f}, nu = {float(nu):.6f}")
