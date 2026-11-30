"""Checks for incoming report J (unrestricted simultaneous repair).

Conventions: cyclic ordering a_1..a_n of a zero-sum set of distinct nonzero
residues mod p; vertices v_i = a_1+...+a_i (v_n = 0 = v_0). Swapping a_i,a_{i+1}
replaces v_i by w_i = v_{i-1}+v_{i+1}-v_i and changes nothing else (cyclically,
up to translation).

(1) Theorem 2: 2-SAT formulation == brute force over all sets of pairwise
    non-adjacent swap positions (small p).
(2) Theorem 5: rank{v_i,w_i : i in I} >= 2s - a(I) for |I| < n/2 (formal forms).
(3) Random-ensemble reproduction: double-loop obstruction frequency,
    global Hall allocation (Theorem 3), unrestricted 2-SAT repair.
"""
import itertools, random, sys
from collections import defaultdict

sys.setrecursionlimit(10000)


def verts(a, p):
    v, s = [], 0
    for x in a:
        s = (s + x) % p
        v.append(s)
    return v  # v[n-1] == 0


def alts(v, p):
    n = len(v)
    return [(v[i - 1] + v[(i + 1) % n] - v[i]) % p for i in range(n)]


def is_simple(v):
    return len(set(v)) == len(v)


def two_sat(n, clauses):
    # literal 2*i = x_i true, 2*i+1 = x_i false; clause (l1 or l2)
    N = 2 * n
    g = [[] for _ in range(N)]
    gr = [[] for _ in range(N)]
    for l1, l2 in clauses:
        g[l1 ^ 1].append(l2); g[l2 ^ 1].append(l1)
        gr[l2].append(l1 ^ 1); gr[l1].append(l2 ^ 1)
    order, seen = [], [False] * N
    for s in range(N):
        if seen[s]:
            continue
        stack = [(s, 0)]; seen[s] = True
        while stack:
            u, k = stack[-1]
            if k < len(g[u]):
                stack[-1] = (u, k + 1)
                w = g[u][k]
                if not seen[w]:
                    seen[w] = True; stack.append((w, 0))
            else:
                order.append(u); stack.pop()
    comp, c = [-1] * N, 0
    for s in reversed(order):
        if comp[s] != -1:
            continue
        stack = [s]; comp[s] = c
        while stack:
            u = stack.pop()
            for w in gr[u]:
                if comp[w] == -1:
                    comp[w] = c; stack.append(w)
        c += 1
    return all(comp[2 * i] != comp[2 * i + 1] for i in range(n))


def repair_2sat(v, w):
    n = len(v)
    T = lambda i: 2 * i      # x_i (move)
    F = lambda i: 2 * i + 1  # not x_i (retain)
    cls = defaultdict(list)  # value -> list of (pos, literal giving that value)
    for i in range(n):
        cls[v[i]].append((i, F(i)))
        cls[w[i]].append((i, T(i)))
    clauses = []
    for lst in cls.values():
        for (i, li), (j, lj) in itertools.combinations(lst, 2):
            if i != j:
                clauses.append((li ^ 1, lj ^ 1))
    for i in range(n):
        clauses.append((F(i), F((i + 1) % n)))
    return two_sat(n, clauses)


def repair_brute(v, w):
    n = len(v)
    for mask in range(1 << n):
        if any((mask >> i) & 1 and (mask >> ((i + 1) % n)) & 1 for i in range(n)):
            continue
        fin = [w[i] if (mask >> i) & 1 else v[i] for i in range(n)]
        if len(set(fin)) == n:
            return True
    return False


def hall_ok(v, w):
    parent = {}
    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for a, b in zip(v, w):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
    E, V = defaultdict(int), defaultdict(int)
    for x in list(parent):
        V[find(x)] += 1
    for a in v:
        E[find(a)] += 1
    return all(E[r] <= V[r] for r in V)


def double_loop(v, w):
    occ = set(v)
    pos = defaultdict(list)
    for i, x in enumerate(v):
        pos[x].append(i)
    for lst in pos.values():
        if len(lst) >= 2 and sum(1 for i in lst if w[i] in occ) >= 2:
            return True
    return False


def rand_tuple(p, n, rng):
    while True:
        a = rng.sample(range(1, p), n - 1)
        last = (-sum(a)) % p
        if last != 0 and last not in a:
            a.append(last); rng.shuffle(a); return a


def short_zero_interval(a, p, maxlen=4):
    n = len(a)
    for L in range(2, maxlen + 1):
        for i in range(n):
            if sum(a[(i + t) % n] for t in range(L)) % p == 0:
                return True
    return False


# ---------- (1) Theorem 2 vs brute force ----------
def check_thm2():
    rng = random.Random(1)
    tot = agree = 0
    for p in (11, 13, 17, 19):
        for n in range(4, min(p - 3, 11) + 1):  # n=p-2 has no zero-sum set
            for _ in range(40):
                a = rand_tuple(p, n, rng)
                v = verts(a, p); w = alts(v, p)
                tot += 1
                agree += repair_2sat(v, w) == repair_brute(v, w)
    print(flush=True); print(f"[Thm2] 2-SAT vs brute force agree on {agree}/{tot}")
    assert agree == tot


# ---------- (2) Theorem 5 rank bound ----------
def rank_mod(rows, q=1000003):
    rows = [r[:] for r in rows]; r = 0
    m = len(rows[0]) if rows else 0
    for c in range(m):
        piv = next((k for k in range(r, len(rows)) if rows[k][c] % q), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], q - 2, q)
        rows[r] = [x * inv % q for x in rows[r]]
        for k in range(len(rows)):
            if k != r and rows[k][c] % q:
                f = rows[k][c]
                rows[k] = [(x - f * y) % q for x, y in zip(rows[k], rows[r])]
        r += 1
    return r


def check_thm5(nmax=11):
    worst = None; cnt = 0; tight = 0
    for n in range(4, nmax + 1):
        # coordinates: v_1..v_n with v_n = 0 removed? use free v_0..v_{n-1} cyclic,
        # and also the pinned version (v_{n-1}=0); report both.
        for pinned in (False, True):
            dim = n
            def vec_v(i):
                e = [0] * dim; e[i % n] = 1
                if pinned:
                    e[n - 1] = 0
                return e
            def vec_w(i):
                e = [0] * dim
                for j, c in ((i - 1, 1), (i + 1, 1), (i, -1)):
                    e[j % n] += c
                if pinned:
                    e[n - 1] = 0
                return e
            for s in range(1, (n - 1) // 2 + 1):  # s < n/2
                for I in itertools.combinations(range(n), s):
                    Iset = set(I)
                    a = sum(1 for i in I if (i + 1) % n in Iset)
                    rows = [vec_v(i) for i in I] + [vec_w(i) for i in I]
                    # translation invariance: rank of differences is what matters;
                    # test the raw statement and the difference version
                    rk = rank_mod(rows)
                    diffs = [[x - y for x, y in zip(r, rows[0])] for r in rows[1:]]
                    rkd = rank_mod(diffs) if diffs else 0
                    cnt += 1
                    bound = 2 * s - a
                    if rk < bound:
                        worst = worst or (n, pinned, I, rk, bound, 'raw')
                    if rkd < bound - 1:
                        worst = worst or (n, pinned, I, rkd, bound - 1, 'diff')
                    if rk == bound:
                        tight += 1
    print(f"[Thm5] checked {cnt} (n,I) cases; tight in {tight}; first violation: {worst}")
    return worst


# ---------- (3) random ensemble ----------
def ensemble(p, n, trials, seed=0):
    rng = random.Random(seed)
    dl = ha = rp = 0; f_tot = f_rp = 0
    for _ in range(trials):
        a = rand_tuple(p, n, rng)
        v = verts(a, p); w = alts(v, p)
        dl += double_loop(v, w)
        ha += hall_ok(v, w)
        ok = repair_2sat(v, w)
        rp += ok
        if not short_zero_interval(a, p):
            f_tot += 1; f_rp += ok
    print(f"[ens] p={p} n={n} dens={n/p:.3f}: double-loop {dl}/{trials}, "
          f"Hall {ha}/{trials}, 2SAT-repair {rp}/{trials}; "
          f"short-interval-free {f_rp}/{f_tot}", flush=True)


if __name__ == "__main__":
    check_thm2()
    check_thm5()
    for n in (100, 200, 300, 400, 500):
        ensemble(1009, n, 200)
    ensemble(10007, 1000, 40)
    ensemble(10007, 2000, 40)
    ensemble(10007, 3000, 40)
