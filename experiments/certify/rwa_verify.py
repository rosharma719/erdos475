#!/usr/bin/env python3
"""Rotated-window absorption (RWA) report: verification + weighted-chain experiment.
Erdos #475 / Graham rearrangement.  Python 3 stdlib only, exact arithmetic mod p.

Conventions.
  A = B u C zero-sum in F_p^x, C a minimum zero-sum subset (k = |C|).
  sigma = (b_0..b_{m-1}) cyclic ordering of B; vertices v_j = b_0+...+b_{j-1}
  (v_0 = 0, j = 0..m-1).  Simple: vertices pairwise distinct.
  Window i (q labels): R_i = (b_i..b_{i+q-1}) (indices mod m), from v_i to v_{i+q}.
  T_i = v_i + {sums of proper nonempty subsets of R_i};
  U_i = V minus {v_i..v_{i+q}};  H_i = |T_i n U_i|.
  Atom insertion for C-ordering (c_1..c_k) and connector d: w_j = c_1+..+c_j,
  F = {w_1..w_{k-1}, w_{k-1}+d}; full ordering c_1..c_{k-1}, d, c_k, b_2, ...
PART 2 convention: rotate sigma so that the window is the LAST q labels
  (ending at vertex 0); connector d = first label of the rotation; U = vertices
  v_0..v_{m-q} of the rotation (all unchanged vertices).  A rotation/C-order is
  admissible only if U avoids F.  H = {nonempty proper S of R : u+sum S in U u F},
  J = sum_{S in H} 1/C(q,|S|)  (Fractions).  Exact = some permutation of the
  window has interior vertices avoiding U u F (and pairwise distinct).
"""
import itertools, random, sys, time
from fractions import Fraction
from math import comb
from collections import Counter

OUT = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s); OUT.append(s); sys.stdout.flush()

RES = {}
def check(name, ok, extra=""):
    RES[name] = bool(ok)
    log(f"[{'PASS' if ok else 'FAIL'}] {name} {extra}".rstrip())

# ---------------------------------------------------------------- basics
def verts(b, p):
    v, s = [0], 0
    for x in b[:-1]:
        s = (s + x) % p; v.append(s)
    return v

def simple(b, p):
    v = verts(b, p); return len(set(v)) == len(v)

def zs_free(R, p):
    return not any(sum(S) % p == 0 for r in range(1, len(R) + 1)
                   for S in itertools.combinations(R, r))

def min_zs(A, p):
    for s in range(1, len(A) + 1):
        Z = [S for S in itertools.combinations(sorted(A), s) if sum(S) % p == 0]
        if Z: return s, Z
    return None, []

def inverse_free(A, p):
    return all((p - a) % p not in A for a in A)

def proper_sums(R, p):
    q = len(R)
    return {sum(S) % p for r in range(1, q) for S in itertools.combinations(R, r)}

def window_H(b, p, i, q):
    m = len(b); v = verts(b, p)
    R = [b[(i + t) % m] for t in range(q)]
    wv = {v[(i + t) % m] for t in range(q + 1)}
    U = set(v) - wv
    T = {(v[i] + s) % p for s in proper_sums(R, p)}
    return R, zs_free(R, p), sorted(T & U)

def F_set(Cord, d, p):
    w = list(itertools.accumulate(Cord)); w = [x % p for x in w]
    k = len(Cord)
    return set(w[:k - 1]) | {(w[k - 2] + d) % p}

def find_rearrangement(A, p, first=None, avoid=frozenset()):
    """DFS: ordering of A (starting with `first` if given) with distinct partial
    sums 0, a1, a1+a2, ... (full sum excluded) all outside `avoid` (except 0)."""
    A = list(A); n = len(A)
    seq, used = [], set()
    vis = {0}
    def rec(h):
        if len(seq) == n: return True
        cands = [first] if (not seq and first is not None) else A
        for a in cands:
            if a in used: continue
            nh = (h + a) % p
            if len(seq) < n - 1 and (nh in vis or nh in avoid): continue
            used.add(a); seq.append(a); vis.add(nh)
            if rec(nh): return True
            used.discard(a); seq.pop(); vis.discard(nh)
        return False
    return list(seq) if rec(0) else None

# ================================================================ PART 1
def part_a():
    log("\n=== PART 1(a): p=13, C={1,12}, q=3 ===")
    p = 13; C = [1, 12]; s = [2, 3, 4, 8, 7, 5, 11, 9, 10, 6]
    B = sorted(set(range(1, p)) - set(C))
    check("(a) sigma is an ordering of F13^x minus C", sorted(s) == B)
    check("(a) sigma simple", simple(s, p), f"V={verts(s, p)}")
    hs = []
    for i in range(len(s)):
        R, zf, I = window_H(s, p, i, 3)
        log(f"  i={i} R={tuple(R)} v_i={verts(s,p)[i]} zsfree={zf} H={len(I)} T&U={I}")
        hs.append((tuple(R), zf, len(I)))
    bad = [R for R, zf, h in hs if not zf]
    check("(a) only window (8,7,5) is not zero-sum-free", bad == [(8, 7, 5)], f"bad={bad}")
    check("(a) every zero-sum-free window has H=3", all(h == 3 for R, zf, h in hs if zf),
          f"H={[h for R, zf, h in hs if zf]}")

def part_b():
    log("\n=== PART 1(b): p=29, C={3,9,17}, q=4 ===")
    p = 29; C = [3, 9, 17]; B = [1, 2, 4, 7, 10, 11, 13, 21, 23, 24]
    s = [1, 7, 23, 2, 21, 13, 4, 10, 24, 11]
    A = sorted(B + C)
    check("(b) A zero-sum, |A|=13 distinct", sum(A) % p == 0 and len(set(A)) == 13)
    check("(b) A inverse-free", inverse_free(A, p))
    k, Z = min_zs(A, p)
    check("(b) C is a minimum atom (k=3)", k == 3 and tuple(sorted(C)) in Z,
          f"k={k}, minimum zero-sum subsets={Z}")
    check("(b) sigma ordering of B", sorted(s) == sorted(B))
    check("(b) vertices (0,1,8,2,4,25,9,13,23,18) and simple",
          verts(s, p) == [0, 1, 8, 2, 4, 25, 9, 13, 23, 18] and simple(s, p))
    H = []
    for i in range(10):
        R, zf, I = window_H(s, p, i, 4)
        log(f"  i={i} R={tuple(R)} zsfree={zf} H={len(I)} T&U={I}")
        H.append((zf, len(I)))
    check("(b) every 4-window zero-sum-free", all(z for z, h in H))
    hv = [h for z, h in H]
    check("(b) min H=3, sum H=33 (avg 33/10)", min(hv) == 3 and sum(hv) == 33,
          f"H={hv}, avg={Fraction(sum(hv), 10)}")

def window_absorbs(s, p, C, w, first_only):
    """rotate, permute first w labels, keep simple, check inverse-pair absorption
    (edge v_i->v_{i+1}, t in C, v_i+t, v_{i+1}+t not in V); first_only: edge 0."""
    m = len(s); wit = []
    for r in range(m):
        rb = list(s[r:] + s[:r])
        for P in itertools.permutations(rb[:w]):
            nb = list(P) + rb[w:]
            if not simple(nb, p): continue
            v = verts(nb, p); S = set(v)
            E = [0] if first_only else range(m)
            for i in E:
                for t in C:
                    if (v[i] + t) % p not in S and (v[(i + 1) % m] + t) % p not in S:
                        wit.append((tuple(nb), i, t))
    return wit

def canon_rot(b):
    return min(tuple(b[i:] + b[:i]) for i in range(len(b)))

def part_c():
    log("\n=== PART 1(c): p=13, C={1,12}, sigma=(2,3,4,11,7,5,6,9,8,10) ===")
    p = 13; C = [1, 12]; s = [2, 3, 4, 11, 7, 5, 6, 9, 8, 10]
    check("(c) sigma simple ordering of B", simple(s, p) and sorted(s) == sorted(set(range(1, 13)) - {1, 12}))
    a3 = window_absorbs(s, p, C, 3, False); a4 = window_absorbs(s, p, C, 4, False)
    f4 = window_absorbs(s, p, C, 4, True); f5 = window_absorbs(s, p, C, 5, True)
    check("(c) w=3 anywhere fails", not a3)
    check("(c) w=4 anywhere succeeds", bool(a4), f"#witnesses={len(a4)} e.g. {a4[:3]}")
    check("(c) w=4 first-only fails", not f4)
    check("(c) w=5 first-only succeeds", bool(f5), f"witnesses={f5}")
    tab = {}
    for w in (2, 3, 4, 5):
        ed, sim = set(), set()
        for r in range(10):
            rb = s[r:] + s[:r]
            for P in itertools.permutations(rb[:w]):
                nb = list(P) + rb[w:]
                ed.add(canon_rot(nb))
                if simple(nb, p): sim.add(canon_rot(nb))
        tab[w] = (len(ed), len(sim))
        log(f"  w={w}: distinct edited cycles up to rotation={len(ed)}, simple={len(sim)}")
    check("(c) counts table 11/41/181, simple 1/1/8 (these are w=2,3,4)",
          [tab[w] for w in (2, 3, 4)] == [(11, 1), (41, 1), (181, 8)])
    fin = [1, 3, 12, 9, 10, 2, 8, 4, 11, 7, 5, 6]
    ok = sorted(fin) == list(range(1, 13)) and sum(fin) % p == 0 and simple(fin, p)
    check("(c) final ordering (1,3,12,9,10,2,8,4,11,7,5,6) is a valid rearrangement", ok,
          f"partial sums={verts(fin, p)}")
    # is it the w=5 first-edge witness with t inserted before b0, -t after?
    nb, i, t = f5[0]
    ins = [t, nb[0], (-t) % p] + list(nb[1:])
    log(f"  w=5 witness {nb}, t={t} -> inserted ordering {ins}")
    check("(c) final ordering = insertion into the w=5 first-edge witness",
          ins == fin or (-t) % p == fin[0] and [(-t) % p, nb[0], t] + list(nb[1:]) == fin)

def part_d():
    log("\n=== PART 1(d): p=53, C={2,3,48} ===")
    p = 53; C = [2, 3, 48]; s = [1, 36, 24, 16, 46, 13, 44, 47, 49, 15, 10, 42, 28]
    A = sorted(s + C); m = len(s)
    check("(d) A=B u C zero-sum, 16 distinct", sum(A) % p == 0 and len(set(A)) == 16 and sum(C) % p == 0)
    check("(d) A inverse-free", inverse_free(A, p))
    check("(d) sigma simple, vertices as stated",
          simple(s, p) and verts(s, p) == [0, 1, 37, 8, 24, 17, 30, 21, 15, 11, 26, 36, 25],
          f"V={verts(s, p)}")
    check("(d) recurrence b_i+b_{i+1}+b_{i+3}=0 for all i mod 13",
          all((s[i] + s[(i + 1) % m] + s[(i + 3) % m]) % p == 0 for i in range(m)))
    check("(d) no zero-sum-free 4-window",
          not any(zs_free([s[(i + t) % m] for t in range(4)], p) for i in range(m)))
    k, Z = min_zs(A, p)
    check("(d) C is a minimum atom (k=3)", k == 3 and tuple(sorted(C)) in Z,
          f"#min zero-sum 3-subsets of A={len(Z)}: {Z}")
    r = find_rearrangement(A, p)
    check("(d) A rearrangeable", r is not None and simple(r, p), f"ordering={r} psums={verts(r, p) if r else None}")
    abs_w = []
    for d in s:
        for Co in itertools.permutations(C):
            F = F_set(Co, d, p)
            o = find_rearrangement(s, p, first=d, avoid=F)
            if o: abs_w.append((d, Co, sorted(F), o))
    log(f"  ABS witnesses (d, C-order): {len(abs_w)} of {13*6}")
    if abs_w:
        d, Co, F, o = abs_w[0]
        full = list(Co[:2]) + [d, Co[2]] + o[1:]
        log(f"  e.g. d={d} C-order={Co} F={F} B-order={o}")
        log(f"  full ordering {full} simple={simple(full, p)} perm of A={sorted(full) == A}")
        check("(d) ABS holds and the assembled ordering is a valid rearrangement",
              simple(full, p) and sorted(full) == A)
    else:
        check("(d) ABS holds", False)
    # ABS restricted to sigma's own cyclic order (no reordering)
    own = []
    for j in range(m):
        rb = s[j:] + s[:j]
        V = set(verts(rb, p))
        for Co in itertools.permutations(C):
            if not (V & F_set(Co, rb[0], p)): own.append((rb[0], Co))
    log(f"  sigma itself (some rotation) absorbs C directly: {len(own)} (d,C-order) pairs: {own[:6]}")

# ---------------------------------------------------------------- (e)
def bad_window(W, p):
    # inverse-free: only 3- and 4-subsets can be zero-sum
    if sum(W) % p == 0: return True
    return any(sum(S) % p == 0 for S in itertools.combinations(W, 3))

def all_bad_sigmas(B, p, limit=10**6):
    """DFS: simple cyclic orderings of B (b_0 = min B) with every 4-window bad."""
    B = sorted(B); m = len(B); out = []
    seq = [B[0]]; used = {B[0]}; vis = {0, B[0] % p}
    def rec(h):
        if len(out) >= limit: return
        if len(seq) == m:
            if all(bad_window([seq[(i + t) % m] for t in range(4)], p) for i in range(m - 3, m)):
                out.append(tuple(seq))
            return
        for b in B:
            if b in used: continue
            nh = (h + b) % p
            last = len(seq) == m - 1
            if not last and nh in vis: continue
            if len(seq) >= 3 and not bad_window(seq[-3:] + [b], p): continue
            seq.append(b); used.add(b)
            if not last: vis.add(nh)
            rec(nh)
            seq.pop(); used.discard(b)
            if not last: vis.discard(nh)
    rec(B[0] % p)
    return out

def recurrence_kind(s, p):
    m = len(s)
    f = all((s[i] + s[(i + 1) % m] + s[(i + 3) % m]) % p == 0 for i in range(m))
    r = all((s[i] + s[(i + 2) % m] + s[(i + 3) % m]) % p == 0 for i in range(m))
    return "fwd" if f else ("rev" if r else None)

def random_A(p, n, rng):
    """random inverse-free zero-sum set of size n with a zero-sum 3-subset."""
    for _ in range(2000):
        reps = rng.sample(range(1, (p - 1) // 2 + 1), n - 1)
        S = [x if rng.random() < .5 else p - x for x in reps]
        last = (-sum(S)) % p
        if last == 0 or last in S or (p - last) in S: continue
        A = S + [last]
        Z = [T for T in itertools.combinations(A, 3) if sum(T) % p == 0]
        if Z: return sorted(A), Z
    return None, None

def part_e(budget):
    log("\n=== PART 1(e): four-window recurrence theorem (k=3, inverse-free) ===")
    rng = random.Random(475)
    stats = Counter(); counter = []; nA = 0; t0 = time.time()
    exs = {}
    primes = [p for p in range(17, 80) if all(p % d for d in range(2, p))]
    while time.time() - t0 < budget:
        p = rng.choice(primes)
        n = rng.randint(8, min(17, (p - 1) // 2))
        A, Z = random_A(p, n, rng)
        if A is None: continue
        nA += 1
        for C in Z:
            B = sorted(set(A) - set(C)); m = len(B)
            sig = all_bad_sigmas(B, p)
            stats[("pairs", m)] += 1
            if sig: stats[("pairs_with_allbad", m)] += 1
            for sg in sig:
                kind = recurrence_kind(sg, p)
                stats[("sigma", m, kind)] += 1
                if kind is None:
                    counter.append((p, A, C, sg))
                elif (m, kind) not in exs:
                    exs[(m, kind)] = (p, A, C, sg)
    log(f"  random inverse-free zero-sum A tested: {nA} (time {time.time()-t0:.0f}s), "
        f"(A,C) pairs: {sum(v for k_, v in stats.items() if k_[0]=='pairs')}")
    for mm in sorted({k_[1] for k_ in stats}):
        pr = stats[("pairs", mm)]; pw = stats[("pairs_with_allbad", mm)]
        sf = stats[("sigma", mm, "fwd")]; sr = stats[("sigma", mm, "rev")]; sn = stats[("sigma", mm, None)]
        log(f"  |B|={mm}: (A,C) pairs {pr}, with an all-bad simple sigma {pw}; "
            f"all-bad sigmas (up to rotation): fwd-recurrence {sf}, rev-recurrence {sr}, NEITHER {sn}")
    for key, e in sorted(exs.items()):
        log(f"  example |B|={key[0]} {key[1]}: p={e[0]} A={e[1]} C={e[2]} sigma={e[3]}")
    for c in counter[:10]:
        log(f"  COUNTEREXAMPLE: p={c[0]} A={c[1]} C={c[2]} sigma={c[3]}")
    check("(e) no counterexample to the four-window recurrence theorem", not counter,
          f"#counterexamples={len(counter)}")
    return counter

def part_e_exhaustive(pmax):
    """EXHAUSTIVE (up to rotation+dilation) over all primes 11<=p<=pmax and all
    inverse-free zero-sum B: every simple sigma (|B|>=5) all of whose 4-windows are bad.
    For a simple sigma with m>=5, a window (b_i..b_{i+3}) can only be bad through
    b_i+b_{i+1}+b_{i+3}=0 (fwd) or b_i+b_{i+2}+b_{i+3}=0 (rev): sizes 1,2 excluded by
    inverse-freeness, consecutive triples / the full 4-window by simplicity.  So
    after normalising b_0=1 the sequence is fixed by (b_1,b_2) and a fwd/rev choice
    per step; we enumerate all of them (checking the 3 wrap windows on closure)."""
    log(f"  exhaustive structural search, all primes 11..{pmax}, b_0=1, |B| up to (p-1)/2")
    tot = Counter(); cex = []; exs = []
    primes = [p for p in range(11, pmax + 1) if all(p % d for d in range(2, p))]
    for p in primes:
        mmax = (p - 1) // 2
        for b1 in range(1, p):
            for b2 in range(1, p):
                seq = [1, b1, b2]
                if len(set(seq)) < 3 or any((p - x) in seq for x in seq): continue
                vis = [0, 1, (1 + b1) % p, (1 + b1 + b2) % p]
                if len(set(vis)) < 4: continue
                def rec():
                    if len(seq) >= mmax: return
                    for cand in {(-(seq[-3] + seq[-2])) % p, (-(seq[-3] + seq[-1])) % p}:
                        if cand == 0 or cand in seq or (p - cand) in seq: continue
                        nh = (vis[-1] + cand) % p
                        seq.append(cand); vis.append(nh)
                        if nh == 0:
                            m2 = len(seq)
                            if m2 >= 5 and all(bad_window([seq[(i + t) % m2] for t in range(4)], p)
                                               for i in range(m2)):
                                kd = recurrence_kind(seq, p)
                                tot[(p, m2, kd)] += 1
                                if kd is None: cex.append((p, tuple(seq)))
                                elif len(exs) < 4 and kd == "fwd": exs.append((p, tuple(seq)))
                        elif nh not in vis[:-1]:
                            rec()
                        seq.pop(); vis.pop()
                rec()
    for key in sorted(tot, key=str):
        log(f"   p={key[0]} |B|={key[1]} {key[2]}: {tot[key]} all-bad simple sigma (b_0=1 normalised)")
    for e in exs: log(f"   e.g. p={e[0]} sigma={e[1]}")
    log(f"   primes with no all-bad sigma at all: {len([p for p in primes if not any(k_[0]==p for k_ in tot)])} of {len(primes)}")
    check(f"(e) exhaustive p<={pmax}: every all-bad simple sigma satisfies the recurrence (fwd or rev)",
          not cex, f"#all-bad={sum(tot.values())}, counterexamples={cex[:5]}")

# ================================================================ PART 2
def canon_dil(A, p):
    return min(tuple(sorted(l * a % p for a in A)) for l in range(1, p))

def simple_sigmas(B, p, cap=None):
    """all simple cyclic orderings of B up to rotation (b_0 = min B)."""
    B = sorted(B); m = len(B); out = []
    seq = [B[0]]; used = {B[0]}; vis = {0}
    def rec(h):
        if cap and len(out) >= cap: return
        if len(seq) == m:
            out.append(tuple(seq)); return
        for b in B:
            if b in used: continue
            nh = (h + b) % p
            # vertex after appending b is a vertex unless b is the last label
            if len(seq) + 1 < m:
                if nh in vis: continue
            seq.append(b); used.add(b)
            if len(seq) < m: vis.add(nh)
            rec(nh)
            if len(seq) < m: vis.discard(nh)
            seq.pop(); used.discard(b)
    vis.add(B[0] % p)
    rec(B[0] % p)
    return out

def analyse_sigma(s, p, Cords, q):
    """returns (minJ or None, exact_zsf, exact_any, identity_abs)."""
    m = len(s); masks = range(1, (1 << q) - 1)
    minJ = None; ex_zsf = False; ex_any = False; ident = False
    for r in range(m):
        rb = s[r:] + s[:r]
        v = verts(rb, p)
        d = rb[0]
        U = set(v[:m - q + 1]); u = v[m - q]
        R = rb[m - q:]
        ss = [0] * (1 << q); pc = [0] * (1 << q)
        for M in range(1, 1 << q):
            low = (M & -M).bit_length() - 1
            ss[M] = (ss[M & (M - 1)] + R[low]) % p; pc[M] = pc[M & (M - 1)] + 1
        zf = all(ss[M] != 0 for M in range(1, 1 << q))
        for Co in Cords:
            F = F_set(Co, d, p)
            if U & F: continue
            if not (set(v) & F):
                ident = True  # sigma itself (this rotation) absorbs C
            bad = U | F
            Hm = [M for M in masks if (u + ss[M]) % p in bad]
            if zf:
                J = sum((Fraction(1, comb(q, pc[M])) for M in Hm), Fraction(0))
                if minJ is None or J < minJ: minJ = J
            if (ex_zsf or not zf) and ex_any: continue
            badM = set(Hm)
            # exact: chain of prefixes avoiding bad masks; interior vertices distinct
            found = False
            def dfs(M, seen):
                nonlocal found
                if found: return
                if pc[M] == q - 1:
                    found = True; return
                for t in range(q):
                    if M >> t & 1: continue
                    N = M | (1 << t)
                    if N in badM: continue
                    val = (u + ss[N]) % p
                    if val in seen: continue
                    seen.add(val); dfs(N, seen); seen.discard(val)
                    if found: return
            dfs(0, set())
            if found:
                ex_any = True
                if zf: ex_zsf = True
    return minJ, ex_zsf, ex_any, ident

def part2(primes, maxB, time_budget):
    log(f"\n=== PART 2: weighted chain criterion, q=k+1, p in {primes}, |B|<={maxB} exhaustive ===")
    t0 = time.time()
    agg = Counter(); smallest_gap = {}; smallest_fail = {}; jhist = Counter()
    for p in primes:
        seen = set()
        for n in range(3, p):
            for A in itertools.combinations(range(1, p), n):
                if sum(A) % p: continue
                c = canon_dil(A, p)
                if c in seen: continue
                seen.add(c)
                k, Z = min_zs(A, p)
                q = k + 1
                for C in Z:
                    B = sorted(set(A) - set(C)); m = len(B)
                    if m < q + 1:
                        agg[(p, "skip_small")] += 1; continue
                    if m > maxB:
                        agg[(p, "skip_large", m)] += 1; continue
                    Cords = list(itertools.permutations(C))
                    for s in simple_sigmas(B, p):
                        mj, ez, ea, idn = analyse_sigma(list(s), p, Cords, q)
                        key = (p, k)
                        agg[key + ("sigma",)] += 1
                        if mj is not None: agg[key + ("has_zsf_admissible",)] += 1
                        if mj is not None and mj < 1: agg[key + ("J<1",)] += 1
                        if ez: agg[key + ("exact_zsf",)] += 1
                        if ea: agg[key + ("exact_any",)] += 1
                        if idn: agg[key + ("identity",)] += 1
                        if mj is not None and mj < 1 and not ez:
                            agg[key + ("J<1_but_exact_fails!!",)] += 1
                        if ez and (mj is None or mj >= 1):
                            agg[key + ("exact_but_J>=1",)] += 1
                            kk = (m, p)
                            if kk < smallest_gap.get("key", (99, 99)):
                                smallest_gap.update(key=kk, val=(p, A, C, s, mj))
                        if not ea:
                            agg[key + ("exact_fails",)] += 1
                            kk = (m, p)
                            if kk < smallest_fail.get("key", (99, 99)):
                                smallest_fail.update(key=kk, val=(p, A, C, s, mj))
                        if mj is not None:
                            jhist[(k, "lt1" if mj < 1 else ("eq1" if mj == 1 else "gt1"))] += 1
        log(f"  p={p} done ({time.time()-t0:.0f}s), {len(seen)} zero-sum A up to dilation")
    for key in sorted(agg, key=str):
        log(f"  {key}: {agg[key]}")
    log(f"  min-J class by k: {dict(sorted(jhist.items()))}")
    log(f"  smallest sigma with exact (zsf window) success but J>=1 everywhere: {smallest_gap.get('val')}")
    log(f"  smallest sigma where exact fails for q=k+1 (any window): {smallest_fail.get('val')}")
    lt = sum(v for k_, v in agg.items() if k_[-1] == "J<1_but_exact_fails!!")
    check("PART2 soundness: J<1 => exact success (zsf window)", lt == 0)
    return agg

if __name__ == "__main__":
    T = time.time()
    part_a(); part_b(); part_c(); part_d()
    part_e_exhaustive(400)
    part_e(float(sys.argv[1]) if len(sys.argv) > 1 else 300)
    maxB = int(sys.argv[2]) if len(sys.argv) > 2 else 9
    part2([11, 13, 17], maxB, None)
    log("\nSUMMARY:", sum(RES.values()), "/", len(RES), "checks passed;",
        "FAILED:", [k for k, v in RES.items() if not v])
    log(f"total time {time.time()-T:.0f}s")
    with open(__file__.replace(".py", ".log"), "w") as f:
        f.write("\n".join(OUT) + "\n")
