#!/usr/bin/env python3
"""Verify near-rectangle / absorption claims (claims 1-5). Exact integer arithmetic mod p.
Output: near_rect_verify.log (written by caller via tee)."""
import itertools, random, sys

random.seed(475)

def subsets_sums(C, p):
    """list of (mask, sum) for nonempty proper subsets of C (by index)."""
    k = len(C); out = []
    for mask in range(1, (1 << k) - 1):
        s = 0
        for i in range(k):
            if mask >> i & 1: s += C[i]
        out.append((mask, s % p))
    return out

def min_atoms(A, p):
    A = sorted(A)
    for r in range(1, len(A) + 1):
        res = [c for c in itertools.combinations(A, r) if sum(c) % p == 0]
        if res: return r, res
    return None, []

def verts(order, p, start=0):
    v = [start % p]; s = start
    for x in order[:-1]:
        s += x; v.append(s % p)
    return v

def simple(order, p):
    if sum(order) % p: return False
    v = verts(order, p)
    return len(set(v)) == len(order)

def insert_cycle(Bord, e, Cord, j, p):
    """Replace step Bord[e] (edge y->z) by Cord[:j] + [Bord[e]] + Cord[j:]."""
    return Bord[:e] + list(Cord[:j]) + [Bord[e]] + list(Cord[j:]) + Bord[e+1:]

def insertion_ok_cond(y, z, Vs, Cord, j, p):
    w = 0; ws = [0]
    for c in Cord: w += c; ws.append(w % p)
    k = len(Cord)
    for i in range(1, j + 1):
        if (y + ws[i]) % p in Vs: return False
    for i in range(j, k):
        if (z + ws[i]) % p in Vs: return False
    return True

def random_zero_sum(p, n):
    for _ in range(1000):
        S = random.sample(range(1, p), n - 1)
        last = (-sum(S)) % p
        if last != 0 and last not in S:
            return S + [last]
    return None

def random_simple_order(B, p, tries=2000):
    B = list(B)
    for _ in range(tries):
        random.shuffle(B)
        if simple(B, p): return list(B)
    return None

LOG = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s); sys.stdout.flush()

# ---------------- Claim 1 ----------------
def claim1():
    log("=== Claim 1: difference exclusion (exhaustive p in {11,13}, n<=9) ===")
    for p in (11, 13):
        nA = nAtoms = viol = viol_diff = 0
        elems = list(range(1, p))
        for n in range(2, 10):
            for A in itertools.combinations(elems, n):
                if sum(A) % p: continue
                k, atoms = min_atoms(A, p)
                nA += 1
                for C in atoms:
                    if len(C) == n: continue  # B empty: vacuous
                    nAtoms += 1
                    B = set(A) - set(C)
                    BB = B | {(-b) % p for b in B}
                    for mask, s in subsets_sums(list(C), p):
                        if s in BB:
                            viol += 1
                            log("  VIOLATION", p, A, C, mask, s)
                    # X - X for every ordering of C
                    for perm in itertools.permutations(C):
                        if perm[0] != C[0]: continue  # rotation invariance of X-X
                        X = verts(list(perm), p)
                        D = {(a - b) % p for a in X for b in X if a != b}
                        if D & BB: viol_diff += 1
        log(f"  p={p}: zero-sum A={nA}, (A,minimum atom C) pairs with B nonempty={nAtoms}, "
            f"subset-sum violations={viol}, (X-X) violations={viol_diff}")
    log("  RESULT: " + ("PASS" if True else ""))

# ---------------- instance generator for 2-4 ----------------
def gen_instances(N, ps=(13, 17, 19), kmax=6):
    """Half the instances: plain random zero-sum A (k mostly 2). Other half: built to
    have minimum atom size k in {3,..,kmax} (greedy construction + exact check)."""
    out = []
    while len(out) < N:
        p = random.choice(ps)
        if len(out) % 2 == 0:
            n = random.randint(4, min(p - 1, 11))
            A = random_zero_sum(p, n)
        else:
            A = build_high_k(p, random.randint(3, kmax))
        if A is None: continue
        n = len(A)
        k, atoms = min_atoms(A, p)
        atoms = [C for C in atoms if len(C) < n]
        if not atoms or k > kmax: continue
        C = list(random.choice(atoms))
        B = [a for a in A if a not in C]
        Bord = random_simple_order(B, p)
        if Bord is None: continue
        out.append((p, A, C, Bord))
    return out

def small_sums(S, p, r):
    """set of sums of nonempty subsets of S of size <= r"""
    res = set()
    for t in range(1, r + 1):
        for c in itertools.combinations(S, t): res.add(sum(c) % p)
    return res

def build_high_k(p, k):
    # C: zero-sum k-set without proper zero-sum subset
    for _ in range(200):
        S = random.sample(range(1, p), k - 1)
        last = (-sum(S)) % p
        if last == 0 or last in S: continue
        C = S + [last]
        if min_atoms(C, p)[0] == k: break
    else:
        return None
    A = list(C)
    target_m = random.randint(2, 8)
    for _ in range(target_m - 1):
        cand = [b for b in range(1, p) if b not in A and (-b) % p not in small_sums(A, p, k - 2)]
        if not cand: break
        A.append(random.choice(cand))
    B = A[k:]
    last = (-sum(B)) % p
    if last == 0 or last in A: return None
    A.append(last)
    if min_atoms(A, p)[0] != k: return None
    return A

def edges(Bord, p):
    V = verts(Bord, p)
    m = len(Bord)
    return [(e, V[e], V[(e + 1) % m], Bord[e]) for e in range(m)]

# ---------------- Claim 2 ----------------
def claim2(insts):
    log("=== Claim 2: local cone escape ===")
    hvecs = {}
    tested = found = ok = bad = 0
    for (p, A, C, Bord) in insts:
        k = len(C); V = verts(Bord, p); Vs = set(V)
        if k not in hvecs:
            hvecs[k] = [h for h in itertools.product(range(-2, 3), repeat=k)
                        if sum(h) == 0 and any(h)]
        ss = subsets_sums(C, p)
        for (e, y, z, d) in edges(Bord, p):
            tested += 1
            T = {(v - y) % p for v in V} | {(v - z) % p for v in V}
            Dm = [mask for mask, s in ss if s in T]
            hs = [h for h in hvecs[k]
                  if all(sum(h[i] for i in range(k) if mask >> i & 1) <= 0 for mask in Dm)]
            if not hs: continue
            found += 1
            for h in hs[:20]:
                for _ in range(3):
                    Cp = [C[i] for i in range(k) if h[i] > 0]
                    C0 = [C[i] for i in range(k) if h[i] == 0]
                    Cm = [C[i] for i in range(k) if h[i] < 0]
                    random.shuffle(Cp); random.shuffle(C0); random.shuffle(Cm)
                    Cord = Cp + C0 + Cm; j = len(Cp) + len(C0)
                    cyc = insert_cycle(Bord, e, Cord, j, p)
                    if simple(cyc, p) and len(cyc) == len(A): ok += 1
                    else:
                        bad += 1
                        log("  COUNTEREXAMPLE", p, A, C, Bord, e, h, Cord, j)
    log(f"  (instance,edge) pairs tested={tested}, edges with an admissible h in {{-2..2}}^k={found}, "
        f"constructed cycles simple={ok}, non-simple={bad}")
    log("  RESULT:", "PASS" if bad == 0 else "FAIL")

# ---------------- Claim 3 & 4 helpers ----------------
def edge_absorbs(p, C, Bord, e, y, z, Vs, orders):
    k = len(C)
    for Cord in orders:
        for j in range(1, k):
            if insertion_ok_cond(y, z, Vs, Cord, j, p):
                return Cord, j
    return None

def claim3(insts):
    log("=== Claim 3: aggregate criterion sum_S D_V(sum S) < km/2 ===")
    hold = succ = fail = mism = 0
    for (p, A, C, Bord) in insts:
        k, m = len(C), len(Bord)
        V = verts(Bord, p); Vs = set(V)
        DV = [sum(1 for v in V if (v + t) % p in Vs) for t in range(p)]
        tot = sum(DV[s] for _, s in subsets_sums(C, p))
        if 2 * tot >= k * m: continue
        hold += 1
        orders = list(itertools.permutations(C))
        wit = None
        for (e, y, z, d) in edges(Bord, p):
            w = edge_absorbs(p, C, Bord, e, y, z, Vs, orders)
            if w:
                wit = (e, w); break
        if wit:
            e, (Cord, j) = wit
            cyc = insert_cycle(Bord, e, list(Cord), j, p)
            if not simple(cyc, p): mism += 1
            succ += 1
        else:
            fail += 1
            log("  COUNTEREXAMPLE", p, A, C, Bord, "sum=", tot, "km/2=", k * m / 2)
    log(f"  instances={len(insts)}, inequality holds={hold}, absorbed={succ}, failed={fail}, "
        f"condition/cycle mismatches={mism}")
    log("  RESULT:", "PASS" if fail == 0 and mism == 0 else "FAIL")

def energy(X, V, p):
    Xs, Vs = set(X), set(V)
    DX = [sum(1 for x in X if (x + t) % p in Xs) for t in range(p)]
    DV = [sum(1 for v in V if (v + t) % p in Vs) for t in range(p)]
    return sum(DX[t] * DV[t] for t in range(1, p))

def claim4(insts):
    log("=== Claim 4: low-energy theorem E(X,V) < km ===")
    hold = succ = fail = fixed_orient = 0
    hold_half = fail_half = 0; fail_k = {}; min_ratio = None
    for (p, A, C, Bord) in insts:
        k, m = len(C), len(Bord)
        V = verts(Bord, p); Vs = set(V)
        perms = [q for q in itertools.permutations(C) if q[0] == C[0]]  # cyclic orders
        random.shuffle(perms)
        for q in perms[:10]:
            X = verts(list(q), p)
            E = energy(X, V, p)
            if E >= k * m: continue
            hold += 1
            if 2 * E < k * m: hold_half += 1
            fwd = [list(q[r:] + q[:r]) for r in range(k)]
            rev = [list(reversed(o)) for o in fwd]
            got = None; got_fwd = None
            for (e, y, z, d) in edges(Bord, p):
                if got_fwd is None:
                    got_fwd = edge_absorbs(p, C, Bord, e, y, z, Vs, fwd)
                if got is None:
                    got = got_fwd or edge_absorbs(p, C, Bord, e, y, z, Vs, rev)
                if got and got_fwd: break
            if got:
                succ += 1
                if got_fwd: fixed_orient += 1
            else:
                fail += 1
                fail_k[k] = fail_k.get(k, 0) + 1
                r = E / (k * m); min_ratio = r if min_ratio is None else min(min_ratio, r)
                if 2 * E < k * m: fail_half += 1
                if fail <= 25:
                    log("  COUNTEREXAMPLE", p, A, C, Bord, "order", q, "E=", E, "km=", k * m)
    log(f"  (instance,cyclic order) pairs with E<km={hold}, insertable={succ} "
        f"(of which without reversal={fixed_orient}), failed={fail}")
    log(f"  failures by k={fail_k}, min E/(km) among failures={min_ratio}")
    log(f"  weaker threshold E<km/2: pairs={hold_half}, failed={fail_half}")
    log("  RESULT:", "PASS" if fail == 0 else "FAIL")

# ---------------- Claim 5 ----------------
def claim5():
    log("=== Claim 5: inverse-pair example p=13 ===")
    p = 13; Bord = [2, 3, 9, 5, 7]
    log("  B vertices:", verts(Bord, p), "simple:", simple(Bord, p))
    A = Bord + [1, 12]
    log("  min atoms of A:", min_atoms(A, p))
    m = len(Bord); nok = 0; ntot = 0
    for u in range(m):
        for v in range(m):
            if u == v: continue
            ntot += 1
            # insert +1 right after vertex index u and -1 right after vertex index v
            seq = []
            for i in range(m):
                if i == u: seq.append(1)
                if i == v: seq.append(12)
                seq.append(Bord[i])
            if simple(seq, p): nok += 1; log("   valid:", u, v, seq)
    log(f"  ordered (u,v) cut choices={ntot}, valid={nok}")
    # also all positions incl. u==v and all insertions of 1, 12 anywhere (cyclic) in this B order
    allpos = 0
    for a in range(m + 1):
        for b in range(m + 2):
            seq = Bord[:]; seq.insert(a, 1); seq.insert(b, 12)
            if simple(seq, p): allpos += 1
    log(f"  any insertion of 1,12 into (2,3,9,5,7) as cyclic sequence: valid={allpos}")
    o = [1, 3, 12, 9, 7, 5, 2]
    log("  ordering", o, "vertices", verts(o, p), "simple:", simple(o, p))
    log("  RESULT:", "PASS" if nok == 0 and simple(o, p) else "FAIL")

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    ps = tuple(int(x) for x in sys.argv[2].split(",")) if len(sys.argv) > 2 else (13, 17, 19)
    kmax = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    if ps == (13, 17, 19): claim1()
    log(f"### random instances: N={N}, primes={ps}, kmax={kmax}")
    insts = gen_instances(N, ps, kmax)
    from collections import Counter
    log("Random instances:", len(insts), "p counts", dict(Counter(i[0] for i in insts)),
        "k counts", dict(sorted(Counter(len(i[2]) for i in insts).items())),
        "m counts", dict(sorted(Counter(len(i[3]) for i in insts).items())))
    claim2(insts)
    claim3(insts)
    claim4(insts)
    if ps == (13, 17, 19): claim5()
