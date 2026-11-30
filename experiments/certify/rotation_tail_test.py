"""Rotation-tail absorption (RTA_t) test for Graham's rearrangement conjecture (Erdos #475).

Setup: A = B u C zero-sum in F_p^x, C a minimum-cardinality nonempty zero-sum subset (k=|C|),
B = A \\ C (m=|B|).  For EVERY simple cyclic ordering sigma of B (up to rotation) we compute the
smallest window t for which a bounded local modification of sigma yields a simple cyclic ordering
of A.  "Simple cyclic ordering" = the n partial sums (vertices) are pairwise distinct mod p.

Insertion of C "around" a host label b (sitting on edge y -> y+b of the B-cycle): for an ordering
(c_1..c_k) of C and a cut j in 1..k-1 the host step b is replaced by
    c_1..c_j, b, c_{j+1}..c_k
(new vertices y+w_1..y+w_j, y+b+w_j..y+b+w_{k-1}, w_i = c_1+..+c_i).  Cuts j=0 or j=k are never
simple (vertex y or y+b is revisited).  The task's literal form (c_1..c_{k-1}, b_1, c_k) is the cut
j=k-1 only; it is reported separately as variant LIT (for k=2 it coincides with GEN).

Variants (t = number of reordered B-labels):
  PRE  (= RTA_t, task item 1): rotation (b_1..b_m); b_1..b_{m-t} fixed; last t labels (those
        immediately preceding the host edge b_1) reordered; C inserted around b_1, any cut.
  LIT : same as PRE but only cut j=k-1 (literal statement).
  FOL : window = the t labels immediately FOLLOWING the host b_1 (mirror image of PRE).
  BOTH: min(PRE, FOL) per sigma.
  WIN : (task item 3, loosest) any t+1 consecutive labels reordered arbitrarily, and C inserted
        around ANY label of that window (contains PRE and FOL at the same t).
Note: with the host edge free (all rotations) PRE with "window immediately preceding the edge" is
literally the same as the tail formulation, so task item 3 is reported as FOL/BOTH/WIN.

Exact arithmetic mod p, bitmask vertex sets.  Usage: python3 rotation_tail_test.py [budget_s]
"""
import itertools, sys, time
from multiprocessing import Pool
from collections import defaultdict

TCAP = 8  # largest window tried (>TCAP recorded as 99)


def canonical(A, p):
    return min(tuple(sorted((l * a) % p for a in A)) for l in range(1, p))


def zero_sum_atoms(A, p):
    n = len(A)
    for k in range(1, n):
        atoms = [S for S in itertools.combinations(A, k) if sum(S) % p == 0]
        if atoms:
            return k, atoms
    return None, []


def insertion_masks(b, C, p, lit=False):
    """masks (relative to y=0) of the k new vertices for inserting C around host step b."""
    k = len(C)
    out = set()
    for co in itertools.permutations(C):
        w = [0]
        for x in co:
            w.append((w[-1] + x) % p)
        cuts = [k - 1] if lit else range(1, k)
        for j in cuts:
            vs = [w[i] for i in range(1, j + 1)] + [(b + w[i]) % p for i in range(j, k)]
            if len(set(vs)) != k or 0 in vs or (b % p) in vs:
                continue  # 0 and b are the endpoints y, y+b (always B-vertices)
            m = 0
            for v in vs:
                m |= 1 << v
            out.add(m)
    return list(out)


def simple_orders(B, p):
    """all simple cyclic orderings of B starting with B[0] (one per rotation class)."""
    m = len(B)
    res = []
    first = B[0]
    rest = list(B[1:])
    used = [False] * len(rest)
    seq = [first]
    def dfs(s, mask):
        if len(seq) == m:
            res.append(tuple(seq))
            return
        for i, x in enumerate(rest):
            if used[i]:
                continue
            ns = (s + x) % p
            if len(seq) < m - 1 and (mask >> ns) & 1:
                continue
            if len(seq) == m - 1:
                # last label returns to 0 automatically (zero-sum B); vertex v_{m-1}=s already checked
                pass
            used[i] = True; seq.append(x)
            dfs(ns, mask | (1 << ns) if len(seq) < m else mask)
            seq.pop(); used[i] = False
    dfs(first % p, 1 | (1 << (first % p)) if m > 1 else 1)
    return res


def rshift(mask, y, p, full):
    """translate vertex set by -y."""
    s = (-y) % p
    return ((mask << s) | (mask >> (p - s))) & full if s else mask


class Ctx:
    def __init__(self, B, C, p):
        self.p = p; self.full = (1 << p) - 1
        self.gen = {b: insertion_masks(b, C, p) for b in B}
        self.lit = {b: insertion_masks(b, C, p, lit=True) for b in B}

    def ok_host(self, U, Umask, h, L, table):
        y = U[h]; b = L[h]
        rel = rshift(Umask, y, self.p, self.full)
        for N in table[b]:
            if not N & rel:
                return True
        return False

    def vertices(self, L):
        p = self.p
        U = [0]; mask = 1
        for x in L[:-1]:
            v = (U[-1] + x) % p
            if (mask >> v) & 1:
                return None, None
            U.append(v); mask |= 1 << v
        return U, mask

    def try_window(self, sig, w, hosts, table):
        """exists rotation, permutation of window positions 0..w-1, host position in hosts?"""
        m = len(sig)
        for r in range(m):
            rot = sig[r:] + sig[:r]
            win = rot[:w]; tail = rot[w:]
            perms = itertools.permutations(win) if w > 1 else [win]
            for pw in perms:
                L = tuple(pw) + tail
                U, Um = self.vertices(L)
                if U is None:
                    continue
                for h in hosts:
                    if self.ok_host(U, Um, h, L, table):
                        return True
        return False

    def tmin(self, sig, variant):
        m = len(sig)
        for t in range(0, min(m - 1, TCAP) + 1):
            if variant == 'PRE':
                ok = self.try_window(sig, t, [t], self.gen)
            elif variant == 'LIT':
                ok = self.try_window(sig, t, [t], self.lit)
            elif variant == 'FOL':
                ok = self.try_window(sig, t, [m - 1], self.gen)
            elif variant == 'WIN':
                ok = self.try_window(sig, t + 1, range(t + 1), self.gen)
            if ok:
                return t
        return 99


VARS = ['PRE', 'LIT', 'FOL', 'BOTH', 'WIN']


def work(task):
    p, A, C = task
    B = tuple(x for x in A if x not in C)
    ctx = Ctx(B, C, p)
    hist = {v: defaultdict(int) for v in VARS}
    worst = {}
    ords = simple_orders(B, p)
    for sig in ords:
        res = {}
        res['PRE'] = ctx.tmin(sig, 'PRE')
        res['LIT'] = ctx.tmin(sig, 'LIT') if len(C) > 2 else res['PRE']
        res['FOL'] = ctx.tmin(sig, 'FOL')
        res['BOTH'] = min(res['PRE'], res['FOL'])
        res['WIN'] = ctx.tmin(sig, 'WIN') if res['BOTH'] > 0 else 0
        for v in VARS:
            hist[v][res[v]] += 1
            if v not in worst or res[v] > worst[v][0]:
                worst[v] = (res[v], sig)
    return p, A, C, len(B), len(ords), hist, worst


def tasks_for(p, nmax):
    seen = set()
    for n in range(3, nmax + 1):
        for A in itertools.combinations(range(1, p), n):
            if sum(A) % p:
                continue
            if canonical(A, p) != A:
                continue
            k, atoms = zero_sum_atoms(A, p)
            if k is None:
                continue
            for C in atoms:
                if len(A) - len(C) < 2:
                    continue
                yield (p, A, C)


def brute_tmin(sig, C, p, variant, tmax):
    """independent brute force: build every candidate ordering of A and test simplicity directly."""
    m = len(sig); k = len(C)
    def simple(seq):
        v = 0; seen = set()
        for x in seq:
            v = (v + x) % p
            if v in seen: return False
            seen.add(v)
        return True
    for t in range(0, tmax + 1):
        for r in range(m):
            rot = sig[r:] + sig[:r]        # rot = (b_1, ..., b_m)
            if variant == 'PRE':
                cands = [(rot[:m - t] + tuple(pw), 0) for pw in itertools.permutations(rot[m - t:])]
            elif variant == 'FOL':
                cands = [(rot[:1] + tuple(pw) + rot[1 + t:], 0) for pw in itertools.permutations(rot[1:1 + t])]
            else:  # WIN: window rot[0..t], host any position in it
                cands = [(tuple(pw) + rot[t + 1:], h) for pw in itertools.permutations(rot[:t + 1]) for h in range(t + 1)]
            for L, h in cands:
                for co in itertools.permutations(C):
                    for j in range(1, k):
                        seq = L[:h] + co[:j] + (L[h],) + co[j:] + L[h + 1:]
                        if simple(seq):
                            return t
    return None


def isolated_example():
    p = 13; C = (6, 7); sig = (9, 8, 12, 11, 1, 3, 2, 4, 10, 5)
    B = tuple(sorted(sig)); A = tuple(sorted(B + C))
    ctx = Ctx(B, C, p)
    print(f"== Isolated example p=13, A=F_13^x, C={C}, sigma={sig}")
    print(f"   sigma simple: {ctx.vertices(sig)[0] is not None}; vertices {ctx.vertices(sig)[0]}")
    for v in ['PRE', 'FOL', 'WIN']:
        print(f"   t_min[{v}] = {ctx.tmin(sig, v)}")
    # show a witness for PRE
    t = ctx.tmin(sig, 'PRE'); m = len(sig)
    for r in range(m):
        rot = sig[r:] + sig[:r]
        found = None
        for pw in itertools.permutations(rot[m - t:]) if t else [()]:
            L = rot[:m - t] + tuple(pw)
            L = L[0:1] + L[1:]
            # PRE: window = tail, host = first label: rotate so window at front
            Lw = tuple(pw) + rot[:m - t]
            U, Um = ctx.vertices(Lw)
            if U is None:
                continue
            y = U[t]; b = Lw[t]
            for co in itertools.permutations(C):
                for j in range(1, len(C)):
                    full = Lw[:t] + co[:j] + (b,) + co[j:] + Lw[t + 1:]
                    s = 0; vs = set()
                    okk = True
                    for x in full:
                        s = (s + x) % p
                        if s in vs: okk = False; break
                        vs.add(s)
                    if okk:
                        found = full; break
                if found: break
            if found: break
        if found:
            print(f"   PRE witness (t={t}): rotation {rot}, final simple ordering of A: {found}")
            break
    for v in ['PRE', 'FOL', 'WIN']:
        print(f"   brute-force cross-check t_min[{v}] = {brute_tmin(sig, C, p, v, 7)}")
    print(flush=True)


def crosscheck(n_samples=400, seed=1):
    """random sample of (p=13, A, C, sigma): fast t_min == independent brute force."""
    import random
    rnd = random.Random(seed)
    tasks = list(tasks_for(13, 11))
    bad = 0; done = 0
    for _ in range(n_samples):
        p, A, C = rnd.choice(tasks)
        B = tuple(x for x in A if x not in C)
        ords = simple_orders(B, p)
        sig = rnd.choice(ords)
        ctx = Ctx(B, C, p)
        for v in ['PRE', 'FOL', 'WIN']:
            a = ctx.tmin(sig, v); b = brute_tmin(sig, C, p, v, min(len(sig) - 1, TCAP))
            b = 99 if b is None else b
            done += 1
            if a != b:
                bad += 1; print("MISMATCH", A, C, sig, v, a, b)
    print(f"== cross-check (random p=13 samples, |A|<=11): {done} (sigma,variant) pairs, mismatches {bad}\n", flush=True)


def main():
    budget = float(sys.argv[1]) if len(sys.argv) > 1 else 1500
    T0 = time.time()
    isolated_example()
    crosscheck()
    plan = [tuple(map(int, s.split(":"))) for s in sys.argv[2].split(",")] if len(sys.argv) > 2 else [(11, 10), (13, 12), (17, 11), (17, 12), (19, 10)]
    done_n = {}
    for p, nmax in plan:
        nmin = done_n.get(p, 2) + 1
        if time.time() - T0 > budget:
            print(f"(budget exhausted; skipping p={p} n<={nmax})"); continue
        t0 = time.time()
        tasks = [t for t in tasks_for(p, nmax) if len(t[1]) >= nmin]
        agg = defaultdict(lambda: {v: defaultdict(int) for v in VARS})
        cnt = defaultdict(int); inst = defaultdict(int)
        worst = defaultdict(dict)
        with Pool(4) as pool:
            for (pp, A, C, m, no, hist, w) in pool.imap_unordered(work, tasks, chunksize=1):
                key = (len(C), m)
                cnt[key] += no; inst[key] += 1
                for v in VARS:
                    for t, c in hist[v].items():
                        agg[key][v][t] += c
                    if v in w:
                        cand = (w[v][0], len(A), A, C, w[v][1])
                        if v not in worst[key] or (cand[0] > worst[key][v][0]) or (
                                cand[0] == worst[key][v][0] and cand[1:] < worst[key][v][1:]):
                            worst[key][v] = cand
        done_n[p] = nmax
        print(f"== p={p}, |A| in [{nmin},{nmax}] (A up to dilation, every min atom C, every simple sigma of B up to rotation)  [{time.time()-t0:.0f}s]")
        for key in sorted(cnt):
            k, m = key
            print(f"  k={k} m={m}: (A,C) instances {inst[key]}, simple sigma {cnt[key]}")
            for v in VARS:
                h = agg[key][v]
                dist = ", ".join(f"t={t if t < 99 else '>'+str(TCAP)}:{h[t]}" for t in sorted(h))
                nf0 = cnt[key] - h.get(0, 0)
                wv = worst[key].get(v)
                ws = f"  worst t={wv[0]} at A={wv[2]} C={wv[3]} sigma={wv[4]}" if wv and wv[0] > 0 else ""
                print(f"     {v:4s} fail@t=0: {nf0}; dist {{{dist}}}; max t_min={max(h)}{'' if max(h) <= k+1 else '  >k+1 !!'}{ws}")
        print(flush=True)
    print(f"total time {time.time()-T0:.0f}s")


if __name__ == '__main__':
    main()
