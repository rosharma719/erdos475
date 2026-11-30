#!/usr/bin/env python3
"""Big-tail construction test (Graham rearrangement / Erdos #475).

Setup: A subset F_p^*, zero-sum; C a minimum zero-sum subset (k=|C|), B=A\\C, m=|B|.
Connector d in B, ordering (c_1..c_k) of C, w_j = c_1+..+c_j,
F = {w_1..w_{k-1}, w_{k-1}+d}.
Theorem 148: prefix P (ordered, starting with d) of B with remainder R=B\\P gives
universally simple completions iff prefix vertices 0,x_1..x_l=h distinct,
R zero-sum-free, (h+Sigma(R)) cap {x_0..x_l} = {0,h}.  (Sigma(R) includes 0.)

Depth-bound idea under test: with l labels remaining, purely internal dead ends
need 2l <= m-k+2.  So if |R| > (m-k+2)/2 the prefix stage should never meet purely
internal dead ends; only external ones (F, and -Sigma(R) via (iii)).

Per non-degenerate (A,C) (m>=2), exhaustive over A up to dilation:
 1. zmax = max |zero-sum-free subset of B|; compare with (m-k+2)/2.
 2. Big-tail construction: R subset B zsf, |R| > (m-k+2)/2, |E_B(R)| >= 2
    (E_B(R) = {b in B\\R : R+b zsf}), d in B\\R, C-ordering, ordered prefix P of
    B\\R starting with d (exhaustive DFS) with (i) distinct vertices avoiding F,
    (iii), and an ordering of R whose intermediate vertices avoid F.
    Witnesses are verified by building the full ordering of A and checking
    simplicity.
 3. In successes: plain greedy prefix (random legal next label, no backtracking,
    <=50 restarts) -- (a) on the witness triple (R,d,C-order), (b) with each
    restart drawing a random admissible triple.  Greedy failures are classified:
    internal stuck (every remaining P-label hits an already visited vertex),
    external stuck (no free move, at least one blocked only by F),
    (iii) failure, tail failure.
Also measured directly (exhaustive DFS over prefixes for every admissible
triple): number of purely-internal dead-end nodes encountered (should be 0 by the
depth bound) vs external dead ends.
Exact arithmetic mod p; standard library only.
usage: big_tail_test.py [primes] [logfile] [timecap_seconds]
"""
import sys, time, itertools, random
from collections import Counter, defaultdict
from multiprocessing import Pool

T0 = time.time()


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
    full = (1 << p) - 1
    h %= p
    return ((bits << h) | (bits >> (p - h))) & full if h else bits


def is_simple_cyclic(seq, p):
    s, seen = 0, set()
    for x in seq:
        if s in seen:
            return False
        seen.add(s)
        s = (s + x) % p
    return s == 0


def zsf_subsets(B, p):
    """All nonempty zero-sum-free subsets of B as (mask, size, sumset-bits incl 0)."""
    m = len(B)
    out = []
    def rec(start, mask, size, S):
        for i in range(start, m):
            b = B[i]
            if (S >> ((-b) % p)) & 1:
                continue
            S2 = S | rot(S, b, p)
            out.append((mask | (1 << i), size + 1, S2))
            rec(i + 1, mask | (1 << i), size + 1, S2)
    rec(0, 0, 0, 1)
    return out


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


def build_A_order(Border, corder):
    d = Border[0]
    return list(corder[:-1]) + [d, corder[-1]] + list(Border[1:])


def Fset_of(corder, d, p):
    w, s = [], 0
    for c in corder[:-1]:
        s = (s + c) % p
        w.append(s)
    return set(w) | {(w[-1] + d) % p}


def prefix_dfs(Plist, d, h, SR, Fset, p, Rlist, stats):
    """Exhaustive DFS over orderings of Plist starting with d.  Returns (pref, tail)
    or None.  Records dead-end node types into stats."""
    rest0 = list(Plist)
    rest0.remove(d)
    target = 1 | (1 << h)
    def dfs(rest, x, vis, pref):
        if not rest:
            if rot(SR, h, p) & vis == target:
                tail = complete_R(Rlist, h, Fset, p)
                if tail is not None:
                    return (list(pref), tail)
                stats["tailfail"] += 1
            else:
                stats["iiifail"] += 1
            return None
        moved = False
        ext_block = False
        for i, b in enumerate(rest):
            if i and b == rest[i - 1]:
                continue
            t = (x + b) % p
            if (vis >> t) & 1:
                continue
            if t in Fset:
                ext_block = True
                continue
            moved = True
            pref.append(b)
            r = dfs(rest[:i] + rest[i + 1:], t, vis | (1 << t), pref)
            pref.pop()
            if r:
                return r
        if not moved:
            stats["ext_dead" if ext_block else "int_dead"] += 1
            if not ext_block:
                # also blocked for R-labels? (all remaining B-labels collide internally)
                allB = all((vis >> ((x + b) % p)) & 1 for b in Rlist)
                stats["int_dead_allB" if allB else "int_dead_Ponly"] += 1
                if "int_ex" not in stats.__dict__:
                    stats.__dict__["int_ex"] = dict(pref=list(pref), rest=list(rest), x=x,
                        R=list(Rlist), F=sorted(Fset), allB=allB,
                        vis=[v for v in range(p) if vis >> v & 1])
        return None
    if d in Fset:
        return None
    return dfs(rest0, d, 1 | (1 << d), [d])


def greedy_once(Plist, d, h, SR, Fset, p, Rlist, rng):
    """One greedy run; returns ('ok', pref, tail) or (reason,)."""
    if d in Fset:
        return ("dF",)
    rest = list(Plist)
    rest.remove(d)
    x, vis, pref = d, 1 | (1 << d), [d]
    while rest:
        legal, extb = [], False
        for i, b in enumerate(rest):
            t = (x + b) % p
            if (vis >> t) & 1:
                continue
            if t in Fset:
                extb = True
                continue
            legal.append(i)
        if not legal:
            return ("ext_stuck",) if extb else ("int_stuck",)
        i = rng.choice(legal)
        b = rest.pop(i)
        x = (x + b) % p
        vis |= 1 << x
        pref.append(b)
    if rot(SR, h, p) & vis != (1 | (1 << h)):
        return ("iii",)
    tail = complete_R(Rlist, h, Fset, p)
    if tail is None:
        return ("tail",)
    return ("ok", pref, tail)


def analyse(args):
    A, C, p, w = args
    r = analyse_E(A, C, p, w, 2)
    if r["big"] and not r["applicable"]:
        r0 = analyse_E(A, C, p, w, 0)
        r["relaxE"] = dict(applicable=r0["applicable"], success=r0["success"],
                           int_dead=r0["int_dead"], witness=r0["witness"])
    r["maxE_bigR"] = r.get("maxE_bigR")
    return r


def analyse_E(A, C, p, w, Emin):
    k = len(C)
    Cs = set(C)
    B = [a for a in A if a not in Cs]
    m = len(B)
    subs = zsf_subsets(B, p)
    zmax = max(s for _, s, _ in subs)
    thr2 = m - k + 2  # need 2|R| > thr2
    res = dict(A=A, C=C, k=k, m=m, w=w, zmax=zmax, big=(2 * zmax > thr2),
               nR=0, applicable=False, success=False, witness=None,
               int_dead=0, ext_dead=0, iiifail=0, tailfail=0,
               greedy_a=None, greedy_b=None, greedy_reasons=Counter(),
               n_triples=0, n_triple_ok=0)
    if not res["big"]:
        return res
    zmask = {mk: S for mk, _, S in subs}
    full = (1 << m) - 1
    cands = []
    maxE = -1
    for mk, sz, S in subs:
        if 2 * sz <= thr2:
            continue
        E = sum(1 for i in range(m) if not mk >> i & 1 and not (S >> ((-B[i]) % p)) & 1)
        if mk != full:
            maxE = max(maxE, E)
        if E < Emin:
            continue
        if mk == full:
            continue
        cands.append((mk, sz, S))
    res["nR"] = len(cands)
    res["maxE_bigR"] = maxE
    if not cands:
        return res
    res["applicable"] = True
    stats = Counter()
    triples = []
    corders = list(itertools.permutations(C))
    for mk, sz, S in sorted(cands, key=lambda c: -c[1]):
        Rlist = [B[i] for i in range(m) if mk >> i & 1]
        Plist = sorted(B[i] for i in range(m) if not mk >> i & 1)
        h = (-sum(Rlist)) % p
        for d in Plist:
            for co in corders:
                Fset = Fset_of(co, d, p)
                if d in Fset:
                    continue
                res["n_triples"] += 1
                r = prefix_dfs(Plist, d, h, S, Fset, p, Rlist, stats)
                if r:
                    res["n_triple_ok"] += 1
                    triples.append((Plist, d, h, S, Fset, Rlist, co))
                    if res["witness"] is None:
                        pref, tail = r
                        Aord = build_A_order(pref + tail, co)
                        assert sorted(Aord) == sorted(A)
                        assert is_simple_cyclic(Aord, p), (A, C, Aord)
                        res["witness"] = dict(R=Rlist, d=d, corder=co, P=pref, tail=tail,
                                              F=sorted(Fset), Aord=Aord)
                        res["success"] = True
                        wit_triple = triples[-1]
                else:
                    triples.append(None)
                    triples[-1] = ("bad", Plist, d, h, S, Fset, Rlist, co)
    for kk in ("int_dead", "ext_dead", "iiifail", "tailfail", "int_dead_allB", "int_dead_Ponly"):
        res[kk] = stats[kk]
    res["int_ex"] = stats.__dict__.get("int_ex")
    if res["success"]:
        rng = random.Random(hash((A, C)) & 0xffffffff)
        Plist, d, h, S, Fset, Rlist, co = wit_triple
        ok = False
        for t in range(50):
            g = greedy_once(Plist, d, h, S, Fset, p, Rlist, rng)
            res["greedy_reasons"][g[0]] += 1
            if g[0] == "ok":
                Aord = build_A_order(g[1] + g[2], co)
                assert is_simple_cyclic(Aord, p)
                ok = t + 1
                break
        res["greedy_a"] = ok
        alltr = [tr if tr[0] != "bad" else tr[1:] for tr in triples]
        ok = False
        for t in range(50):
            Plist, d, h, S, Fset, Rlist, co = rng.choice(alltr)
            g = greedy_once(Plist, d, h, S, Fset, p, Rlist, rng)
            if g[0] == "ok":
                Aord = build_A_order(g[1] + g[2], co)
                assert is_simple_cyclic(Aord, p)
                ok = t + 1
                break
        res["greedy_b"] = ok
    return res


def gen_instances(p):
    """Orbit reps of zero-sum A (canonical rep contains 1) and their min atoms."""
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
            w = orbit_size(c, p)
            k, atoms = min_atoms(c, p)
            for Cc in atoms:
                if len(c) - k >= 2:
                    yield (c, Cc, p, w)


def main():
    primes = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [13, 17, 19]
    logfile = sys.argv[2] if len(sys.argv) > 2 else __file__.replace(".py", ".log")
    out = []
    def log(*a):
        s = " ".join(str(x) for x in a)
        print(s, flush=True)
        out.append(s)
    log("big_tail_test: primes", primes)
    allres = []
    with Pool(4) as pool:
        for p in primes:
            assert isprime(p)
            t1 = time.time()
            insts = list(gen_instances(p))
            rs = pool.map(analyse, insts, chunksize=8)
            allres.extend((p, r) for r in rs)
            log(f"p={p}: {len(insts)} non-degenerate (A,C) orbit-instances, {time.time()-t1:.1f}s")
            with open(logfile, "w") as f:
                f.write("\n".join(out) + "\n")

    # ---- Task 1: zmax distribution
    log("")
    log("TASK 1: zmax(B) distribution by (p,m)  [counts per (A-orbit rep, C)]")
    log("  big = #instances with zmax > (m-k+2)/2")
    bypm = defaultdict(list)
    for p, r in allres:
        bypm[(p, r["m"])].append(r)
    for (p, m) in sorted(bypm):
        rs = bypm[(p, m)]
        zd = Counter(r["zmax"] for r in rs)
        kd = Counter(r["k"] for r in rs)
        nb = sum(r["big"] for r in rs)
        log(f"  p={p:2d} m={m:2d} inst={len(rs):5d} k-dist={dict(sorted(kd.items()))} "
            f"zmax-dist={dict(sorted(zd.items()))} big={nb}")

    # ---- Tasks 2-4 table
    log("")
    log("TASKS 2-4 by (p,m): inst | big (zmax>(m-k+2)/2) | applic (exists R with |E_B(R)|>=2) | "
        "success | FAIL | greedy(a) witness-triple ok | greedy(b) random-triple ok | "
        "DFS dead-end nodes int/ext, (iii)-fail leaves, tail-fail leaves")
    tot = Counter()
    for (p, m) in sorted(bypm):
        rs = bypm[(p, m)]
        big = sum(r["big"] for r in rs)
        ap = [r for r in rs if r["applicable"]]
        su = [r for r in ap if r["success"]]
        fa = len(ap) - len(su)
        ga = sum(1 for r in su if r["greedy_a"])
        gb = sum(1 for r in su if r["greedy_b"])
        idd = sum(r["int_dead"] for r in ap)
        edd = sum(r["ext_dead"] for r in ap)
        iii = sum(r["iiifail"] for r in ap)
        tf = sum(r["tailfail"] for r in ap)
        for key, v in (("inst", len(rs)), ("big", big), ("ap", len(ap)), ("su", len(su)),
                       ("fa", fa), ("ga", ga), ("gb", gb), ("int", idd), ("ext", edd),
                       ("iii", iii), ("tf", tf)):
            tot[(p, key)] += v
        if big == 0:
            log(f"  p={p:2d} m={m:2d} inst={len(rs):5d} big=0")
            continue
        log(f"  p={p:2d} m={m:2d} inst={len(rs):5d} big={big:4d} applic={len(ap):4d} "
            f"success={len(su):4d} FAIL={fa:3d} greedyA={ga:4d} greedyB={gb:4d} "
            f"dead int/ext={idd}/{edd} iii={iii} tail={tf}")
    log("")
    log("TOTALS per p:")
    for p in primes:
        log(f"  p={p}: inst={tot[(p,'inst')]} big={tot[(p,'big')]} applic={tot[(p,'ap')]} "
            f"success={tot[(p,'su')]} FAIL={tot[(p,'fa')]} greedyA={tot[(p,'ga')]} "
            f"greedyB={tot[(p,'gb')]} DFS dead-end nodes int={tot[(p,'int')]} ext={tot[(p,'ext')]} "
            f"iii-fail={tot[(p,'iii')]} tail-fail={tot[(p,'tf')]}")

    # weighted totals
    log("")
    log("Weighted (by A-orbit size) totals:")
    for p in primes:
        rs = [r for q, r in allres if q == p]
        W = lambda f: sum(r["w"] for r in rs if f(r))
        log(f"  p={p}: inst={W(lambda r: True)} big={W(lambda r: r['big'])} "
            f"applic={W(lambda r: r['applicable'])} success={W(lambda r: r['success'])} "
            f"FAIL={W(lambda r: r['applicable'] and not r['success'])}")

    # big but not applicable (E_B < 2 for all big R)
    log("")
    nap = [(p, r) for p, r in allres if r["big"] and not r["applicable"]]
    log(f"big but NOT applicable (every big zsf R has |E_B(R)|<2): {len(nap)}; by (p,k,m):",
        sorted(Counter((p, r['k'], r['m']) for p, r in nap).items()))
    log("  max |E_B(R)| over big zsf R, distribution by (p,m):",
        sorted(Counter((p, r['m'], r['maxE_bigR']) for p, r in nap).items()))
    log("  structurally impossible (m - floor((m-k+2)/2) - 1 < 2, i.e. B\\R too small to hold d plus 2 extenders):",
        sum(1 for p, r in nap if r['m'] - ((r['m'] - r['k'] + 2) // 2 + 1) < 3))
    ra = [(p, r) for p, r in nap if r['relaxE']['applicable']]
    rs_ = [(p, r) for p, r in ra if r['relaxE']['success']]
    log(f"  E-RELAXED (drop |E_B(R)|>=2): applicable={len(ra)} success={len(rs_)} FAIL={len(ra)-len(rs_)} "
        f"internal dead-end nodes={sum(r['relaxE']['int_dead'] for p, r in ra)}")
    log("  E-relaxed by (p,m): ", sorted(Counter((p, r['m'], r['relaxE']['success']) for p, r in ra).items()))
    for p, r in sorted([x for x in ra if not x[1]['relaxE']['success']],
                       key=lambda x: (x[0], len(x[1]['A']), x[1]['A'], x[1]['C']))[:10]:
        log(f"   E-relaxed FAIL p={p} A={r['A']} C={r['C']} k={r['k']} m={r['m']} zmax={r['zmax']}")
    for p, r in sorted(nap, key=lambda x: (x[0], len(x[1]['A']), x[1]['A'], x[1]['C']))[:8]:
        log(f"  p={p} A={r['A']} C={r['C']} k={r['k']} m={r['m']} zmax={r['zmax']} maxE={r['maxE_bigR']}")

    # failures
    fails = sorted([(p, r) for p, r in allres if r["applicable"] and not r["success"]],
                   key=lambda x: (x[0], len(x[1]['A']), x[1]['A'], x[1]['C']))
    log("")
    log(f"BIG-TAIL CONSTRUCTION FAILURES: {len(fails)}; by (p,k,m):",
        sorted(Counter((p, r['k'], r['m']) for p, r in fails).items()))
    log("  failures: #admissible R dist:", sorted(Counter(r['nR'] for p, r in fails).items()),
        " zmax dist:", sorted(Counter(r['zmax'] for p, r in fails).items()))
    log("  failures with NO purely-internal dead-end node anywhere in the DFS:",
        sum(1 for p, r in fails if r['int_dead'] == 0),
        "; with no dead-end node at all (every complete prefix killed by (iii)):",
        sum(1 for p, r in fails if r['int_dead'] == 0 and r['ext_dead'] == 0),
        "; with zero (iii)-passing leaves and zero tail failures:",
        sum(1 for p, r in fails if r['tailfail'] == 0))
    for p, r in fails[:25]:
        log(f"  p={p} A={r['A']} C={r['C']} k={r['k']} m={r['m']} zmax={r['zmax']} "
            f"#admissible R={r['nR']} triples={r['n_triples']} dead int/ext={r['int_dead']}/{r['ext_dead']} "
            f"iii-fail={r['iiifail']} tail-fail={r['tailfail']}")

    # internal dead ends in exhaustive prefix DFS
    log("")
    ia = sum(r.get("int_dead_allB", 0) for _, r in allres)
    ip = sum(r.get("int_dead_Ponly", 0) for _, r in allres)
    log(f"PURELY-INTERNAL DEAD-END NODES in prefix DFS (applicable instances): total={ia+ip}; "
        f"all remaining B-labels (P and R) collide = {ia}; only remaining P-labels collide "
        f"(some R-label free) = {ip}")
    log("  by (p,k,m):", sorted(Counter((p, r['k'], r['m']) for p, r in allres if r.get('int_dead', 0)).items()))
    exs = sorted([(p, r) for p, r in allres if r.get("int_ex")], key=lambda x: (x[0], len(x[1]['A']), x[1]['A']))
    for p, r in exs[:6]:
        e = r["int_ex"]
        l = len(e["rest"]) + len(e["R"])
        log(f"  ex p={p} A={r['A']} C={r['C']} k={r['k']} m={r['m']} R={e['R']} prefix={e['pref']} "
            f"x={e['x']} remainingP={e['rest']} labels_left l={l} (2l={2*l} vs m-k+2={r['m']-r['k']+2}) "
            f"visited={e['vis']} F={e['F']} allB_blocked={e['allB']}")

    # greedy failures
    gfa = [(p, r) for p, r in allres if r["success"] and not r["greedy_a"]]
    gfb = [(p, r) for p, r in allres if r["success"] and not r["greedy_b"]]
    log("")
    log(f"Greedy(a) failures on witness triple: {len(gfa)}; greedy(b) failures: {len(gfb)}")
    reasons = Counter()
    for p, r in allres:
        if r["success"]:
            reasons.update(r["greedy_reasons"])
    log("Greedy(a) run outcomes (all runs, all successes):", dict(reasons))
    for p, r in sorted(gfa, key=lambda x: (x[0], len(x[1]['A']), x[1]['A']))[:10]:
        wi = r["witness"]
        log(f"  greedy(a) fail p={p} A={r['A']} C={r['C']} R={wi['R']} d={wi['d']} "
            f"Corder={wi['corder']} reasons={dict(r['greedy_reasons'])}")
    # triple-level stats
    nt = sum(r["n_triples"] for _, r in allres)
    nto = sum(r["n_triple_ok"] for _, r in allres)
    log(f"Admissible (R,d,C-order) triples examined: {nt}; with a valid prefix (DFS): {nto}")

    log("")
    log("Sample witnesses (smallest successes per p):")
    for p in primes:
        su = sorted([r for q, r in allres if q == p and r["success"]],
                    key=lambda r: (len(r["A"]), r["A"]))[:2]
        for r in su:
            wi = r["witness"]
            log(f"  p={p} A={r['A']} C={r['C']} R={wi['R']} d={wi['d']} Corder={wi['corder']} "
                f"P={wi['P']} tail={wi['tail']} F={wi['F']} Aord={wi['Aord']}")
    log(f"total time {time.time() - T0:.1f}s")
    with open(logfile, "w") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
