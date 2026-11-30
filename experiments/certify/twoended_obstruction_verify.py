#!/usr/bin/env python3
"""Verify claims of the 'two-ended obstruction' report (minimum-atom absorption, Erdos #475).

Setup: A = B u C zero-sum in F_p^x, C a minimum zero-sum subset (k=|C|), m=|B|.
Ordering (c_1..c_k) of C, connector d in B, w_j = c_1+..+c_j,
  F = {w_1,..,w_{k-1}, w_{k-1}+d}.
Forward arm P = (d, p_2, ..): vertices 0, d, d+p_2, ..., ending at u.
Backward arm Q = (q_1, q_2, ..): vertices 0, -q_1, -q_1-q_2, ..., ending at v.
Arms simple, meet only at 0, nonzero vertices avoid F.  R = B \\ (P u Q), so
sum(R) = v - u automatically.  'Completely blocked': for every r in R both u+r and
v-r lie in (visited vertices incl. 0) u F.
ABS: some d, C-order and ordering of B starting with d whose partial sums
s_1..s_{m-1} are distinct, nonzero and avoid F (s_m = 0).
Rearrangeable: some ordering of A with all partial sums s_1..s_n distinct.
Standard library only; exact integer arithmetic mod p.

Usage: python3 twoended_obstruction_verify.py   (writes the .log next to this file)
"""
import itertools, random, sys, os, time
from collections import Counter

OUT = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s); OUT.append(s); sys.stdout.flush()

RESULTS = {}
def verdict(name, ok, extra=""):
    RESULTS[name] = ok
    log(f"[{'PASS' if ok else 'FAIL'}] {name} {extra}")

# ------------------------------------------------------------------ helpers
def isprime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))

def sumset_mask(S, p):
    """bitmask of all nonempty subset sums of S mod p"""
    full = (1 << p) - 1; reach = 0
    for r in S:
        r %= p
        sh = ((reach << r) | (reach >> (p - r))) & full
        reach = reach | sh | (1 << r)
    return reach

def zero_sum_free(S, p):
    return not (sumset_mask(S, p) & 1)

def min_zs_size(A, p):
    A = sorted(A)
    for s in range(1, len(A) + 1):
        for T in itertools.combinations(A, s):
            if sum(T) % p == 0:
                return s
    return None

def min_atoms(A, p):
    k = min_zs_size(A, p)
    return k, [T for T in itertools.combinations(sorted(A), k) if sum(T) % p == 0]

def inverse_free(A, p):
    return all((p - a) % p not in A for a in A)

def Fset(order, d, p):
    w = []; s = 0
    for c in order[:-1]:
        s = (s + c) % p; w.append(s)
    return set(w) | {(w[-1] + d) % p}

def is_ap(S, p):
    S = set(S)
    if len(S) <= 2: return True
    for a in S:
        for e in range(1, p):
            if {(a + i * e) % p for i in range(len(S))} == S:
                return True
    return False

def arm_vertices(seq, sign, p):
    v = [0]; h = 0
    for x in seq:
        h = (h + sign * x) % p; v.append(h)
    return v

def check_state(A, C, d, order, P, Q, p, R_expected=None, F_expected=None, verbose=True):
    """Check a two-ended state; return dict of facts."""
    B = sorted(set(A) - set(C))
    F = Fset(order, d, p)
    Pv = arm_vertices(P, +1, p); Qv = arm_vertices(Q, -1, p)
    u, v = Pv[-1], Qv[-1]
    R = sorted(set(B) - set(P) - set(Q))
    facts = {}
    facts["labels_ok"] = (len(set(P) | set(Q)) == len(P) + len(Q)
                          and set(P) <= set(B) and set(Q) <= set(B) and P[0] == d)
    facts["P_simple"] = len(set(Pv)) == len(Pv)
    facts["Q_simple"] = len(set(Qv)) == len(Qv)
    facts["meet_only_0"] = set(Pv) & set(Qv) == {0}
    facts["avoid_F"] = not ((set(Pv[1:]) | set(Qv[1:])) & F)
    facts["sumR"] = sum(R) % p == (v - u) % p
    facts["R_zsf"] = zero_sum_free(R, p)
    V = set(Pv) | set(Qv)
    blk = []
    for r in R:
        a, b = (u + r) % p, (v - r) % p
        blk.append((r, a, "V" if a in V else ("F" if a in F else "free"),
                    b, "V" if b in V else ("F" if b in F else "free")))
    facts["blocked"] = all(x[2] != "free" and x[4] != "free" for x in blk)
    if R_expected is not None: facts["R_match"] = R == sorted(R_expected)
    if F_expected is not None: facts["F_match"] = F == set(F_expected)
    if verbose:
        log(f"   F={sorted(F)} P-vertices={tuple(Pv)} Q-vertices={tuple(Qv)} u={u} v={v} R={R}")
        for x in blk:
            log(f"     r={x[0]}: u+r={x[1]} ({x[2]}), v-r={x[3]} ({x[4]})")
        log("   facts:", {k: v_ for k, v_ in facts.items()})
    facts.update(F=F, u=u, v=v, R=R, V=V, Pv=Pv, Qv=Qv)
    return facts

def abs_exists(B, d, F, p, limit=50_000_000):
    """DFS: ordering of B starting with d, s_1..s_{m-1} distinct nonzero notin F."""
    if d % p in F: return False
    m = len(B); cnt = [0]
    blocked0 = 1
    for f in F: blocked0 |= 1 << f
    rest = [b for b in B if b != d]
    def dfs(h, vis, used, depth):
        cnt[0] += 1
        if cnt[0] > limit: raise RuntimeError("limit")
        if depth == m - 1:
            return True  # last label closes to 0 since sum(B)=0
        for i, b in enumerate(rest):
            if used >> i & 1: continue
            x = (h + b) % p
            if vis >> x & 1: continue
            if dfs(x, vis | (1 << x), used | (1 << i), depth + 1): return True
        return False
    return dfs(d % p, blocked0 | (1 << (d % p)), 0, 1)

def rearrangeable(A, p, limit=50_000_000):
    """ordering with partial sums s_1..s_n pairwise distinct (s_n = sum A)."""
    A = list(A); n = len(A); cnt = [0]; tot = sum(A) % p
    def dfs(h, vis, used, depth):
        cnt[0] += 1
        if cnt[0] > limit: raise RuntimeError("limit")
        if depth == n: return []
        for i in range(n):
            if used >> i & 1: continue
            x = (h + A[i]) % p
            if vis >> x & 1: continue
            if depth < n - 1 and x == tot: continue  # keep final sum free
            r = dfs(x, vis | (1 << x), used | (1 << i), depth + 1)
            if r is not None: return [A[i]] + r
        return None
    return dfs(0, 0, 0, 0)

# ------------------------------------------------------------------ claim 1
def enumerate_states(B, C, p, min_R=3, want_blocked=False):
    """all (order, d, P, Q) states with both arms nonempty, R zero-sum-free, |R|>=min_R.
    Returns (#admissible, #blocked, list of blocked states if requested)."""
    Bs = frozenset(B); adm = 0; blk = 0; out = []
    for order in itertools.permutations(C):
        for d in B:
            F = Fset(order, d, p)
            if d in F: continue
            fw = []
            def recP(seq, vis, h, rem):
                fw.append((tuple(seq), frozenset(vis), h))
                for b in rem:
                    x = (h + b) % p
                    if x == 0 or x in vis or x in F: continue
                    seq.append(b); vis.add(x); recP(seq, vis, x, rem - {b}); seq.pop(); vis.discard(x)
            recP([d], {d}, d, Bs - {d})
            for Pseq, Pv, u in fw:
                rem = Bs - set(Pseq)
                qs = []
                def recQ(seq, vis, h, r2):
                    if seq: qs.append((tuple(seq), frozenset(vis), h))
                    for b in r2:
                        x = (h - b) % p
                        if x == 0 or x in vis or x in F or x in Pv: continue
                        seq.append(b); vis.add(x); recQ(seq, vis, x, r2 - {b}); seq.pop(); vis.discard(x)
                recQ([], set(), 0, rem)
                for Qseq, Qv, v in qs:
                    R = rem - set(Qseq)
                    if len(R) < min_R or not zero_sum_free(R, p): continue
                    adm += 1
                    V = Pv | Qv | {0}
                    if all(((u + r) % p in V or (u + r) % p in F) and
                           ((v - r) % p in V or (v - r) % p in F) for r in R):
                        blk += 1
                        if want_blocked:
                            out.append((order, d, Pseq, Qseq, u, v, tuple(sorted(R)), frozenset(F), V))
    return adm, blk, out

def claim1():
    log("\n=== Claim 1: p = 11 example and exhaustive table ===")
    p = 11; C = (1, 10); B = list(range(2, 10)); A = B + list(C)
    ok = sum(A) % p == 0 and sum(B) % p == 0
    f = check_state(A, C, 7, (1, 10), (7, 2, 6), (9, 8), p, R_expected=[3, 4, 5], F_expected=[1, 8])
    ok &= f["Pv"] == [0, 7, 9, 4] and f["Qv"] == [0, 2, 5]
    ok &= all(f[k] for k in ("labels_ok", "P_simple", "Q_simple", "meet_only_0", "avoid_F",
                             "sumR", "R_zsf", "blocked", "R_match", "F_match"))
    verdict("1a p=11 example (vertices, F, R zsf, complete blockage)", ok)
    log("   Convention: B ranges over zero-sum subsets of F_11^x \\ {1,10}; C = {1,10}; both")
    log("   C-orders; every d in B; forward arm starts with d; both arms nonempty;")
    log("   R zero-sum-free with |R| >= 3. Grouped by m = |B| ('complement size').")
    claimed = {5: (80, 0), 6: (440, 0), 7: (0, 0), 8: (2652, 22)}
    U = [x for x in range(1, p) if x not in C]; ok = True; blocked8 = []
    for m in range(3, 9):
        adm = blk = 0
        for Bt in itertools.combinations(U, m):
            if sum(Bt) % p: continue
            a, b, lst = enumerate_states(list(Bt), C, p, 3, want_blocked=True)
            adm += a; blk += b
            if m == 8: blocked8 += lst
        c = claimed.get(m)
        log(f"   m={m}: admissible={adm} blocked={blk}" + (f"  (claimed {c[0]}/{c[1]})" if c else ""))
        if c: ok &= (adm, blk) == c
    verdict("1b p=11 exhaustive table 80/0, 440/0, 0/0, 2652/22", ok)
    log("   blocked states at m=8 (order, d, P, Q, u, v, R):")
    for s in blocked8[:22]:
        log("    ", s[:7])
    return blocked8

# ------------------------------------------------------------------ claim 2
def claim2():
    log("\n=== Claim 2: p = 43 instance ===")
    p = 43; C = (1, 2, 40)
    B = [7, 8, 9, 10, 11, 12, 14, 15, 18, 22, 23, 24, 27, 30, 37, 38, 39]
    A = sorted(B + list(C))
    log(f"   |A|={len(A)} |B|={len(B)} sum A mod p={sum(A)%p} sum B mod p={sum(B)%p}")
    ok_base = sum(A) % p == 0 and sum(B) % p == 0 and len(set(A)) == len(A) and 0 not in A
    invf = inverse_free(A, p)
    k, atoms = min_atoms(A, p)
    log(f"   inverse-free={invf}; min zero-sum size={k}; zero-sum 3-subsets of A: {atoms}")
    zs12 = [T for s in (1, 2) for T in itertools.combinations(A, s) if sum(T) % p == 0]
    ok = ok_base and invf and k == 3 and tuple(sorted(C)) in atoms and not zs12
    verdict("2a A zero-sum, inverse-free, C a minimum atom", ok, f"(other size-3 atoms: {len(atoms)-1})")
    # C-order giving F = {2,42,23} with d=24
    orders = [o for o in itertools.permutations(C) if Fset(o, 24, p) == {2, 42, 23}]
    log(f"   C-orders giving F={{2,42,23}} with d=24: {orders}; F is AP: {is_ap({2,42,23}, p)}")
    ok = bool(orders) and not is_ap({2, 42, 23}, p)
    verdict("2b d=24, C-order gives F={2,42,23}, non-AP", ok)
    P = (24, 8, 38, 22, 23, 39, 27); Q = (9, 14, 10, 37, 12, 30)
    f = check_state(A, C, 24, orders[0], P, Q, p, R_expected=[7, 11, 15, 18], F_expected=[2, 42, 23])
    ok = all(f[x] for x in ("labels_ok", "P_simple", "Q_simple", "meet_only_0", "avoid_F",
                            "sumR", "R_zsf", "blocked", "R_match", "F_match"))
    verdict("2c P, Q valid; R={7,11,15,18} zsf; completely blocked", ok)
    t = time.time(); r = rearrangeable(A, p)
    log(f"   rearrangement DFS ({time.time()-t:.2f}s): {r}")
    if r:
        ps = list(itertools.accumulate(r)); ps = [x % p for x in ps]
        ok = sorted(r) == A and len(set(ps)) == len(ps)
        log(f"   partial sums: {ps}")
    else:
        ok = False
    verdict("2d A rearrangeable (DFS witness found and checked)", ok)
    # ABS over all d, C-orders, and also all minimum atoms
    for Cx in atoms:
        Bx = [a for a in A if a not in Cx]
        good = []; tot = 0
        for o in itertools.permutations(Cx):
            for d in Bx:
                F = Fset(o, d, p); tot += 1
                if abs_exists(Bx, d, F, p): good.append((o, d))
        log(f"   ABS for C={Cx}: {len(good)}/{tot} (C-order, d) pairs admit a valid ordering of B")
        if Cx == tuple(sorted(C)):
            okabs = bool(good)
            fixed = abs_exists(B, 24, {2, 42, 23}, p)
            log(f"   ABS with the report's own d=24, F={{2,42,23}}: {fixed}")
    verdict("2e ABS satisfiable for (A, C={1,2,40})", okabs)
    return (A, C, 24, orders[0], P, Q, f)

# ------------------------------------------------------------------ claim 3
def claim3():
    log("\n=== Claim 3: p = 83 instance ===")
    p = 83; C = (80, 1, 2); R = [5, 8, 10, 11]
    log("   The report's p=83 code (the set A, arms P and Q, and the definition of W_0) was")
    log("   NOT available to this verifier; only C, R, F were given. Partial checks only.")
    ok = sum(C) % p == 0
    orders = [(o, d) for o in itertools.permutations(C) for d in range(1, p)
              if Fset(o, d, p) == {80, 81, 46}]
    log(f"   sum C mod 83 = {sum(C)%p}; (C-order, d) giving F={{80,81,46}}: {orders}")
    log(f"   R zero-sum-free: {zero_sum_free(R, p)}; sum R = {sum(R)%p} (= v - u)")
    log(f"   C u R inverse-free: {inverse_free(set(C)|set(R), p)}; R u C has no zero-sum pair; "
        f"zero-sum 3-subsets of C u R: {[T for T in itertools.combinations(sorted(set(C)|set(R)),3) if sum(T)%p==0]}")
    ok &= bool(orders) and zero_sum_free(R, p)
    verdict("3a (partial) C zero-sum, F consistent with d=48 and C-order (80,1,2), R zsf", ok)
    RESULTS["3b P,Q assertions, blockage, |W_0|=35, |W_0 n (52-W_0)|=14, other atoms"] = None
    log("[NOT CHECKED] 3b P, Q, A, W_0 not supplied -- cannot run the report's code")

# ------------------------------------------------------------------ claim 4
def claim4():
    log("\n=== Claim 4: remainder-existence theorem, exhaustive p in {11,13,17} ===")
    allok = True
    for p in (11, 13, 17):
        U = list(range(1, p)); n_inst = 0; viol = []; exc = 0; exc_bad = []
        frac_by_k = {}; fviol = Counter(); fviol_ex = {}
        for mask in range(1, 1 << (p - 1)):
            A = [U[i] for i in range(p - 1) if mask >> i & 1]
            if sum(A) % p or len(A) < 3: continue
            k, atoms = min_atoms(A, p)
            if len(A) - k < 2 * k: continue
            for C in atoms:
                B = [a for a in A if a not in C]; m = len(B)
                n_inst += 1
                subs = list(itertools.combinations(B, k + 1))
                good = sum(1 for S in subs if zero_sum_free(S, p))
                is_exc = (k == 2 and m == 4 and all((p - b) % p in B for b in B))
                if is_exc:
                    exc += 1
                    if good: exc_bad.append((A, C, good))
                    continue
                if good == 0: viol.append((A, C))
                fr = good / len(subs); bound = 1 / (m - k + 2)
                key = k
                frac_by_k[key] = min(frac_by_k.get(key, 2), fr)
                if good * (m - k + 2) < len(subs):
                    fviol[k] += 1
                    if k not in fviol_ex or fr < fviol_ex[k][0]:
                        fviol_ex[k] = (fr, A, C, good, len(subs), bound)
        log(f"   p={p}: (A,C) instances with m>=2k: {n_inst}; exceptional (k=2,m=4,two inverse pairs): {exc}"
            f" (of which actually having a zsf 3-subset: {len(exc_bad)})")
        log(f"     existence violations (non-exceptional, no zsf (k+1)-subset): {len(viol)}"
            + (f" e.g. {viol[:3]}" if viol else ""))
        for kk in sorted(frac_by_k):
            log(f"     k={kk}: min fraction of zsf (k+1)-subsets = {frac_by_k[kk]:.4f}; "
                f"fraction-bound violations = {fviol[kk]}"
                + (f"; worst A={fviol_ex[kk][1]} C={fviol_ex[kk][2]} zsf={fviol_ex[kk][3]}/{fviol_ex[kk][4]} bound={fviol_ex[kk][5]:.4f}"
                   if kk in fviol_ex else ""))
        allok &= not viol
    verdict("4a existence of zsf (k+1)-subset (exception k=2,m=4)", allok)
    log("   (fraction bound 1/(m-k+2): see per-k lines; threshold on k was unspecified)")
    log("   NOTE: only k=2 occurs with m>=2k for p<=17 (k>=3 needs inverse-free |A|>=9 > (p-1)/2),")
    log("   so k>=3 is untested by this exhaustive range.")

# ------------------------------------------------------------------ claim 5
def claim5(extra_blocked):
    log("\n=== Claim 5: candidate separation and depth inequality ===")
    rng = random.Random(475005)
    primes = [p for p in range(11, 200) if isprime(p)]
    bad = []; bad2 = 0; n = 0
    for _ in range(200000):
        p = rng.choice(primes); l = rng.randint(2, min(8, (p - 1) // 2))
        R = rng.sample(range(1, p), l)
        if not zero_sum_free(R, p): continue
        u = rng.randrange(p); v = (u + sum(R)) % p
        L = {(u + r) % p for r in R}; M = {(v - r) % p for r in R}
        n += 1
        if len(L & M) > 1:
            if l >= 3: bad.append((p, R, u))
            else: bad2 += 1
    log(f"   {n} random zsf R: |L n M| > 1 with |R|>=3: {len(bad)}; with |R|=2: {bad2} "
        f"(|R|=2 always gives |L n M|=2: L=M)")
    verdict("5a |L n M| <= 1 for zsf R with |R| >= 3", not bad, f"{bad[:3]}")
    # depth inequality on blocked states: exhaustive p=11 list + random small-p enumeration
    states = list(extra_blocked); cnt_src = Counter(); cnt_src["p11"] = len(states)
    viol = []
    def test(st, p, m):
        order, d, P, Q, u, v, R, F, V = st
        l = len(R); f = len(F)
        delta = len({(u + r) % p for r in R} & {(v - r) % p for r in R})
        if 3 * l > m + f - 1 + delta:
            viol.append((p, order, d, P, Q, R, l, m, f, delta))
    for st in states: test(st, 11, 8)
    rng = random.Random(4750052); found = 0; tried = 0; t0 = time.time()
    while time.time() - t0 < 120:
        p = rng.choice([11, 13, 17])
        size = rng.randint(7, min(p - 1, 11))
        A = rng.sample(range(1, p), size - 1)
        last = (-sum(A)) % p
        if last == 0 or last in A: continue
        A.append(last)
        k, atoms = min_atoms(A, p)
        C = rng.choice(atoms); B = [a for a in A if a not in C]
        if len(B) < 5 or len(B) > 9: continue
        tried += 1
        _, _, lst = enumerate_states(B, C, p, 3, want_blocked=True)
        for st in lst: test(st, p, len(B))
        found += len(lst)
    log(f"   blocked states tested: p=11 exhaustive {len(states)}, random (p in 11,13,17; {tried} (A,C)) {found}")
    verdict("5b 3l <= m+f-1+delta on all completely blocked states", not viol, f"{viol[:3]}")
    return viol

# ------------------------------------------------------------------ claim 6
def closure_ok(R, X, p):
    """u=0: is there an ordering of R whose proper prefix sums avoid X? (subset DP)"""
    n = len(R); full = (1 << n) - 1
    ssum = [0] * (1 << n)
    for S in range(1, 1 << n):
        i = (S & -S).bit_length() - 1
        ssum[S] = (ssum[S & (S - 1)] + R[i]) % p
    reach = [False] * (1 << n); reach[0] = True
    for S in range(1 << n):
        if not reach[S]: continue
        for i in range(n):
            if S >> i & 1: continue
            T = S | (1 << i)
            if T != full and ssum[T] in X: continue
            reach[T] = True
    return reach[full]

def claim6():
    log("\n=== Claim 6: two-forbidden-height closure ===")
    rng = random.Random(4750006); fails = []; ninst = 0; ntests = 0
    for p in (17, 19, 23, 29):
        cnt = 0
        while cnt < 60:
            l = rng.randint(3, 8)
            R = rng.sample(range(1, p), l)
            if not zero_sum_free(R, p): continue
            cnt += 1; ninst += 1
            n = len(R)
            vals = set()
            for S in range(1, (1 << n) - 1):
                vals.add(sum(R[i] for i in range(n) if S >> i & 1) % p)
            vals = sorted(vals)
            pairs = list(itertools.combinations(vals, 2)) + [(x,) for x in vals]
            if len(pairs) > 4000: pairs = rng.sample(pairs, 4000)
            for X in pairs:
                ntests += 1
                if not closure_ok(R, set(X), p):
                    fails.append((p, R, X))
        log(f"   p={p}: 60 random zsf R (|R| 3..8) tested")
    # exhaustive at p=17 for |R|=3,4
    p = 17; ex = 0
    for l in (3, 4):
        for R in itertools.combinations(range(1, p), l):
            if not zero_sum_free(R, p): continue
            n = l; vals = sorted({sum(R[i] for i in range(n) if S >> i & 1) % p for S in range(1, (1 << n) - 1)})
            for X in itertools.combinations(vals, 2):
                ex += 1
                if not closure_ok(list(R), set(X), p): fails.append((p, R, X))
    log(f"   random: {ninst} R, {ntests} forbidden sets; exhaustive p=17 |R| in (3,4): {ex} (R, pair) tests")
    verdict("6 two-forbidden-height closure", not fails, f"failures={len(fails)} e.g. {fails[:5]}")

def main():
    t = time.time()
    b8 = claim1()
    claim2()
    claim3()
    claim4()
    claim5(b8)
    claim6()
    log("\n=== Summary ===")
    for k, v in RESULTS.items():
        log(f"  {'PASS' if v else ('NOT CHECKED' if v is None else 'FAIL')}: {k}")
    log(f"total time {time.time()-t:.1f}s")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "twoended_obstruction_verify.log"), "w") as fh:
        fh.write("\n".join(OUT) + "\n")

if __name__ == "__main__":
    main()
