#!/usr/bin/env python3
"""Verify claims of the 'direct dead end' report (minimum-atom absorption, Erdos #475).

Setup: A = B u C zero-sum in F_p^x, C a minimum zero-sum subset (k=|C|).
For an ordering (c_1..c_k) of C and connector d in B:
  F = {w_1,...,w_{k-1}, w_{k-1}+d},  w_j = c_1+...+c_j.
A prefix of B starting with d is valid if its vertices 0, d, d+b_2, ... are
distinct and avoid F.  A remaining set R at height h is a direct dead end if
every r in R gives h+r in visited u F (a final step to 0 is allowed when |R|=1).
'Purely internal' = every r gives h+r in visited (0 counts as visited).
All arithmetic is exact mod p (Python ints)."""
import itertools, random, sys, time
from sympy import isprime

OUT = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s); OUT.append(s); sys.stdout.flush()

RESULTS = {}
def verdict(name, ok, extra=""):
    RESULTS[name] = ok
    log(f"[{'PASS' if ok else 'FAIL'}] {name} {extra}")

def zs_subsets(A, p, size):
    return [S for S in itertools.combinations(sorted(A), size) if sum(S) % p == 0]

def min_zero_sum_size(A, p, upto):
    for s in range(1, upto + 1):
        if zs_subsets(A, p, s):
            return s
    return None

def inverse_free(A, p):
    return all((p - a) % p not in A for a in A)

def forbidden(order, d, p):
    w = list(itertools.accumulate(order))
    w = [x % p for x in w]
    k = len(order)
    return set(w[:k-1]) | {(w[k-2] + d) % p}, w

def is_ap(S, p):
    S = sorted(S)
    if len(S) <= 2: return True
    for a in S:
        for e in range(1, p):
            if {(a + i*e) % p for i in range(len(S))} == set(S):
                return True
    return False

def prefix_state(P, F, p):
    """Return (valid, visited list, height)."""
    v = [0]; h = 0
    for b in P:
        h = (h + b) % p
        v.append(h)
    ok = len(set(v)) == len(v) and not (set(v[1:]) & F)
    return ok, v, h

def classify_step(h, r, visited, F, p, nrem):
    x = (h + r) % p
    if nrem == 1 and x == 0: return "final"
    if x in visited: return "internal"
    if x in F: return "F"
    return "legal"

def dead_end_kind(R, h, visited, F, p):
    """None if not dead end; 'internal' if all blocked by visited; 'mixed' otherwise."""
    kinds = [classify_step(h, r, visited, F, p, len(R)) for r in R]
    if any(k in ("legal", "final") for k in kinds): return None, kinds
    return ("internal" if all(k == "internal" for k in kinds) else "mixed"), kinds

def valid_prefixes(B, d, F, p, length):
    """All valid prefixes of B of given length starting with d."""
    res = []
    if d % p in F: return res
    def rec(P, vis, h, rem):
        if len(P) == length:
            res.append(tuple(P)); return
        for b in sorted(rem):
            x = (h + b) % p
            if x in vis or x in F: continue
            P.append(b); vis.add(x); rem.discard(b)
            rec(P, vis, x, rem)
            P.pop(); vis.discard(x); rem.add(b)
    rec([d], {0, d % p}, d % p, set(B) - {d})
    return res

def full_valid_ordering(B, d, F, p, limit_s=120):
    """DFS for an ordering of B starting with d, simple, avoiding F, closing at 0."""
    t0 = time.time(); n = len(B)
    def rec(P, vis, h, rem):
        if time.time() - t0 > limit_s: raise TimeoutError
        if not rem: return list(P)
        for b in sorted(rem):
            x = (h + b) % p
            if len(rem) == 1:
                if x == 0: return P + [b]
                continue
            if x in vis or x in F: continue
            P.append(b); vis.add(x); rem.discard(b)
            r = rec(P, vis, x, rem)
            if r: return r
            P.pop(); vis.discard(x); rem.add(b)
        return None
    if d in F: return None
    return rec([d], {0, d}, d, set(B) - {d})

def simple_cyclic_ordering(A, p, limit_s=120):
    t0 = time.time(); A = sorted(A)
    def rec(P, vis, h, rem):
        if time.time() - t0 > limit_s: raise TimeoutError
        if not rem: return list(P)
        for b in sorted(rem):
            x = (h + b) % p
            if len(rem) == 1:
                if x == 0: return P + [b]
                continue
            if x in vis: continue
            P.append(b); vis.add(x); rem.discard(b)
            r = rec(P, vis, x, rem)
            if r: return r
            P.pop(); vis.discard(x); rem.add(b)
        return None
    a0 = A[0]  # cyclic: wlog start with a0
    return rec([a0], {0, a0}, a0, set(A) - {a0})

def check_simple_cyclic(order, p):
    v = [x % p for x in itertools.accumulate(order)]
    return len(set(v)) == len(v) and v[-1] == 0

# ------------------------------------------------------------------ Claim 1
def claim1():
    log("=" * 70); log("CLAIM 1: p=29")
    p = 29; C = {14, 18, 26}; B = {2, 6, 7, 8, 9, 10, 12, 13, 24, 25}; A = B | C
    ok = True
    ok &= isprime(p)
    log("sum C =", sum(C) % p, " sum B =", sum(B) % p, " |A| =", len(A), " disjoint:", not (B & C))
    ok &= sum(C) % p == 0 and sum(B) % p == 0 and not (B & C) and 0 not in A
    invf = inverse_free(A, p); log("A inverse-free:", invf); ok &= invf
    z1, z2 = zs_subsets(A, p, 1), zs_subsets(A, p, 2)
    z3 = zs_subsets(A, p, 3)
    log("zero-sum subsets of size 1,2:", z1, z2)
    log("all size-3 zero-sum subsets of A:", z3)
    ok &= not z1 and not z2 and (14, 18, 26) in z3
    zsB = [S for s in range(1, len(B)) for S in zs_subsets(B, p, s)]
    log("B non-atomic: (6,10,13) sum mod p =", (6+10+13) % p, "; # proper zero-sum subsets of B:", len(zsB))
    ok &= (6+10+13) % p == 0
    d = 8
    F, w = forbidden((26, 18, 14), d, p)
    log("ordering (26,18,14), d=8: w =", w, " F =", sorted(F), " AP?", is_ap(F, p))
    ok &= F == {26, 15, 23} and not is_ap(F, p)
    for name, P, Rexp in [("P1", (8, 6, 2, 24, 9, 13), {7, 10, 12, 25}),
                          ("P2", (8, 6, 10, 24, 13, 9), {2, 7, 12, 25})]:
        valid, vis, h = prefix_state(P, F, p)
        R = B - set(P)
        kind, kinds = dead_end_kind(R, h, set(vis), F, p)
        log(f"{name}={P}: vertices {vis} valid={valid}; R={sorted(R)} (expected {sorted(Rexp)}); h={h};"
            f" steps {[(r, (h+r)%p, k) for r, k in zip(sorted(R), [classify_step(h, r, set(vis), F, p, len(R)) for r in sorted(R)])]}; dead-end kind={kind}")
        ok &= valid and R == Rexp and kind == "internal"
    verdict("Claim 1 (instance, F, P1, P2)", ok)
    # table
    claimed = {(18, 26, 14): 5, (18, 14, 26): 4, (26, 18, 14): 5, (26, 14, 18): 3, (14, 18, 26): 2, (14, 26, 18): 2}
    tok = True
    log("Table (d=8): ordering -> F, AP?, #distinct size-4 R that are purely internal dead ends (also #mixed)")
    for order in itertools.permutations(sorted(C)):
        F, w = forbidden(order, d, p)
        pre = valid_prefixes(B, d, F, p, len(B) - 4)
        Rint, Rmix = set(), set()
        for P in pre:
            _, vis, h = prefix_state(P, F, p)
            R = frozenset(B - set(P))
            kind, _ = dead_end_kind(R, h, set(vis), F, p)
            if kind == "internal": Rint.add(R)
            elif kind == "mixed": Rmix.add(R)
        cl = claimed[order]
        ap = is_ap(F, p)
        log(f"  {order}: F={sorted(F)} AP={ap} valid prefixes={len(pre)} internal-dead R count={len(Rint)} (claimed {cl})"
            f" mixed-dead R count={len(Rmix)}; internal sets: {[sorted(x) for x in sorted(Rint, key=sorted)]}")
        tok &= len(Rint) == cl and not ap
    verdict("Claim 1 table (6 orderings)", tok)

# ------------------------------------------------------------------ Claim 2
def claim2():
    log("=" * 70); log("CLAIM 2: p=43")
    p = 43; C = {7, 39, 40}; B = {6, 9, 10, 11, 13, 14, 16, 19, 21, 23, 25, 26, 31, 35, 42}; A = B | C
    ok = sum(C) % p == 0 and sum(B) % p == 0 and not (B & C) and isprime(p)
    log("sum C =", sum(C) % p, " sum B =", sum(B) % p, " |A| =", len(A))
    invf = inverse_free(A, p); log("A inverse-free:", invf)
    z2 = zs_subsets(A, p, 2); z3 = zs_subsets(A, p, 3)
    log("size-2 zero-sum subsets:", z2, "; size-3 zero-sum subsets of A:", z3)
    ok &= invf and not z2
    zsB = [S for s in range(1, len(B)) for S in zs_subsets(B, p, s)][:3]
    log("B non-atomic examples:", zsB)
    d = 23
    orders = [o for o in itertools.permutations(sorted(C)) if forbidden(o, d, p)[0] == {3, 26, 39}]
    log("C-orderings with F={3,26,39} at d=23:", orders)
    ok &= len(orders) >= 1
    order = orders[0]; F, w = forbidden(order, d, p)
    log("using", order, "w =", w, "F =", sorted(F), "AP?", is_ap(F, p))
    P = (23, 10, 11, 13, 42, 25, 14, 19, 35, 9)
    valid, vis, h = prefix_state(P, F, p)
    R = B - set(P)
    log("P =", P, "vertices", vis, "valid", valid, "h =", h, "R =", sorted(R))
    ok &= valid and R == {6, 16, 21, 26, 31}
    steps = {r: classify_step(h, r, set(vis), F, p, len(R)) for r in sorted(R)}
    log("steps from R:", {r: ((h + r) % p, k) for r, k in steps.items()})
    ok &= all(k == "legal" for k in steps.values())
    for r in sorted(R):
        h2 = (h + r) % p; vis2 = set(vis) | {h2}; R2 = R - {r}
        kind, kinds = dead_end_kind(R2, h2, vis2, F, p)
        log(f"  child r={r}: h={h2}, R'={sorted(R2)}, steps {[((h2+x)%p, k) for x, k in zip(sorted(R2), [classify_step(h2, x, vis2, F, p, len(R2)) for x in sorted(R2)])]} -> dead end: {kind}")
        if r in (21, 31): ok &= kind == "internal"
    verdict("Claim 2 (instance, F, prefix, children 21 & 31 internal dead ends)", ok)
    try:
        o = simple_cyclic_ordering(A, p)
        log("A rearrangeable: simple cyclic ordering found:", o, "check:", o is not None and check_simple_cyclic(o, p))
        if o: log("  vertices:", [x % p for x in itertools.accumulate(o)])
    except TimeoutError:
        log("A rearrangeable: DFS timed out")
    try:
        fo = full_valid_ordering(B, d, F, p)
        if fo:
            _, vis, _ = prefix_state(fo, F, p)
            log("F-avoiding full simple ordering of B starting with 23:", fo, "vertices", vis,
                "simple&avoids F&closes:", len(set(vis[:-1])) == len(vis) - 1 and vis[-1] == 0 and not (set(vis[1:-1]) & F))
            # insertion: B-order with C inserted after d? report which insertion works
        else:
            log("NO F-avoiding full simple ordering of B starting with 23 exists (exhaustive)")
        for o2 in itertools.permutations(sorted(C)):
            F2, _ = forbidden(o2, d, p)
            fo2 = full_valid_ordering(B, d, F2, p)
            log(f"  ordering {o2}: F={sorted(F2)} AP={is_ap(F2, p)} full F-avoiding B-order from d=23: {'yes ' + str(fo2) if fo2 else 'NONE'}")
    except TimeoutError:
        log("full ordering DFS timed out")

# ------------------------------------------------------------------ Claim 3
def claim3():
    log("=" * 70); log("CLAIM 3: p=11")
    p = 11; C = {3, 8}; B = {1, 2, 4, 5, 6, 7, 9, 10}
    ok = sum(C) % p == 0 and sum(B) % p == 0
    cands = [(o, d) for o in itertools.permutations(sorted(C)) for d in sorted(B) if forbidden(o, d, p)[0] == {6, 8}]
    log("(ordering, d) giving F={6,8}:", cands)
    P = (9, 1, 4, 10)
    cands = [c for c in cands if c[1] == P[0]]
    ok &= len(cands) >= 1
    o, d = cands[0]; F, _ = forbidden(o, d, p)
    valid, vis, h = prefix_state(P, F, p); R = B - set(P)
    log("P =", P, "vertices", vis, "valid", valid, "R =", sorted(R), "h =", h)
    ok &= valid and R == {2, 5, 6, 7}
    steps = {r: classify_step(h, r, set(vis), F, p, len(R)) for r in sorted(R)}
    log("steps:", {r: ((h + r) % p, k) for r, k in steps.items()})
    legal = [r for r, k in steps.items() if k == "legal"]
    ok &= len(legal) == 2
    for r in legal:
        h2 = (h + r) % p; vis2 = set(vis) | {h2}; R2 = R - {r}
        kind, kinds = dead_end_kind(R2, h2, vis2, F, p)
        log(f"  child r={r}: h={h2}, R'={sorted(R2)}, kinds {dict(zip(sorted(R2), kinds))} -> dead end: {kind}")
        ok &= kind is not None
    log("  (no completion from this prefix:", full_completion_exists(P, B, F, p) is None, ")")
    verdict("Claim 3", ok)

def full_completion_exists(P, B, F, p):
    _, vis, h = prefix_state(P, F, p)
    def rec(vis, h, rem):
        if not rem: return True
        for b in rem:
            x = (h + b) % p
            if len(rem) == 1:
                if x == 0: return True
                continue
            if x in vis or x in F: continue
            if rec(vis | {x}, x, rem - {b}): return True
        return None
    return rec(set(vis), h, frozenset(B - set(P)))

# ------------------------------------------------------------------ Claim 4
def random_instance(p, k, m, rng, tries=20000):
    for _ in range(tries):
        Cl = rng.sample(range(1, p), k - 1)
        c = (-sum(Cl)) % p
        if c == 0 or c in Cl: continue
        C = set(Cl) | {c}
        Bl = rng.sample([x for x in range(1, p) if x not in C], m - 1)
        b = (-sum(Bl)) % p
        if b == 0 or b in Bl or b in C: continue
        B = set(Bl) | {b}; A = B | C
        if min_zero_sum_size(A, p, k - 1) is None:   # no zero-sum subset of size < k
            return B, C
    return None

def claim4(seed=475, budget_s=300):
    log("=" * 70); log("CLAIM 4: depth bounds on random instances")
    rng = random.Random(seed); t0 = time.time()
    stats = dict(inst=0, nodes=0, a_viol=0, a_tight=0, b_hyp=0, b_viol_B=0, b_viol_t=0)
    b_examples = []; a_viol_ex = []; b_viol_ex = []
    per = {}; slack = {}
    plist = [29, 31, 37, 41, 43]
    while time.time() - t0 < budget_s:
        p = rng.choice(plist); k = rng.choice([2, 3, 4]); m = rng.randint(max(k, 5), 10)
        inst = random_instance(p, k, m, rng)
        if inst is None: continue
        B, C = inst
        order = tuple(rng.sample(sorted(C), k)); d = rng.choice(sorted(B))
        F, _ = forbidden(order, d, p)
        if d in F: continue
        stats["inst"] += 1; per[(p, k)] = per.get((p, k), 0) + 1
        node_cap = [200000]
        def rec(P, vis, h, rem):
            if node_cap[0] <= 0: return
            node_cap[0] -= 1; stats["nodes"] += 1
            t = len(P); l = len(rem)
            # (a): internal collisions among remaining labels
            coll = [r for r in rem if (h + r) % p in vis]
            bound = max(0, t - k + 2)
            if len(coll) > bound:
                stats["a_viol"] += 1
                if len(a_viol_ex) < 5: a_viol_ex.append((p, sorted(C), order, sorted(B), d, tuple(P), sorted(coll)))
            if len(coll) == bound and bound > 0: stats["a_tight"] += 1
            # (b)
            if l >= 3:
                legal = all((h + r) % p not in vis and (h + r) % p not in F for r in rem)
                if legal:
                    alldead = True
                    for r in rem:
                        h2 = (h + r) % p; v2 = vis | {h2}
                        if not all((h2 + x) % p in v2 for x in rem if x != r):
                            alldead = False; break
                    if alldead:
                        stats["b_hyp"] += 1
                        mB = len(B)
                        key = (l, k); sl = mB - (3 * l + k - 6)
                        slack[key] = min(slack.get(key, sl), sl)
                        if mB < 3 * l + k - 6:
                            stats["b_viol_B"] += 1
                            if len(b_viol_ex) < 5: b_viol_ex.append((p, sorted(C), order, sorted(B), d, tuple(P), sorted(rem)))
                        if t < 3 * l + k - 6: stats["b_viol_t"] += 1
                        if len(b_examples) < 5: b_examples.append((p, k, len(B), t, l, tuple(P), sorted(rem)))
            for r in sorted(rem):
                x = (h + r) % p
                if x in vis or x in F: continue
                if l == 1: continue
                P.append(r); rem.discard(r); vis.add(x)
                rec(P, vis, x, rem)
                P.pop(); rem.add(r); vis.discard(x)
        rec([d], {0, d}, d, set(B) - {d})
    log("instances:", stats["inst"], "per (p,k):", dict(sorted(per.items())))
    log("prefix nodes examined:", stats["nodes"])
    log("(a) violations:", stats["a_viol"], " nodes where bound attained (>0):", stats["a_tight"], " examples:", a_viol_ex)
    verdict("Claim 4(a) internal-collision bound <= max(0,t-k+2)", stats["a_viol"] == 0)
    log("(b) hypothesis occurrences:", stats["b_hyp"])
    log("(b) violations with m=|B|:", stats["b_viol_B"], " examples:", b_viol_ex)
    log("(b) min slack |B|-(3l+k-6) by (l,k):", dict(sorted(slack.items())))
    log("(b) violations if m were the prefix length t:", stats["b_viol_t"])
    log("(b) sample hypothesis instances (p,k,|B|,t,l,P,R):", b_examples)
    verdict("Claim 4(b) m=|B| >= 3l+k-6", stats["b_viol_B"] == 0,
            "(vacuous: hypothesis never met)" if stats["b_hyp"] == 0 else "")

def claim4_targeted(seed=4751, budget_s=200):
    """Stress (b): exhaustive over smaller B where the hypothesis is likelier."""
    log("-- Claim 4(b) targeted: small m (5..8), all orders of C and all d")
    rng = random.Random(seed); t0 = time.time(); hyp = viol = inst = 0; minslack = None; ex = []
    while time.time() - t0 < budget_s:
        p = rng.choice([29, 31, 37, 41, 43]); k = rng.choice([2, 3, 4]); m = rng.randint(5, 8)
        it = random_instance(p, k, m, rng)
        if it is None: continue
        B, C = it; inst += 1
        for order in itertools.permutations(sorted(C)):
            for d in sorted(B):
                F, _ = forbidden(order, d, p)
                if d in F: continue
                def rec(P, vis, h, rem):
                    nonlocal hyp, viol, minslack
                    l = len(rem)
                    if l >= 3 and all((h + r) % p not in vis and (h + r) % p not in F for r in rem):
                        if all(all((h + r + x) % p in (vis | {(h + r) % p}) for x in rem if x != r) for r in rem):
                            hyp += 1; s = len(B) - (3 * l + k - 6)
                            minslack = s if minslack is None else min(minslack, s)
                            if s < 0:
                                viol += 1
                                if len(ex) < 5: ex.append((p, sorted(C), order, sorted(B), d, tuple(P), sorted(rem)))
                    for r in sorted(rem):
                        x = (h + r) % p
                        if x in vis or x in F or l == 1: continue
                        P.append(r); rem.discard(r); vis.add(x)
                        rec(P, vis, x, rem)
                        P.pop(); rem.add(r); vis.discard(x)
                rec([d], {0, d}, d, set(B) - {d})
    log(f"targeted instances {inst}, hypothesis occurrences {hyp}, violations {viol}, min slack |B|-(3l+k-6) = {minslack}, examples {ex}")
    verdict("Claim 4(b) targeted (small m)", viol == 0, "(vacuous)" if hyp == 0 else "")

if __name__ == "__main__":
    log("deadend_counterex_verify.py  (exact arithmetic mod p; seeds fixed)")
    claim1(); claim2(); claim3(); claim4(); claim4_targeted()
    log("=" * 70); log("SUMMARY:")
    for k, v in RESULTS.items(): log(f"  {'PASS' if v else 'FAIL'}: {k}")
    open(__file__.replace('.py', '.log'), 'w').write("\n".join(OUT) + "\n")
