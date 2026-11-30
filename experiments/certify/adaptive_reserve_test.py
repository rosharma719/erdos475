#!/usr/bin/env python3
"""Adaptive-reserve process test (Graham rearrangement / Erdos #475).

Setup: A subset F_p^*, zero-sum; C a minimum zero-sum subset (k=|C|), B=A\\C (zero-sum),
m=|B|.  Connector d in B, ordering (c_1..c_k) of C, w_j=c_1+..+c_j,
F={w_1..w_{k-1}, w_{k-1}+d}.  ABS target: simple ordering of B starting with d,
vertices avoiding F.

Theorem 148: prefix P (consumed), reserve R zero-sum-free; completions universally
simple iff prefix vertices distinct and every noninitial prefix vertex other than
the endpoint-at-completion avoids -Sigma(R)  (Sigma(R) = subset sums incl. 0).
(Since B is zero-sum, at completion h = -sum(R) and h+Sigma(R) = -Sigma(R).)

Adaptive process, state (V visited prefix vertices incl. 0, h current vertex,
Q unused prefix labels, R reserve).  Moves:
 (a) consume b in Q: t=h+b unvisited, not in F, not in -Sigma(R) unless Q\\{b}=empty
     (then t=-sum(R) automatically: completion).
 (b) release r in R: consume r, R'=R\\{r}; t=h+r unvisited, not in F.  (t not in
     -Sigma(R') is a theorem; it is asserted/counted here.)
 (c) exchange r in R, b in Q: consume r, R'=(R\\{r}) u {b} zero-sum-free; t=h+r
     unvisited, not in F, V u {t} minus {0} avoids -Sigma(R') (t exempt if Q'=empty).
Initial: P=(d), V={0,d}, R zsf subset of B\\{d}, Q=B\\{d}\\R; d not in F; d not in
-Sigma(R) unless Q=empty.  Reserve size never increases, so strict goal
(|R|>=k+1 at completion) forces |R_0|>=k+1 and releases only while |R|>k+1.
Goal: Q=empty with |R|>=k+1 (strict) [or |R|>=1 (relaxed)], then an ordering of R
from the endpoint whose intermediate vertices avoid F (searched).
Every success is verified by building the full ordering of A and checking that all
partial sums are distinct.

Experiments, over every (A,C) (A up to dilation) with m >= 2k+1:
 1. Greedy (no backtracking): prefer (a) (smallest label), else (c) (smallest (r,b)),
    else (b) (smallest r) if |R|-1>=k+1, else fail.  Initial R: (rule) lexicographically
    first valid zsf R, |R|=k+1, preferring |E_B(R)|>=2  [E_B(R)={b in B\\R: R+b zsf}];
    (all) every valid zsf R with |R|=k+1.  All d and C-orders.
 2. Full DFS (memo on (V,Q,R)) over all d, C-orders, initial R (|R|>=k+1),
    deciding strict adaptive success; for failures also relaxed and plain ABS.
 3. Escape tests from the known adversarial prefixes.
usage: adaptive_reserve_test.py [primes] [logfile] [allR_greedy_max_p]
"""
import sys, time, itertools, os
from collections import Counter, defaultdict
from multiprocessing import Pool

T0 = time.time()
sys.setrecursionlimit(10000)


def isprime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))


def canon(A, p):
    best = None
    for lam in range(1, p):
        t = tuple(sorted((lam * a) % p for a in A))
        if best is None or t < best:
            best = t
    return best


def orbit_size(A, p):
    return len({tuple(sorted((lam * a) % p for a in A)) for lam in range(1, p)})


def min_atoms(A, p):
    for k in range(1, len(A) + 1):
        res = [c for c in itertools.combinations(A, k) if sum(c) % p == 0]
        if res:
            return k, res
    return None, []


def rot(bits, h, p):
    h %= p
    return ((bits << h) | (bits >> (p - h))) & ((1 << p) - 1) if h else bits


def is_simple_cyclic(seq, p):
    s, seen = 0, set()
    for x in seq:
        if s in seen:
            return False
        seen.add(s)
        s = (s + x) % p
    return s == 0


def build_A_order(Border, corder):
    d = Border[0]
    return list(corder[:-1]) + [d, corder[-1]] + list(Border[1:])


def Fset_of(corder, d, p):
    w, s = [], 0
    for c in corder[:-1]:
        s = (s + c) % p
        w.append(s)
    return set(w) | {(w[-1] + d) % p}


def complete_R(Rlist, h, Fset, p):
    n = len(Rlist)
    fullm = (1 << n) - 1
    def dfs(used, s, order):
        if used == fullm:
            return list(order)
        for i in range(n):
            if not used >> i & 1:
                t = (s + Rlist[i]) % p
                if (used | (1 << i)) != fullm and t in Fset:
                    continue
                order.append(Rlist[i])
                r = dfs(used | (1 << i), t, order)
                if r:
                    return r
                order.pop()
        return None
    return dfs(0, h, [])


class Ctx:
    """Per-(A,C) context with cached subset-sum data over masks of B."""
    def __init__(self, B, C, p):
        self.B, self.C, self.p, self.m, self.k = list(B), tuple(C), p, len(B), len(C)
        self._sig = {0: 1}
        self._zsf = {0: True}
        self._neg = {}
        self.stats = Counter()

    def sig(self, M):
        r = self._sig.get(M)
        if r is None:
            low = (M & -M).bit_length() - 1
            s = self.sig(M & (M - 1))
            r = s | rot(s, self.B[low], self.p)
            self._sig[M] = r
        return r

    def zsf(self, M):
        r = self._zsf.get(M)
        if r is None:
            low = (M & -M).bit_length() - 1
            rest = M & (M - 1)
            r = self.zsf(rest) and not (self.sig(rest) >> ((-self.B[low]) % self.p)) & 1
            self._zsf[M] = r
        return r

    def negsig(self, M):
        r = self._neg.get(M)
        if r is None:
            s, p, r = self.sig(M), self.p, 0
            for x in range(p):
                if s >> x & 1:
                    r |= 1 << ((-x) % p)
            self._neg[M] = r
        return r

    def rlist(self, M):
        return [self.B[i] for i in range(self.m) if M >> i & 1]


def moves(ctx, h, V, Q, R, Fb, minR, kinds='abc'):
    """Yield legal moves in priority order: (a) by label, (c) by (r,b), (b) by r.
    Each yields (kind, label_consumed, t, Q', R', completion)."""
    p, B, m = ctx.p, ctx.B, ctx.m
    nR = bin(R).count("1")
    NR = ctx.negsig(R)
    for i in range(m):
        if Q >> i & 1:
            t = (h + B[i]) % p
            if V >> t & 1 or Fb >> t & 1:
                continue
            Q2 = Q & ~(1 << i)
            if Q2:
                if NR >> t & 1:
                    continue
            yield ('a', B[i], t, Q2, R, Q2 == 0)
    if 'c' not in kinds:
        return
    for j in range(m):
        if R >> j & 1:
            t = (h + B[j]) % p
            if V >> t & 1 or Fb >> t & 1:
                continue
            Rm = R & ~(1 << j)
            for i in range(m):
                if Q >> i & 1:
                    R2 = Rm | (1 << i)
                    if not ctx.zsf(R2):
                        continue
                    Q2 = Q & ~(1 << i)
                    N2 = ctx.negsig(R2)
                    if Q2:
                        if (V | (1 << t)) & N2 != 1:
                            continue
                    else:
                        if V & N2 != 1:
                            continue
                    yield ('c', B[j], t, Q2, R2, Q2 == 0)
    if nR - 1 >= minR:
        for j in range(m):
            if R >> j & 1:
                t = (h + B[j]) % p
                if V >> t & 1 or Fb >> t & 1:
                    continue
                R2 = R & ~(1 << j)
                ctx.stats['release_checked'] += 1
                if ctx.negsig(R2) >> t & 1:
                    ctx.stats['release_auto_VIOLATION'] += 1
                    continue
                yield ('b', B[j], t, Q, R2, False)


def finish(ctx, t, R, Fset, corder, pref, k, strict_tag):
    """At completion: check endpoint, |R|, search R-ordering, verify full A-ordering."""
    p = ctx.p
    Rl = ctx.rlist(R)
    assert t == (-sum(Rl)) % p
    tail = complete_R(Rl, t, Fset, p)
    if tail is None:
        if len(Rl) >= k + 1:
            ctx.stats['tail_fail_bigR'] += 1
        else:
            ctx.stats['tail_fail_smallR'] += 1
        return None
    Bord = pref + tail
    Aord = build_A_order(Bord, corder)
    assert sorted(Aord) == sorted(ctx.B + list(ctx.C))
    assert is_simple_cyclic(Aord, p), (ctx.B, ctx.C, Aord)
    return dict(Bord=Bord, Aord=Aord, Rfinal=Rl, tail=tail)


def greedy_run(ctx, d, di, corder, Fset, Fb, R0, kinds='abc'):
    """Deterministic greedy. Returns (ok, info)."""
    p, k = ctx.p, ctx.k
    full = (1 << ctx.m) - 1
    Q = full & ~(1 << di) & ~R0
    R, h, V = R0, d, 1 | (1 << d)
    pref, hist = [d], []
    if Q == 0:
        r = finish(ctx, h, R, Fset, corder, pref, k, True)
        return (r is not None), dict(hist=hist, res=r, why=None if r else 'tail')
    while True:
        mv = next(moves(ctx, h, V, Q, R, Fb, k + 1, kinds), None)
        if mv is None:
            return False, dict(hist=hist, why='stuck', pref=pref, R=ctx.rlist(R),
                               Q=ctx.rlist(Q), h=h)
        kind, lab, t, Q, R, comp = mv
        hist.append(kind)
        pref.append(lab)
        h, V = t, V | (1 << t)
        if comp:
            r = finish(ctx, h, R, Fset, corder, pref, k, True)
            return (r is not None), dict(hist=hist, res=r, why=None if r else 'tail')


def full_search(ctx, d, di, corder, Fset, Fb, R0, minR, memo, budget, kinds='abc'):
    """DFS from initial state; memo = set of failed (V,Q,R) (shared per (d,corder,minR))."""
    p, k = ctx.p, ctx.k
    full = (1 << ctx.m) - 1
    Q0 = full & ~(1 << di) & ~R0
    if Q0 == 0:
        r = finish(ctx, d, R0, Fset, corder, [d], k, minR > 1)
        return r
    pref = [d]
    hist = []

    def dfs(h, V, Q, R):
        key = (V, Q, R)
        if key in memo:
            return None
        budget[0] -= 1
        if budget[0] < 0:
            raise TimeoutError
        for kind, lab, t, Q2, R2, comp in moves(ctx, h, V, Q, R, Fb, minR, kinds):
            pref.append(lab); hist.append(kind)
            if comp:
                r = finish(ctx, t, R2, Fset, corder, pref, k, minR > 1)
                if r is not None:
                    r['hist'] = list(hist)
                    return r
            else:
                r = dfs(t, V | (1 << t), Q2, R2)
                if r is not None:
                    return r
            pref.pop(); hist.pop()
        memo.add(key)
        return None
    return dfs(d, 1 | (1 << d), Q0, R0)


def initial_ok(ctx, d, di, R0):
    full = (1 << ctx.m) - 1
    Q0 = full & ~(1 << di) & ~R0
    if Q0 and (ctx.negsig(R0) >> d & 1):
        return False
    return True


def plain_abs(B, C, p):
    for d in B:
        for corder in itertools.permutations(C):
            F = Fset_of(corder, d, p)
            if d in F:
                continue
            rest = [b for b in B if b != d]
            def dfs(remaining, s, vis, order):
                if not remaining:
                    return order if s == 0 else None
                for b in list(remaining):
                    t = (s + b) % p
                    if len(remaining) == 1:
                        if t != 0:
                            continue
                    elif t in F or t in vis:
                        continue
                    r = dfs(remaining - {b}, t, vis | {t}, order + [b])
                    if r:
                        return r
                return None
            r = dfs(frozenset(rest), d, {0, d}, [d])
            if r:
                return dict(d=d, corder=corder, Bord=r)
    return None


def analyse(args):
    A, C, p, w, allR, percombo = args
    Cs = set(C)
    B = [a for a in A if a not in Cs]
    m, k = len(B), len(C)
    ctx = Ctx(B, C, p)
    full = (1 << m) - 1
    res = dict(A=A, C=C, p=p, w=w, m=m, k=k)
    # zsf subsets of size k+1 / >= k+1
    zs = [M for M in range(1, full + 1) if bin(M).count("1") >= k + 1 and ctx.zsf(M)]
    res['has_reserve'] = bool(zs)
    zk1 = sorted((M for M in zs if bin(M).count("1") == k + 1),
                 key=lambda M: tuple(sorted(ctx.rlist(M))))
    def E(M):
        return sum(1 for i in range(m) if not M >> i & 1 and ctx.zsf(M | (1 << i)))
    combos = []
    for di, d in enumerate(B):
        for corder in itertools.permutations(C):
            F = Fset_of(corder, d, p)
            if d in F:
                continue
            Fb = sum(1 << x for x in F)
            combos.append((di, d, corder, F, Fb))
    # ---- Exp 1: greedy
    rule_a_succ = 0; rule_a_ok = False
    rule_ok = False; rule_runs = 0; rule_succ = 0; rule_wit = None
    all_runs = 0; all_succ = 0; all_ok = False
    why = Counter()
    for di, d, corder, F, Fb in combos:
        valid = [M for M in zk1 if not M >> di & 1 and initial_ok(ctx, d, di, M)]
        if valid:
            pref2 = [M for M in valid if E(M) >= 2]
            R0 = (pref2 or valid)[0]
            ok, info = greedy_run(ctx, d, di, corder, F, Fb, R0)
            oka, _ = greedy_run(ctx, d, di, corder, F, Fb, R0, 'a')
            rule_a_succ += oka; rule_a_ok = rule_a_ok or oka
            rule_runs += 1
            if ok:
                rule_succ += 1
                if not rule_ok:
                    rule_ok = True
                    rule_wit = dict(d=d, corder=corder, R0=ctx.rlist(R0), F=sorted(F), **info)
            else:
                why[info['why']] += 1
        if allR:
            for R0 in valid:
                ok, info = greedy_run(ctx, d, di, corder, F, Fb, R0)
                all_runs += 1
                if ok:
                    all_succ += 1; all_ok = True
    res.update(rule_a_succ=rule_a_succ, rule_a_ok=rule_a_ok, rule_ok=rule_ok, rule_runs=rule_runs, rule_succ=rule_succ, rule_wit=rule_wit,
               all_runs=all_runs, all_succ=all_succ, all_ok=all_ok, greedy_why=why)
    # ---- Exp 2: full search
    budget = [2_000_000]
    res['full_ok'] = None; res['full_wit'] = None; res['timeout'] = False
    try:
        found = None; fa = False
        cf = ca = 0; rescue = None
        for di, d, corder, F, Fb in combos:
            fc = None
            memo = set()
            for R0 in zs:
                if R0 >> di & 1 or not initial_ok(ctx, d, di, R0):
                    continue
                r = full_search(ctx, d, di, corder, F, Fb, R0, k + 1, memo, budget)
                if r is not None:
                    fc = dict(d=d, corder=corder, R0=ctx.rlist(R0), F=sorted(F), **r)
                    break
            # a-only (fixed reserve = strict prefix-remainder lemma (i)-(v)) for this combo
            ac = False
            if fc is not None:
                memo = set()
                for R0 in zs:
                    if R0 >> di & 1 or not initial_ok(ctx, d, di, R0):
                        continue
                    if full_search(ctx, d, di, corder, F, Fb, R0, k + 1, memo, budget, 'a'):
                        ac = True
                        break
            cf += fc is not None; ca += ac
            if fc and not ac and rescue is None:
                rescue = fc
            if fc and found is None:
                found = fc
            fa = fa or ac
            if not percombo and found:
                break
        res['full_ok'] = found is not None
        res['full_wit'] = found
        res['aonly_ok'] = fa
        res['combos'] = len(combos); res['combo_full'] = cf; res['combo_aonly'] = ca
        res['rescue'] = rescue
        assert not (fa and not found)
        if not found:
            # relaxed: any initial zsf R (nonempty), completion with |R|>=1
            zall = [M for M in range(1, full + 1) if ctx.zsf(M)]
            rf = None
            for di, d, corder, F, Fb in combos:
                memo = set()
                for R0 in zall:
                    if R0 >> di & 1 or not initial_ok(ctx, d, di, R0):
                        continue
                    r = full_search(ctx, d, di, corder, F, Fb, R0, 1, memo, budget)
                    if r is not None:
                        rf = dict(d=d, corder=corder, R0=ctx.rlist(R0), **r)
                        break
                if rf:
                    break
            res['relaxed_ok'] = rf is not None
            res['relaxed_wit'] = rf
            res['abs'] = plain_abs(B, C, p)
    except TimeoutError:
        res['timeout'] = True
    res['stats'] = dict(ctx.stats)
    return res


def gen_instances(p, allR, percombo):
    seen = set()
    rest = list(range(2, p))
    for n in range(2, p):
        for T in itertools.combinations(rest, n - 1):
            if (1 + sum(T)) % p:
                continue
            A = (1,) + T
            c = canon(A, p)
            if c in seen:
                continue
            seen.add(c)
            k, atoms = min_atoms(c, p)
            if len(c) - k < 2 * k + 1:
                continue
            w = orbit_size(c, p)
            for Cc in atoms:
                yield (c, Cc, p, w, allR, percombo)


# ---------------- Exp 3: adversarial states ----------------
def escape_test(log, p, C, B, corder, d, prefix, full_budget=3_000_000):
    log(f"  p={p} C={C} B={B} C-order={corder} d={d} prefix={prefix}")
    ctx = Ctx(sorted(B), C, p)
    Bs = ctx.B; m, k = ctx.m, len(C)
    idx = {b: i for i, b in enumerate(Bs)}
    F = Fset_of(corder, d, p); Fb = sum(1 << x for x in F)
    verts, s = [0], 0
    for b in prefix:
        s = (s + b) % p; verts.append(s)
    log(f"    F={sorted(F)} prefix vertices={verts} distinct={len(set(verts))==len(verts)} "
        f"avoid F={not (set(verts[1:]) & F)}")
    remaining = sorted(set(Bs) - set(prefix))
    Rl = remaining; Rm = sum(1 << idx[b] for b in Rl)
    NR = ctx.negsig(Rm)
    bad = [v for v in verts[1:-1] if NR >> v & 1]
    log(f"    remaining labels={remaining} zsf={ctx.zsf(Rm)} -Sigma(R) hits noninitial "
        f"non-endpoint prefix vertices: {bad}  (h={verts[-1]}, -sum R={(-sum(Rl)) % p})")
    for j in range(1, len(prefix) + 1):
        P = list(prefix[:j]); h = verts[j]; V = 0
        for v in verts[:j + 1]:
            V |= 1 << v
        rem = [b for b in Bs if b not in P]
        tot = strict = relaxed = 0
        best = None; ex = None
        for r in range(1, len(rem) + 1):
            for Rs in itertools.combinations(rem, r):
                R = sum(1 << idx[b] for b in Rs)
                if not ctx.zsf(R):
                    continue
                Q = sum(1 << idx[b] for b in rem) & ~R
                N = ctx.negsig(R)
                if Q:
                    if V & N != 1:
                        continue
                else:
                    if V & N != 1 | (1 << h):
                        continue
                tot += 1
                for minR, tag in ((k + 1, 's'), (1, 'r')):
                    if minR > r:
                        continue
                    memo = set(); budget = [full_budget]
                    pref = list(P)
                    if Q == 0:
                        out = finish(ctx, h, R, F, corder, pref, k, True)
                    else:
                        out = _dfs_from(ctx, h, V, Q, R, F, Fb, corder, pref, minR, memo, budget)
                    if out:
                        if tag == 's':
                            strict += 1
                            if ex is None:
                                ex = (list(Rs), out)
                        else:
                            relaxed += 1
                            if best is None:
                                best = (list(Rs), out)
        log(f"    depth j={j} prefix={P} h={h}: admissible reserves R subset remaining = {tot}; "
            f"strict-escape (|R|>=k+1 kept) from {strict}; relaxed-escape from {relaxed}")
        if ex:
            log(f"       strict example R0={ex[0]} Bord={ex[1]['Bord']} moves={ex[1].get('hist')} "
                f"Rfinal={ex[1]['Rfinal']} Aord={ex[1]['Aord']}")
        elif best:
            log(f"       relaxed example R0={best[0]} Bord={best[1]['Bord']} moves={best[1].get('hist')} "
                f"Rfinal={best[1]['Rfinal']}")
    # whole-instance adaptive search with this d, C-order
    log(f"    whole instance, this (d, C-order), all initial reserves |R|>=k+1:")
    di = idx[d]; full = (1 << m) - 1
    zs = [M for M in range(1, full + 1) if bin(M).count("1") >= k + 1 and ctx.zsf(M)
          and not M >> di & 1 and initial_ok(ctx, d, di, M)]
    memo = set(); budget = [full_budget * 5]
    found = None
    try:
        for R0 in sorted(zs, key=lambda M: bin(M).count("1")):
            r = full_search(ctx, d, di, corder, F, Fb, R0, k + 1, memo, budget)
            if r:
                found = (ctx.rlist(R0), r); break
        if found:
            log(f"      SUCCESS R0={found[0]} Bord={found[1]['Bord']} moves={found[1].get('hist')} "
                f"Rfinal={found[1]['Rfinal']} Aord={found[1]['Aord']}")
        else:
            log(f"      no strict adaptive success ({len(zs)} initial reserves)")
    except TimeoutError:
        log("      budget exhausted")
    log(f"    stats {dict(ctx.stats)}")


def _dfs_from(ctx, h0, V0, Q0, R0, F, Fb, corder, pref, minR, memo, budget):
    k = ctx.k
    hist = []
    def dfs(h, V, Q, R):
        key = (V, Q, R)
        if key in memo:
            return None
        budget[0] -= 1
        if budget[0] < 0:
            raise TimeoutError
        for kind, lab, t, Q2, R2, comp in moves(ctx, h, V, Q, R, Fb, minR):
            pref.append(lab); hist.append(kind)
            if comp:
                r = finish(ctx, t, R2, F, corder, pref, k, True)
                if r is not None:
                    r['hist'] = list(hist); return r
            else:
                r = dfs(t, V | (1 << t), Q2, R2)
                if r is not None:
                    return r
            pref.pop(); hist.pop()
        memo.add(key)
        return None
    try:
        return dfs(h0, V0, Q0, R0)
    except TimeoutError:
        return None


def main():
    primes = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [13, 17, 19]
    logfile = sys.argv[2] if len(sys.argv) > 2 else __file__.replace(".py", ".log")
    allR_max = int(sys.argv[3]) if len(sys.argv) > 3 else 19
    out = []
    def log(*a):
        s = " ".join(str(x) for x in a)
        print(s, flush=True)
        out.append(s)
        with open(logfile, "w") as f:
            f.write("\n".join(out) + "\n")
    log("adaptive_reserve_test: primes", primes, f"(all-R greedy for p<={allR_max})")
    allres = []
    with Pool(os.cpu_count() or 4) as pool:
        for p in primes:
            assert isprime(p)
            t1 = time.time()
            insts = list(gen_instances(p, p <= allR_max, p <= allR_max))
            rs = pool.map(analyse, insts, chunksize=4)
            allres.extend(rs)
            log(f"p={p}: {len(insts)} (A,C) orbit-instances with m>=2k+1, {time.time()-t1:.1f}s")

    log("")
    log("EXP 1+2 by (p,k,m).  inst | noRes = B has no zsf subset of size k+1 | "
        "G-rule: (A,C) with some (d,Corder) succeeding under rule-R greedy; runs succ/total | "
        "G-all: (A,C) with some (d,Corder,R) greedy success; runs succ/total | "
        "FULL: strict adaptive DFS success (a-only = fixed reserve, i.e. strict prefix-remainder lemma) | "
        "among FULL failures: relaxed adaptive success, plain ABS success")
    by = defaultdict(list)
    for r in allres:
        by[(r['p'], r['k'], r['m'])].append(r)
    tot = defaultdict(Counter)
    for key in sorted(by):
        rs = by[key]
        c = Counter()
        for r in rs:
            c['inst'] += 1; c['w'] += r['w']
            c['nores'] += not r['has_reserve']
            c['grule'] += r['rule_ok']; c['grule_w'] += r['w'] * r['rule_ok']
            c['ga'] += r['rule_a_ok']; c['gasucc'] += r['rule_a_succ']
            c['rruns'] += r['rule_runs']; c['rsucc'] += r['rule_succ']
            c['gall'] += r['all_ok']; c['aruns'] += r['all_runs']; c['asucc'] += r['all_succ']
            c['full'] += bool(r['full_ok']); c['full_w'] += r['w'] * bool(r['full_ok'])
            c['to'] += r['timeout']
            c['aonly'] += bool(r.get('aonly_ok'))
            c['cmb'] += r.get('combos', 0); c['cmbf'] += r.get('combo_full', 0)
            c['cmba'] += r.get('combo_aonly', 0); c['resc'] += r.get('rescue') is not None
            if r['full_ok'] is False:
                c['relax'] += bool(r.get('relaxed_ok')); c['abs'] += r.get('abs') is not None
        tot[key[0]].update(c)
        log(f"  p={key[0]:2d} k={key[1]} m={key[2]:2d} inst={c['inst']:5d} noRes={c['nores']:4d} "
            f"G-rule={c['grule']:5d} ({c['rsucc']}/{c['rruns']}) "
            f"G-rule-aonly={c['ga']:5d} ({c['gasucc']}) G-all={c['gall']:5d} ({c['asucc']}/{c['aruns']}) "
            f"FULL={c['full']:5d} (a-only {c['aonly']:5d}) (d,Corder): full {c['cmbf']}/a-only {c['cmba']}/{c['cmb']} [fail: relaxed {c['relax']}, ABS {c['abs']}] timeouts={c['to']}")
    log("")
    log("TOTALS per p (orbit counts; [weighted by A-orbit size]):")
    for p in primes:
        c = tot[p]
        hasres = c['inst'] - c['nores']
        fr = lambda a, b: f"{a}/{b}={a/b:.4f}" if b else f"{a}/0"
        log(f"  p={p}: (d,Corder) pairs: strict adaptive {fr(c['cmbf'], c['cmb'])}, fixed-R a-only {fr(c['cmba'], c['cmb'])}"
            f" (per-combo counts only where computed)")
        log(f"  p={p}: inst={c['inst']} [{c['w']}] with-reserve={hasres}  "
            f"G-rule (A,C) {fr(c['grule'], hasres)} [w {c['grule_w']}] runs {fr(c['rsucc'], c['rruns'])}  "
            f"G-rule a-only (A,C) {fr(c['ga'], hasres)} runs {fr(c['gasucc'], c['rruns'])}  "
            f"G-all (A,C) {fr(c['gall'], hasres)} runs {fr(c['asucc'], c['aruns'])}  "
            f"FULL {fr(c['full'], hasres)} [w {c['full_w']}] a-only(fixed R) {fr(c['aonly'], hasres)} timeouts={c['to']}")
    # verification stats
    st = Counter()
    for r in allres:
        st.update(r['stats'])
    log("")
    log("Verification counters (all runs):", dict(st))
    log("  release_auto_VIOLATION must be 0 (theorem: released vertex avoids -Sigma(R')); "
        "tail_fail_bigR = completions with |R|>=k+1 whose R could not be ordered avoiding F")
    gw = Counter()
    for r in allres:
        gw.update(r['greedy_why'])
    log("Rule-greedy failure reasons (runs):", dict(gw))

    def key(r):
        return (r['p'], len(r['A']), r['A'], r['C'])
    withres = [r for r in allres if r['has_reserve']]
    log("")
    fails = sorted([r for r in withres if r['full_ok'] is False], key=key)
    log(f"FULL-SEARCH STRICT FAILURES (with a size-(k+1) zsf reserve available): {len(fails)}")
    for r in fails[:20]:
        ab = r.get('abs')
        rw = r.get('relaxed_wit')
        log(f"  p={r['p']} A={r['A']} C={r['C']} k={r['k']} m={r['m']} relaxed={'ok' if rw else 'FAIL'} "
            f"ABS={'ok d=%s Corder=%s Bord=%s' % (ab['d'], ab['corder'], ab['Bord']) if ab else 'FAIL'}")
        if rw:
            log(f"      relaxed witness d={rw['d']} Corder={rw['corder']} R0={rw['R0']} Bord={rw['Bord']} "
                f"moves={rw.get('hist')} Rfinal={rw['Rfinal']}")
    log(f"  by (p,k,m): {sorted(Counter((r['p'], r['k'], r['m']) for r in fails).items())}")
    rs_ = sorted([r for r in allres if r.get('rescue')], key=key)
    log(f"(d,Corder) RESCUES (adaptive strict succeeds, fixed-R a-only fails): instances {len(rs_)}")
    for r in rs_[:8]:
        fw = r['rescue']
        log(f"  p={r['p']} A={r['A']} C={r['C']} d={fw['d']} Corder={fw['corder']} R0={fw['R0']} F={fw['F']} "
            f"moves={fw.get('hist')} Bord={fw['Bord']} Rfinal={fw['Rfinal']} Aord={fw['Aord']}")
    to = [r for r in allres if r['timeout']]
    log(f"TIMEOUTS: {len(to)} {[(r['p'], r['A'], r['C']) for r in to[:10]]}")
    gf = sorted([r for r in withres if not r['rule_ok']], key=key)
    log("")
    log(f"RULE-GREEDY (A,C) FAILURES: {len(gf)}; by (p,k,m): "
        f"{sorted(Counter((r['p'], r['k'], r['m']) for r in gf).items())}; smallest 10:")
    for r in gf[:10]:
        fw = r['full_wit']
        log(f"  p={r['p']} A={r['A']} C={r['C']} k={r['k']} m={r['m']} G-all={'ok' if r['all_ok'] else 'FAIL'} "
            f"reasons={dict(r['greedy_why'])} FULL={'ok' if fw else r['full_ok']}")
        if fw:
            log(f"      full witness d={fw['d']} Corder={fw['corder']} R0={fw['R0']} Bord={fw['Bord']} "
                f"moves={fw.get('hist')} Rfinal={fw['Rfinal']} Aord={fw['Aord']}")
    ga = sorted([r for r in withres if r['p'] <= allR_max and not r['all_ok']], key=key)
    log(f"ALL-R GREEDY (A,C) FAILURES: {len(ga)}")
    for r in ga[:10]:
        log(f"  p={r['p']} A={r['A']} C={r['C']} k={r['k']} m={r['m']} FULL={r['full_ok']}")
    log("")
    log("Sample rule-greedy witnesses (smallest per p):")
    for p in primes:
        rs = sorted([r for r in allres if r['p'] == p and r['rule_ok']], key=key)[:2]
        for r in rs:
            g = r['rule_wit']
            log(f"  p={p} A={r['A']} C={r['C']} d={g['d']} Corder={g['corder']} R0={g['R0']} F={g['F']} "
                f"moves={g['hist']} Bord={g['res']['Bord']} Aord={g['res']['Aord']}")
    # move usage in full witnesses
    mu = Counter()
    for r in allres:
        if r['full_wit']:
            h = r['full_wit'].get('hist') or []
            mu['b' if 'b' in h else ('c' if 'c' in h else 'a-only')] += 1
    log("Full-search witnesses by move types used (first witness found):", dict(mu))

    log("")
    log("EXP 3: escape from known adversarial states")
    escape_test(log, 29, (14, 18, 26), [2, 6, 7, 8, 9, 10, 12, 13, 24, 25], (26, 18, 14), 8,
                [8, 6, 2, 24, 9, 13])
    escape_test(log, 43, (7, 39, 40), [6, 9, 10, 11, 13, 14, 16, 19, 21, 23, 25, 26, 31, 35, 42],
                (39, 7, 40), 23, [23, 10, 11, 13, 42, 25, 14, 19, 35, 9])
    log(f"total time {time.time() - T0:.1f}s")


if __name__ == "__main__":
    main()
