"""Two direction-setting experiments for the absorption step (Erdos #475 programme).

Setup: A = B u C zero-sum in F_p^x, C a minimum-cardinality nonempty zero-sum subset (k=|C|),
m=|B|.  Absorption data: connector d in B, ordering (c_1..c_k) of C, w_j = c_1+..+c_j,
F = {w_1,..,w_{k-1}, w_{k-1}+d}.  Target: simple cyclic ordering of B starting with d
(prefix sums s_1..s_{m-1} distinct, nonzero) with all s_i notin F.

Experiment X: randomized greedy (no backtracking), up to R=200 restarts, two policies:
  TWO: two paths P: 0->d->..->u and Q: v->..->0; each step picks uniformly among all
       legal moves u->u+r or v->v-r (r unused, new vertex unvisited, notin F, !=0).
       When one label remains it closes u->v automatically (sum of labels is 0).
  ONE: only extend P (baseline).
  EXACT: backtracking DFS decides whether ANY valid ordering exists (ground truth).
Exhaustive over zero-sum A in F_p^x (p=13,17,19) up to dilation x->lambda*x (instances
are weighted by orbit size, so all fractions are over the full, un-reduced instance set),
all minimum atoms C, all d in B, all C-orderings; plus two named hard instances.

Experiment Y: vertex spread of random simple orderings of a set B' in F_p^x
(path version for non-zero-sum B', cycle version for zero-sum B'); exact enumeration.

Usage: python3 twoended_spread.py X | Y | ALL      (exact arithmetic mod p throughout)
"""
import itertools, random, sys, time
from multiprocessing import Pool
from sympy import isprime

R = 200

# ---------------------------------------------------------------- Experiment X core
def Fset(order, d, p):
    w = []; s = 0
    for c in order[:-1]:
        s = (s + c) % p; w.append(s)
    return set(w) | {(w[-1] + d) % p}

def greedy(labels, d, F, p, two, rng):
    """one randomized greedy run; True iff it produces a valid ordering."""
    if d in F: return False
    vis = 1 | (1 << d)
    for f in F: vis |= 1 << f
    u = d; v = 0
    rem = list(labels); rem.remove(d)
    while len(rem) > 1:
        mv = [(0, r) for r in rem if not (vis >> ((u + r) % p)) & 1]
        if two:
            mv += [(1, r) for r in rem if not (vis >> ((v - r) % p)) & 1]
        if not mv: return False
        e, r = mv[rng.randrange(len(mv))]
        rem.remove(r)
        if e == 0:
            u = (u + r) % p; vis |= 1 << u
        else:
            v = (v - r) % p; vis |= 1 << v
    return True

def restarts_needed(labels, d, F, p, two, seed, R=R):
    rng = random.Random(seed)
    for t in range(1, R + 1):
        if greedy(labels, d, F, p, two, rng): return t
    return None

def exact_exists(labels, d, F, p, limit=5_000_000):
    """DFS: exists simple cyclic ordering starting with d avoiding F?  None if node limit hit."""
    if d in F: return False
    vis0 = 1 | (1 << d)
    for f in F: vis0 |= 1 << f
    rest = list(labels); rest.remove(d)
    m1 = len(rest); cnt = [0]
    def dfs(u, vis, used):
        cnt[0] += 1
        if cnt[0] > limit: raise TimeoutError
        if bin(used).count('1') == m1 - 1: return True
        for i, r in enumerate(rest):
            if used >> i & 1: continue
            x = (u + r) % p
            if vis >> x & 1: continue
            if dfs(x, vis | (1 << x), used | (1 << i)): return True
        return False
    try:
        return dfs(d, vis0, 0)
    except TimeoutError:
        return None

def min_atoms(A, p):
    for k in range(1, len(A) + 1):
        at = [C for C in itertools.combinations(A, k) if sum(C) % p == 0]
        if at: return k, at
    return None, []

def analyze_A(args):
    """all (C,d,order) instances for one A; returns list of records."""
    A, p, wt = args
    k, atoms = min_atoms(A, p)
    out = []
    for C in atoms:
        B = [a for a in A if a not in C]
        if not B: continue
        for d in B:
            for order in itertools.permutations(C):
                F = Fset(order, d, p)
                seed = hash((p, A, C, d, order)) & 0xffffffff
                t2 = restarts_needed(B, d, F, p, True, seed)
                t1 = restarts_needed(B, d, F, p, False, seed + 1)
                ex = exact_exists(B, d, F, p) if (t1 is None or t2 is None) else True
                out.append((A, C, d, order, wt, t2, t1, ex, p))
    return out

def canon_orbit(A, p):
    """canonical rep of A under dilation, and orbit size."""
    imgs = set(tuple(sorted(l * a % p for a in A)) for l in range(1, p))
    return min(imgs), len(imgs)

def exhaustive(p, nmin, nmax, pool, log):
    t0 = time.time()
    reps = {}
    for n in range(nmin, nmax + 1):
        for A in itertools.combinations(range(1, p), n):
            if sum(A) % p: continue
            if A in reps: continue
            c, sz = canon_orbit(A, p)
            if c == A: reps[A] = sz
    jobs = [(A, p, w) for A, w in reps.items()]
    recs = [r for rs in pool.imap_unordered(analyze_A, jobs, chunksize=4) for r in rs]
    report_X(f"p={p}, |A| in [{nmin},{nmax}], {len(reps)} dilation classes", recs, log)
    log(f"  [time {time.time()-t0:.1f}s]")
    return recs

def report_X(title, recs, log):
    log(f"\n== X: {title}: {len(recs)} instance reps (weighted total {sum(r[4] for r in recs)})")
    W = sum(r[4] for r in recs)
    exW = sum(r[4] for r in recs if r[7] is True)
    unk = sum(r[4] for r in recs if r[7] is None)
    log(f"  EXACT: valid ordering exists for {exW}/{W} = {exW/W:.4f} weighted instances"
        + (f" (undecided {unk})" if unk else ""))
    for name, idx in (("TWO-ended", 5), ("ONE-ended", 6)):
        sW = sum(r[4] for r in recs if r[idx] is not None)
        feasW = sum(r[4] for r in recs if r[7] is not False)
        sfW = sum(r[4] for r in recs if r[idx] is not None and r[7] is not False)
        ts = [(r[idx], r[4]) for r in recs if r[idx] is not None]
        avg = sum(t * w for t, w in ts) / max(1, sum(w for _, w in ts))
        mx = max((t for t, _ in ts), default=0)
        first = sum(w for t, w in ts if t == 1)
        # per-(A,C): does some (d,order) succeed?
        byAC = {}
        for r in recs:
            key = (r[0], r[1])
            byAC.setdefault(key, [False, False, r[4]])
            if r[idx] is not None: byAC[key][0] = True
            if r[7] is not False: byAC[key][1] = True
        acfail = [key for key, v in byAC.items() if not v[0]]
        acfail_feas = [key for key, v in byAC.items() if not v[0] and v[1]]
        log(f"  {name:9s}: success {sW}/{W} = {sW/W:.4f}; among feasible {sfW}/{feasW} = {sfW/max(1,feasW):.4f};"
            f" 1st-try {first/W:.4f}; avg restarts {avg:.2f} (max {mx});"
            f" (A,C) with NO successful (d,order): {len(acfail)} of {len(byAC)}"
            f" [of which some (d,order) feasible: {len(acfail_feas)}]")
        for key in acfail_feas[:5]:
            log(f"      greedy-dead but feasible (A,C)={key}")
    # by size
    sizes = sorted(set(len(r[0]) for r in recs))
    if len(sizes) > 1:
        log("   |A|  m  inst(w)   exact   TWO     ONE    avgR2  avgR1")
        for n in sizes:
            rr = [r for r in recs if len(r[0]) == n]
            w = sum(r[4] for r in rr)
            f = lambda c: sum(r[4] for r in rr if c(r)) / w
            a2 = [r for r in rr if r[5]]; a1 = [r for r in rr if r[6]]
            av = lambda L, i: sum(r[i] * r[4] for r in L) / max(1, sum(r[4] for r in L))
            ms = sorted(set(len(r[0]) - len(r[1]) for r in rr))
            log(f"   {n:3d} {ms[0]:2d}-{ms[-1]:<2d} {w:7d}  {f(lambda r: r[7] is True):.4f}  {f(lambda r: r[5] is not None):.4f}"
                f"  {f(lambda r: r[6] is not None):.4f}  {av(a2,5):5.2f}  {av(a1,6):5.2f}")
    # hardest instances for each policy: per-run success probability (2000 runs)
    for name, idx, two in (("TWO", 5, True), ("ONE", 6, False)):
        hard = sorted(recs, key=lambda r: -(r[idx] if r[idx] is not None else 10**9))[:3]
        for r in hard:
            A, C, d, order = r[0], r[1], r[2], r[3]
            p = r[8]; B = [a for a in A if a not in C]; F = Fset(order, d, p)
            rng = random.Random(3)
            pr = [sum(greedy(B, d, F, p, t, rng) for _ in range(2000)) / 2000 for t in (True, False)]
            log(f"   hardest for {name}: A={A} C={C} d={d} order={order} F={sorted(F)} restarts={r[idx]};"
                f" per-run prob TWO {pr[0]:.4f} ONE {pr[1]:.4f}")
    # instances where exact says feasible but a greedy never succeeded
    bad = [r for r in recs if r[7] is True and (r[5] is None or r[6] is None)]
    log(f"  feasible-but-greedy-failed instances: TWO {sum(1 for r in bad if r[5] is None)},"
        f" ONE {sum(1 for r in bad if r[6] is None)} (reps)")
    for r in sorted(bad, key=lambda r: len(r[0]))[:6]:
        log(f"     A={r[0]} C={r[1]} d={r[2]} order={r[3]} TWO={r[5]} ONE={r[6]}")

def hard_instances(log):
    log("\n== X: named hard instances (R=200 restarts; also R=20000 and exact)")
    H = [(29, (14, 18, 26), [2, 6, 7, 8, 9, 10, 12, 13, 24, 25], [(26, 18, 14)], [8]),
         (43, (7, 39, 40), [6, 9, 10, 11, 13, 14, 16, 19, 21, 23, 25, 26, 31, 35, 42], None, [23])]
    for p, C, B, orders, ds in H:
        assert isprime(p) and sum(C) % p == 0 and sum(B) % p == 0, (p, sum(B) % p)
        A = tuple(sorted(C + tuple(B)))
        k, atoms = min_atoms(A, p)
        log(f"  p={p} A={A} |A|={len(A)}: min atom size {k}, atoms {atoms}; C={C} is atom: {C in atoms}")
        orders = orders or list(itertools.permutations(C))
        for d in ds:
            for order in orders:
                F = Fset(order, d, p)
                res = []
                for two in (True, False):
                    t = restarts_needed(B, d, F, p, two, 12345)
                    tb = t if t is not None else restarts_needed(B, d, F, p, two, 999, R=20000)
                    res.append((t, tb))
                ex = exact_exists(B, d, F, p, limit=50_000_000)
                log(f"    d={d} order={order} F={sorted(F)}: TWO restarts={res[0][0]}"
                    f"{'' if res[0][0] else f' (R=20000: {res[0][1]})'}  ONE restarts={res[1][0]}"
                    f"{'' if res[1][0] else f' (R=20000: {res[1][1]})'}  exact={ex}")
                # success probability per run (Monte Carlo, 2000 runs)
                rng = random.Random(7)
                pr = [sum(greedy(B, d, F, p, two, rng) for _ in range(2000)) / 2000 for two in (True, False)]
                log(f"        per-run success prob: TWO {pr[0]:.4f}  ONE {pr[1]:.4f}")
        # also: all d in B, all orders, for completeness
        tot = 0; s2 = 0; s1 = 0; sx = 0
        for d in B:
            for order in itertools.permutations(C):
                F = Fset(order, d, p); tot += 1
                s2 += restarts_needed(B, d, F, p, True, 1) is not None
                s1 += restarts_needed(B, d, F, p, False, 2) is not None
                sx += exact_exists(B, d, F, p, limit=5_000_000) is True
        log(f"    all (d,order) for this (A,C): {tot} instances; exact-feasible {sx}, TWO succ {s2}, ONE succ {s1}")

# ---------------------------------------------------------------- Experiment Y
def spread(Bp, p, fixed_first=None):
    """enumerate simple orderings; return (count, visit counts per residue)."""
    n = len(Bp); cyc = sum(Bp) % p == 0
    nv = n - 1 if cyc else n          # number of vertices (excluding 0)
    cnt = [0] * p; tot = [0]; stack = []
    def dfs(u, vis, used, depth):
        if depth == nv:
            tot[0] += 1
            for x in stack: cnt[x] += 1
            return
        for i in range(n):
            if used >> i & 1: continue
            if depth == 0 and fixed_first is not None and Bp[i] != fixed_first: continue
            x = (u + Bp[i]) % p
            if vis >> x & 1: continue
            stack.append(x); dfs(x, vis | (1 << x), used | (1 << i), depth + 1); stack.pop()
    dfs(0, 1, 0, 0)
    return tot[0], cnt, cyc

def y_job(args):
    p, n, cyc, seed = args
    rng = random.Random(seed)
    while True:
        if cyc:
            S = rng.sample(range(1, p), n - 1); last = (-sum(S)) % p
            if last == 0 or last in S: continue
            Bp = S + [last]
        else:
            Bp = rng.sample(range(1, p), n)
            if sum(Bp) % p == 0: continue
        break
    Bp = sorted(Bp)
    T, cnt, c = spread(Bp, p)
    if T == 0: return (p, n, cyc, Bp, 0, None)
    sig = sum(Bp) % p
    special = set(Bp) | ({(sig - b) % p for b in Bp} if not cyc else {(-b) % p for b in Bp})
    if not cyc: special.add(sig)
    fr = [cnt[x] / T for x in range(p)]
    allmax = max(fr[1:]); argm = max(range(1, p), key=lambda x: fr[x])
    nonend = max((fr[x] for x in range(1, p) if cyc or x != sig), default=0)
    gen = [fr[x] for x in range(1, p) if x not in special]
    genmax = max(gen) if gen else float('nan')
    spmax = max(fr[x] for x in special if x)
    # fixed-first version (as in absorption: ordering starts with d = Bp[0])
    d = Bp[0]
    T2, cnt2, _ = spread(Bp, p, fixed_first=d)
    if T2:
        fr2 = [cnt2[x] / T2 for x in range(p)]
        fx = max(fr2[x] for x in range(1, p) if x != d and (cyc or x != sig))
        spec2 = special | {(d + b) % p for b in Bp}  # d+b: second vertex, ~1/(n-1)
        fxg = max((fr2[x] for x in range(1, p) if x not in spec2 and x != d and (cyc or x != sig)), default=float('nan'))
        fxs = sorted(fr2[x] for x in range(1, p) if x != d and (cyc or x != sig))
        f3 = sum(fxs[-3:])  # worst forbidden set of size 3 (union bound vs truth computed below)
    else:
        fx = fxg = f3 = float('nan')
    return (p, n, cyc, Bp, T, dict(allmax=allmax, argm=argm, nonend=nonend, genmax=genmax, spmax=spmax,
                                    mean=sum(fr[1:]) / (p - 1), fx=fx, fxg=fxg, f3=f3, T2=T2))

YPRIMES = (17, 19, 23, 53, 101)   # 53, 101 added to separate 1/n from n/p

def exp_Y(pool, log, samples=24):
    log("\n== Y: vertex spread of simple orderings (exact enumeration over all orderings)")
    log("  path version: B' not zero-sum, vertices = n nonempty prefix sums (distinct, nonzero);"
        " the endpoint sigma=sum(B') is visited by EVERY ordering, so it is excluded in 'max*'.")
    log("  cycle version: B' zero-sum, vertices = n-1 proper prefix sums.")
    log("  columns (averaged over samples / worst sample):  max* = max_x frac over x!=0 (x!=sigma in path);"
        " gen = max over x notin B' u (sigma-B') [path] / B' u -B' [cycle];")
    log("  spec = max over those special x;  fix-d = same max* but conditioning on first label = min(B');"
        " fix-d gen = generic x (also excluding d+B') under that conditioning.")
    log("  gen/(n/p) = worst-sample gen divided by n/p;  U3 = worst-sample sum of the 3 largest fix-d fractions"
        " (union bound for an adversarial forbidden set of size 3; >1 means the union bound is vacuous);"
        "  last col = worst-sample max* / max(1/n, n/p).")
    jobs = [(p, n, cyc, hash((p, n, cyc, s)) & 0xffffffff)
            for p in YPRIMES for n in range(5, 10) for cyc in (False, True) for s in range(samples)]
    res = pool.map(y_job, jobs, chunksize=1)
    log(f"  {'p':>3} {'n':>2} {'ver':5} {'#':>3} {'1/n':>6} {'n/p':>6} | {'max*':>13} | {'gen':>13} |"
        f" {'spec':>13} | {'fix-d':>13} | {'fix-d gen':>13} | {'gen/(n/p)':>9} {'U3':>6} {'max*/max(1/n,n/p)':>17}")
    worst = []
    for p in YPRIMES:
        for n in range(5, 10):
            for cyc in (False, True):
                rr = [r for r in res if r[0] == p and r[1] == n and r[2] == cyc and r[4] > 0]
                z = sum(1 for r in res if r[0] == p and r[1] == n and r[2] == cyc and r[4] == 0)
                if not rr: continue
                def ag(key):
                    v = [r[5][key] for r in rr if r[5][key] == r[5][key]]
                    return f"{sum(v)/len(v):.3f}/{max(v):.3f}" if v else "    -    "
                gm = [r[5]['genmax'] for r in rr if r[5]['genmax'] == r[5]['genmax']]
                ratio = max(gm) / (n / p) if gm else float('nan')
                f3 = max(r[5]['f3'] for r in rr if r[5]['f3'] == r[5]['f3'])
                log(f"  {p:3d} {n:2d} {'cyc' if cyc else 'path':5} {len(rr):3d} {1/n:6.3f} {n/p:6.3f} | {ag('nonend'):>13} |"
                    f" {ag('genmax'):>13} | {ag('spmax'):>13} | {ag('fx'):>13} | {ag('fxg'):>13} | {ratio:9.2f} {f3:6.3f} {max(r[5]['nonend'] for r in rr)/max(1/n, n/p):17.2f}"
                    + (f"  (+{z} with no simple ordering)" if z else ""))
                for r in rr: worst.append((r[5]['genmax'] / (n / p), r))
    worst.sort(key=lambda t: -t[0] if t[0] == t[0] else 0)
    log("  worst generic-spread samples (gen / (n/p)):")
    for ratio, r in worst[:5]:
        log(f"     p={r[0]} n={r[1]} {'cyc' if r[2] else 'path'} B'={r[3]} #orderings={r[4]} gen={r[5]['genmax']:.4f}"
            f" ratio={ratio:.2f} max*={r[5]['nonend']:.4f} (argmax over all x incl. endpoint: x={r[5]['argm']})")

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "ALL"
    logf = open("twoended_spread.log", "a")
    def log(s):
        print(s, flush=True); logf.write(s + "\n"); logf.flush()
    log(f"\n######## twoended_spread.py {mode}  R={R} restarts  {time.strftime('%Y-%m-%d %H:%M:%S')}")
    with Pool(4) as pool:
        if mode in ("X", "ALL"):
            exhaustive(13, 4, 12, pool, log)
            exhaustive(17, 4, 16, pool, log)
            exhaustive(19, 4, 18, pool, log)
            exhaustive(23, 4, 22, pool, log)
            hard_instances(log)
        if mode in ("Y", "ALL"):
            exp_Y(pool, log)

if __name__ == "__main__":
    main()
