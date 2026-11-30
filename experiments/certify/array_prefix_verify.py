#!/usr/bin/env python3
"""Verify claims on split-breaking prefixes (Lemma 142, Theorems 143/147/148)
from the array-prefix research report.  Exact integer / modular arithmetic only.

Claims:
 1. Lemma 142 (min cyclic transitions over completions) + "every completion simple
    iff all minima >= 4", brute force on random balanced sets.
 2. Numerical 3x3 array: count split-breaking ordered prefixes, lengths 1..5.
 3. Worked example mod 211.
 4. Theorem 143: symbolic 4-packing search over the generic array.
 5. Theorem 148 criterion vs exhaustive completions.
 6. Multi-array sets mod 10007: rearrangeability.
"""
import itertools, random, sys
from collections import Counter

random.seed(475)
OUT = []
def log(*a):
    s = " ".join(str(x) for x in a)
    print(s); OUT.append(s)
VERDICT = {}

# ---------------------------------------------------------------- helpers
def cyc_vertices(order, p):
    s, v = 0, [0]
    for x in order[:-1]:
        s = (s + x) % p; v.append(s)
    return v

def is_simple(order, p):
    v = cyc_vertices(order, p)
    return len(set(v)) == len(v)

def cyc_transitions(order, Z):
    e = [x in Z for x in order]
    n = len(e)
    return sum(e[i] != e[(i + 1) % n] for i in range(n))

def lemma142(prefix, R, Z):
    e = [x in Z for x in prefix]
    t = sum(e[i] != e[i + 1] for i in range(len(e) - 1))
    if e[0] != e[-1]:
        return t + 1
    opp = not e[0]
    if any((r in Z) == opp for r in R):
        return t + 2
    return t

def zero_sum_proper(B, p):
    B = list(B); n = len(B); res = []
    for m in range(1, 2 ** n - 1):
        Z = frozenset(B[i] for i in range(n) if m >> i & 1)
        if sum(Z) % p == 0:
            res.append(Z)
    return res

def random_balanced(p, n):
    while True:
        S = random.sample(range(1, p), n - 1)
        last = (-sum(S)) % p
        if last != 0 and last not in S:
            return S + [last]

# ---------------------------------------------------------------- claim 1
def claim1():
    log("=== Claim 1: Lemma 142 brute force ===")
    trials = fails = eqfails = 0
    for p in (11, 13, 17):
        for n in range(3, 9):
            for _ in range(25 if n <= 7 else 8):
                B = random_balanced(p, n)
                Zs = zero_sum_proper(B, p)
                for l in range(1, n + 1):
                    for _ in range(3):
                        pre = random.sample(B, l)
                        R = [x for x in B if x not in pre]
                        comps = [pre + list(q) for q in itertools.permutations(R)]
                        mins = []
                        for Z in Zs:
                            m = min(cyc_transitions(c, Z) for c in comps)
                            f = lemma142(pre, R, Z)
                            trials += 1
                            if m != f:
                                fails += 1
                                if fails <= 5:
                                    log("  FAIL", p, B, pre, sorted(Z), m, f)
                            mins.append(f)
                        allsimple = all(is_simple(c, p) for c in comps)
                        if allsimple != all(m >= 4 for m in mins):
                            eqfails += 1
                            log("  EQUIV FAIL", p, B, pre)
    log(f"  (prefix,Z) comparisons: {trials}, formula mismatches: {fails}, "
        f"equivalence mismatches: {eqfails}")
    VERDICT[1] = "PASS" if fails == eqfails == 0 else "FAIL"

# ---------------------------------------------------------------- array
ROWS = [[1, 3, -4], [8, 20, -28], [-9, -23, 32]]
CELLS = [x for r in ROWS for x in r]          # cell k (1..9) -> CELLS[k-1]
SPLITS = [frozenset({1, 2, 3}), frozenset({4, 5, 6}), frozenset({7, 8, 9}),
          frozenset({1, 4, 7}), frozenset({2, 5, 8}), frozenset({3, 6, 9})]
SPLIT_NAMES = ["R1", "R2", "R3", "C1", "C2", "C3"]
ALLC = frozenset(range(1, 10))

def split_mins(prefix):
    R = [c for c in ALLC if c not in prefix]
    return tuple(lemma142(list(prefix), R, Z) for Z in SPLITS)

def breaking_prefixes(l):
    return [P for P in itertools.permutations(range(1, 10), l)
            if all(m >= 4 for m in split_mins(P))]

def claim2():
    log("=== Claim 2: numerical array split-breaking prefixes ===")
    assert all(sum(r) == 0 for r in ROWS)
    assert all(sum(ROWS[i][j] for i in range(3)) == 0 for j in range(3))
    counts = [len(breaking_prefixes(l)) for l in range(1, 6)]
    log("  counts for lengths 1..5:", counts, "(claimed [0,0,0,0,936])")
    m = split_mins((1, 2, 6, 7, 3))
    log("  prefix (1,2,6,7,3) mins (R1,R2,R3;C1,C2,C3):", m)
    VERDICT[2] = "PASS" if counts == [0, 0, 0, 0, 936] and m == (4,) * 6 else "FAIL"

# ---------------------------------------------------------------- claim 3
def claim3():
    log("=== Claim 3: example mod 211 ===")
    p = 211
    C = [40, 50, -90]
    labels = C + CELLS
    order = [40, 50, 1, -90, 3, -28, -9, -4, 8, 20, -23, 32]
    perm = sorted(order) == sorted(labels)
    v = cyc_vertices(order, p)
    claimed = [0, 40, 90, 91, 1, 4, 187, 178, 174, 182, 202, 179]
    log("  permutation of labels:", perm, "; sum mod p:", sum(order) % p)
    log("  labels distinct nonzero mod p:", len({x % p for x in labels}) == 12 and all(x % p for x in labels))
    log("  vertices:", v, "distinct:", len(set(v)) == 12, "match claimed:", v == claimed)
    # min zero-sum subsets of the 12 labels
    L = [x % p for x in labels]
    minsize = None; minsets = []
    for k in range(1, 13):
        for S in itertools.combinations(range(12), k):
            if sum(L[i] for i in S) % p == 0:
                minsets.append([labels[i] for i in S])
        if minsets:
            minsize = k; break
    log(f"  minimum zero-sum subset size = {minsize}; all of that size: {minsets}")
    Cmin = sorted(C) in [sorted(s) for s in minsets]
    # zero-sum subsets of the array cells mod 211
    zs = []
    for m in range(1, 2 ** 9 - 1):
        S = frozenset(k for k in range(1, 10) if m >> (k - 1) & 1)
        if sum(CELLS[k - 1] for k in S) % p == 0:
            zs.append(S)
    expected = set(SPLITS) | {ALLC - s for s in SPLITS}
    log(f"  array proper zero-sum subsets mod 211: {len(zs)}; equal to rows/cols/complements: {set(zs) == expected}")
    # in the extended 12-set, does C mix with array cells?
    ok = perm and v == claimed and len(set(v)) == 12 and Cmin and set(zs) == expected
    VERDICT[3] = "PASS" + (" (note: C ties with the 3 rows and 3 cols at size 3)" if len(minsets) > 1 else "") if ok else "FAIL"

# ---------------------------------------------------------------- claim 4
def vec(*c): return tuple(c)
G = {1: vec(1, 0, 0, 0), 2: vec(0, 1, 0, 0), 3: vec(-1, -1, 0, 0),
     4: vec(0, 0, 1, 0), 5: vec(0, 0, 0, 1), 6: vec(0, 0, -1, -1),
     7: vec(-1, 0, -1, 0), 8: vec(0, -1, 0, -1), 9: vec(1, 1, 1, 1)}
def add(u, v): return tuple(a + b for a, b in zip(u, v))
def sub(u, v): return tuple(a - b for a, b in zip(u, v))
def scal(k, u): return tuple(k * a for a in u)
ZERO = (0, 0, 0, 0)

def claim4():
    log("=== Claim 4: Theorem 143 symbolic 4-packing ===")
    SS = {}  # nonzero subset-sum vector -> example subset
    genzero = []
    for m in range(0, 2 ** 9):
        S = [k for k in range(1, 10) if m >> (k - 1) & 1]
        s = ZERO
        for k in S: s = add(s, G[k])
        if s == ZERO:
            genzero.append(frozenset(S))
        else:
            SS.setdefault(s, S)
    expected = set(SPLITS) | {ALLC - s for s in SPLITS} | {frozenset(), ALLC}
    log(f"  formal zero-sum subsets: {len(genzero)} (= empty/all/rows/cols/complements: {set(genzero) == expected})")
    D1 = set(SS); D2 = {scal(2, s) for s in SS}
    log(f"  distinct nonzero subset-sum vectors: {len(D1)}; 2*subset sums: {len(D2)}; overlap: {len(D1 & D2)}")
    pre = breaking_prefixes(5)
    log(f"  generic split-breaking length-5 prefixes: {len(pre)}")
    verts = []
    for P in pre:
        s = ZERO; vs = []
        for k in P:
            s = add(s, G[k]); vs.append(s)
        verts.append(vs)
    # sanity: within-prefix vertices distinct and nonzero formally
    bad = sum(1 for vs in verts if len(set(vs)) < 5 or ZERO in vs)
    log(f"  prefixes with repeated/zero vertices formally: {bad}")
    N = len(pre)
    def kind(i, j):
        """0 incompatible; else (n1, n2) counts of plain / twice-only diffs."""
        n1 = n2 = 0
        for u in verts[i]:
            for w in verts[j]:
                d = sub(u, w)
                if d in D1: n1 += 1
                elif d in D2: n2 += 1
                else: return None
        return (n1, n2)
    adj = [set() for _ in range(N)]; adj1 = [set() for _ in range(N)]
    K = {}
    for i in range(N):
        for j in range(i + 1, N):
            r = kind(i, j)
            if r is not None:
                adj[i].add(j); adj[j].add(i); K[(i, j)] = r
                if r[1] == 0:
                    adj1[i].add(j); adj1[j].add(i)
    log(f"  compatible pairs (diffs in S or 2S): {len(K)}; plain-only pairs: {sum(1 for r in K.values() if r[1] == 0)}")
    def cliques4(A):
        out = []
        for a in range(N):
            for b in A[a]:
                if b <= a: continue
                cab = A[a] & A[b]
                for c in cab:
                    if c <= b: continue
                    for d in cab & A[c]:
                        if d <= c: continue
                        out.append((a, b, c, d))
        return out
    Q = cliques4(adj)
    log(f"  4-packings (unordered sets of 4 prefixes): {len(Q)}")
    stats = Counter()
    ex146 = None
    for q in Q:
        n1 = sum(K[(x, y)][0] for x, y in itertools.combinations(q, 2))
        n2 = sum(K[(x, y)][1] for x, y in itertools.combinations(q, 2))
        stats[(n1, n2)] += 1
        if (n1, n2) == (146, 4) and ex146 is None: ex146 = q
    log("  (plain, twice) statistics over 4-packings:", dict(sorted(stats.items())))
    if Q:
        q = ex146 or Q[0]
        log("  example 4-packing (cells):", [pre[x] for x in q])
        for x in q:
            log("    ", pre[x], "vertices:", verts[x])
        for x, y in itertools.combinations(q, 2):
            for u in verts[x]:
                for w in verts[y]:
                    d = sub(u, w)
                    if d not in D1:
                        h = tuple(t // 2 for t in d)
                        log(f"      twice-diff {pre[x]} vs {pre[y]}: {d} = 2*sum of cells {SS[h]}")
    Q1 = cliques4(adj1)
    log(f"  4-packings with all 150 cross differences plain subset sums: {len(Q1)}")
    if Q1:
        log("  example:", [pre[x] for x in Q1[0]])
    VERDICT[4] = (f"4-packing exists: {bool(Q)}; (146,4) packings: {stats.get((146, 4), 0)}; "
                  f"plain-only packings: {len(Q1)}")

# ---------------------------------------------------------------- claim 5
def thm148(pre, R, p):
    v = cyc_vertices(pre + [0], p)  # x_0..x_l
    h = sum(pre) % p
    if len(set(v)) != len(v): return False
    sums = set()
    for m in range(1, 2 ** len(R)):
        sums.add(sum(R[i] for i in range(len(R)) if m >> i & 1) % p)
    if 0 in sums and len(R) > 0:
        return False
    sig = {0} | sums
    hit = {(h + s) % p for s in sig} & set(v)
    return hit == {0, h}

def claim5():
    log("=== Claim 5: Theorem 148 criterion vs exhaustive completions ===")
    tot = fails = pos = 0
    for p in (11, 13, 17, 19):
        for n in range(3, 9):
            for _ in range(40):
                B = random_balanced(p, n)
                for l in range(1, n):
                    pre = random.sample(B, l)
                    R = [x for x in B if x not in pre]
                    ex = all(is_simple(pre + list(q), p) for q in itertools.permutations(R))
                    th = thm148(pre, R, p)
                    tot += 1; pos += ex
                    if ex != th:
                        fails += 1
                        if fails <= 5: log("  FAIL", p, B, pre, ex, th)
    log(f"  instances: {tot}, all-completions-simple: {pos}, mismatches: {fails}")
    VERDICT[5] = "PASS" if fails == 0 else "FAIL"

# ---------------------------------------------------------------- claim 6
def find_simple(B, p, budget=200000):
    """DFS for an ordering with distinct cyclic vertices (balanced B)."""
    n = len(B); best = [None]; cnt = [0]
    def dfs(order, used, s, seen):
        cnt[0] += 1
        if cnt[0] > budget: return False
        if len(order) == n:
            best[0] = list(order); return True
        rem = [i for i in range(n) if not used[i]]
        random.shuffle(rem)
        for i in rem:
            t = (s + B[i]) % p
            if len(order) == n - 1:
                ok = t == 0
            else:
                ok = t not in seen
            if ok:
                used[i] = True; order.append(B[i]); seen.add(t)
                if dfs(order, used, t, seen): return True
                seen.discard(t); order.pop(); used[i] = False
        return False
    dfs([], [False] * n, 0, {0})
    return best[0]

def claim6():
    log("=== Claim 6: multi-array sets mod 10007 ===")
    p = 10007
    ok = True
    base = [1, 3, -28, -9, -4, 8, 20, -23, 32]  # (1,2,6,7,3,...) a split-breaking order
    # cells (1,2,6,7,3) then remaining 4,5,8,9
    order_cells = [1, 2, 6, 7, 3, 4, 5, 8, 9]
    base = [CELLS[k - 1] for k in order_cells]
    log("  single array ordering", base, "simple over Z (large p):", is_simple(base, p))
    for k in (2, 3, 4):
        factors = [1, 101, 101 ** 2 % p, 101 ** 3 % p][:k]
        B = [(f * x) % p for f in factors for x in CELLS]
        distinct = len(set(B)) == len(B) and 0 not in B
        # concatenation of scaled base orderings
        cat = [(f * x) % p for f in factors for x in base]
        cat_ok = is_simple(cat, p)
        dfs = find_simple(B, p) if not cat_ok else cat
        good = distinct and sum(B) % p == 0 and dfs is not None and is_simple(dfs, p)
        log(f"  k={k} factors={factors}: distinct={distinct}, concatenated order simple={cat_ok}, "
            f"simple ordering found={dfs is not None and is_simple(dfs, p)}")
        ok &= good
    VERDICT[6] = "PASS (rearrangeable)" if ok else "FAIL"

if __name__ == "__main__":
    claim1(); claim2(); claim3(); claim4(); claim5(); claim6()
    log("=== VERDICTS ===")
    for k in sorted(VERDICT): log(f"  claim {k}: {VERDICT[k]}")
    with open(__file__.replace(".py", ".log"), "w") as f:
        f.write("\n".join(OUT) + "\n")
