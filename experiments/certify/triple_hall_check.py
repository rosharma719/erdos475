"""Checks for incoming report L (triple Hall absorption, type potential, marker count).

Triple atom C = {a,b,c} (minimum atom, size 3), simple complement cycle B with
vertex set V.  P_y = {x in C : y+x not in V}, M_y = {x in C : y-x not in V}.
"""
import itertools, random, sys
from math import comb
from gap_absorption_check import vertices, cut_successes, min_atom_size, rand_zero_sum

# ---------------- type-level statements (64 types) ----------------
ROLES = (0, 1, 2)  # abstract atom elements
SUBSETS = [frozenset(s) for r in range(4) for s in itertools.combinations(ROLES, r)]
TYPES = [(P, M) for P in SUBSETS for M in SUBSETS]


def good(Ty, Tz):
    Py, My = Ty; Pz, Mz = Tz
    return any(a != c and a in Py and c in Mz and (a in Pz or c in My) for a in ROLES for c in ROLES)


def h(T):
    P, M = T
    if not M: return 2
    if not P: return 1
    if P == M and len(P) == 1: return 1
    return 0


def type_checks():
    bad = [(T, U) for T in TYPES for U in TYPES if not good(T, U)]
    w = lambda T: len(T[0]) + len(T[1])
    slack = {(T, U): 4 - w(T) + h(U) - h(T) for T, U in bad}
    neg = [e for e, s in slack.items() if s < 0]
    zero = [e for e, s in slack.items() if s == 0]
    # SCCs of zero-slack graph
    adj = {T: [] for T in TYPES}
    for T, U in zero: adj[T].append(U)
    def reach(s):
        seen = {s}; st = [s]
        while st:
            u = st.pop()
            for v in adj[u]:
                if v not in seen: seen.add(v); st.append(v)
        return seen
    R = {T: reach(T) for T in TYPES}
    sccs = {frozenset(U for U in R[T] if T in R[U]) for T in TYPES}
    nontriv = [S for S in sccs if len(S) > 1 or any(T in adj[T] for T in S)]
    full = frozenset(ROLES)
    crit = {(frozenset(), full), (full, full), (full, frozenset())}
    # longest path through noncritical types in condensed DAG (count noncritical vertices)
    comp = {}
    for S in sccs:
        for T in S: comp[T] = S
    from functools import lru_cache
    @lru_cache(None)
    def longest(S):
        own = 0 if S & crit else len(S)
        best = 0
        for T in S:
            for U in adj[T]:
                if comp[U] != S: best = max(best, longest(comp[U]))
        return own + best
    maxnc = max(longest(S) for S in sccs)
    print(f"[Thm4] bad transitions {len(bad)}, zero-slack {len(zero)}, negative slack {len(neg)}")
    print(f"[Thm4] nontrivial zero-slack SCCs: {[sorted((tuple(sorted(P)), tuple(sorted(M))) for P, M in S) for S in nontriv]}")
    print(f"[Thm4] max noncritical types on a zero-slack path: {maxnc}")
    # Theorem 5 type-level: L -> R edges always good
    def inL(T):
        P, M = T
        return any(a != c and a in P and c in M for a in ROLES for c in ROLES) or (not M and False)
    return bad


def L_member(P, M):
    return any(a != c and a in P and c in M for a in ROLES for c in ROLES)


def R_member(P, M):
    full = frozenset(ROLES)
    return (M == full and len(P) > 0) or (len(M) == 2 and M <= P)


# ---------------- instance-level ----------------
def types_of(V, C, p):
    Vs = set(V)
    return {y: (frozenset(i for i, x in enumerate(C) if (y + x) % p not in Vs),
                frozenset(i for i, x in enumerate(C) if (y - x) % p not in Vs)) for y in V}


def edge_good_instance(y, z, C, Vs, p):
    """direct check of Theorem 2 over all role assignments: some ordering (a,b,c) of C"""
    for a, b, c in itertools.permutations(C):
        for new in ({(y + a) % p, (z + a) % p, (z - c) % p}, {(y + a) % p, (y - c) % p, (z - c) % p}):
            if not (new & Vs):
                return True
    return False


def hall_deficient(V, B, C, p):
    Vs = set(V); Bs = set(B)
    adj = {y: [z for z in V if z != y and (z - y) % p in Bs and not edge_good_instance(y, z, C, Vs, p)] for y in V}
    match = {}
    def aug(u, seen):
        for v in adj[u]:
            if v in seen: continue
            seen.add(v)
            if v not in match or aug(match[v], seen):
                match[v] = u; return True
        return False
    size = sum(aug(u, set()) for u in V)
    return size < len(V)


def first_simple_cycle(B, p, limit=200000):
    B = sorted(B); m = len(B); used = [False] * m; seq = []; seen = {0}; cnt = [0]
    def rec(s):
        cnt[0] += 1
        if cnt[0] > limit: return None
        if len(seq) == m: return list(seq)
        for i in range(m):
            if used[i]: continue
            t = (s + B[i]) % p
            if len(seq) == m - 1:
                if t != 0: continue
            elif t in seen: continue
            used[i] = True; seq.append(B[i]); seen.add(t)
            r = rec(t)
            if r: return r
            used[i] = False; seq.pop(); seen.discard(t)
        return None
    return rec(0)


def instance_checks(trials=4000, seed=11):
    rng = random.Random(seed)
    n2 = bad2 = 0; n42 = bad42 = 0; n41 = bad41 = 0; n5 = bad5 = 0; nh = hd = 0; fails = 0; nfirst = 0
    for _ in range(trials):
        p = rng.choice([23, 29, 31, 37, 41, 43])
        n = rng.randint(7, 16)
        A = rand_zero_sum(p, n, rng)
        if any((-x) % p in A for x in A): continue          # inverse-free
        if min_atom_size(A, p, 3) != 3: continue
        triples = [S for S in itertools.combinations(A, 3) if sum(S) % p == 0]
        C = list(rng.choice(triples)); B = [x for x in A if x not in C]
        b = first_simple_cycle(B, p) if rng.random() < 0.5 else None
        if b is None:
            for _ in range(3000):
                bb = B[:]; rng.shuffle(bb); V = vertices(bb, p)
                if len(set(V)) == len(V): b = bb; break
        else:
            nfirst += 1
        if b is None: continue
        V = vertices(b, p); Vs = set(V); m = len(b)
        T = types_of(V, C, p)
        # Theorem 2 vs brute force, per edge
        ok_cycle = False
        prev = [V[-1]] + V[:-1]   # y = vertex before edge j
        for j in range(m):
            y, z = prev[j], V[j]
            brute = any(cut_successes(b, list(o), p, j) for o in itertools.permutations(C))
            crit = any(good_roles(T[y], T[z], C, perm) for perm in itertools.permutations(range(3)))
            n2 += 1; bad2 += brute != crit
            ok_cycle |= brute
        E = 2 * sum(len(Vs & {(v + x) % p for v in V}) for x in C)
        full = frozenset(range(3)); crit_t = {(frozenset(), full), (full, full), (full, frozenset())}
        t = sum(1 for y in V if T[y] not in crit_t)
        if not ok_cycle:
            fails += 1
            n42 += 1; bad42 += E <= 2 * m
            n41 += 1; bad41 += E < 2 * m + t / 3
        L = sum(L_member(*T[y]) for y in V); R = sum(R_member(*T[y]) for y in V)
        if L + R > m:
            n5 += 1; bad5 += not ok_cycle
        nh += 1; hd += hall_deficient(V, b, C, p)
    print(f"[Thm2] criterion vs brute force per edge: {n2 - bad2}/{n2}")
    print(f"[Cor4.2/4.1] on {fails} totally failing cycles: E<=2m violations {bad42}, E<2m+t/3 violations {bad41}")
    print(f"[Thm5] |L|+|R|>m cycles: {n5}, of which non-absorbing {bad5}")
    print(f"[Hall] label-aware Hall deficiency: {hd}/{nh} cycles ({nfirst} were first-DFS cycles)")


def good_roles(Ty, Tz, C, perm):
    # Theorem 2 with roles: types are indexed by position in C; perm assigns (a,b,c)
    a, _, c = perm
    Py, My = Ty; Pz, Mz = Tz
    return a in Py and c in Mz and (a in Pz or c in My)


def exceptional():
    p = 31; C = [12, 21, 29]; B = [1, 13, 6, 23, 17, 26, 9, 20, 4, 15, 24, 28]
    V = vertices(B, p); Vs = set(V)
    assert sorted(V) == [0, 1, 2, 3, 10, 12, 14, 20, 22, 24, 26, 29]
    cycles = []
    def rec(s, rem, path):
        if not rem:
            if s == 0: cycles.append(list(path))
            return
        for x in set(rem):
            t = (s + x) % p
            if (t in Vs) and (t not in path_v or (t == 0 and len(rem) == 1)):
                path.append(x); path_v.add(t); r2 = list(rem); r2.remove(x)
                rec(t, r2, path); path.pop(); path_v.discard(t)
    path_v = {0}  # root visited; may only return at the end
    rec(0, B, [])
    cycles = [c for c in cycles if len(set(vertices(c, p))) == len(c)]  # backtracking may reopen 0; keep simple ones
    print(f"[exc] simple Hamiltonian cycles on V from 0 using B's labels once: {len(cycles)}; original among them: {B in cycles}")
    print(f"[exc] Hall deficient: {hall_deficient(V, B, C, p)}")


def descent_check(trials=3000, seed=5):
    """Theorem 1, n = 2k+1 case: from an ordering with a bad k-window, one of the two
    boundary swaps strictly decreases the number of bad k-windows."""
    rng = random.Random(seed); tested = viol = 0
    for _ in range(trials):
        p = rng.choice([13, 17, 19, 23, 29, 31])
        k = rng.randint(2, 5); n = 2 * k + 1
        if n > p - 3: continue
        A = rand_zero_sum(p, n, rng)
        if min_atom_size(A, p, k) != k: continue
        a = A[:]; rng.shuffle(a)
        def badw(s):
            return [i for i in range(n) if sum(s[(i + t) % n] for t in range(k)) % p == 0]
        bw = badw(a)
        if not bw: continue
        i = bw[0]; tested += 1; cur = len(bw)
        s1 = a[:]; s1[(i - 1) % n], s1[i] = s1[i], s1[(i - 1) % n]           # swap u <-> a_1
        j = (i + k - 1) % n
        s2 = a[:]; s2[j], s2[(j + 1) % n] = s2[(j + 1) % n], s2[j]          # swap a_k <-> v
        if not (len(badw(s1)) < cur or len(badw(s2)) < cur): viol += 1
    print(f"[Thm1] n=2k+1 boundary-swap descent: {tested - viol}/{tested}")


def marker_count(alpha=0.25, nmax=80):
    """Theorem 6: compare M(n, alpha n) with dim(R_n)_n / (2n) (crude dihedral share)."""
    for n in range(10, nmax + 1, 10):
        poly = [1]
        for j in range(1, n + 1):
            new = [0] * (len(poly) + j - 1)
            for d, cf in enumerate(poly):
                if d > n: break
                for e in range(j):
                    if d + e <= n: new[d + e] += cf
            poly = new[:n + 1]
        dim = poly[n]
        r = int(alpha * n)
        M = sum(comb(n, s) * comb(n - 1, s - 1) for s in range(1, r + 1))
        print(f"[Thm6] n={n}: dim(R_n)_n={dim:.3e}, dim/2n={dim/(2*n):.3e}, M(n,{r})={M:.3e}, ratio M/(dim/2n)={M/(dim/(2*n)):.3e}")


if __name__ == "__main__":
    type_checks()
    exceptional()
    descent_check()
    instance_checks()
    marker_count()
