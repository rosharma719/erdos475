#!/usr/bin/env python3
"""Verify claims (Theorems 156-163) of the big-tail obstruction report
(Graham rearrangement conjecture, Erdos #475).

Setup: A = B u C zero-sum in F_p^*, C a minimum zero-sum subset (k = |C|),
m = |B|.  Sigma(R) = all subset sums of R (incl. 0).
E_B(R) = {b in B\\R : R u {b} zero-sum-free}.
Exact arithmetic mod p, standard library only.
usage: python3 bigtail_obstruction_verify.py > bigtail_obstruction_verify.log
"""
import itertools, random, sys

random.seed(20261130)
RESULTS = []


def report(name, ok, detail=""):
    RESULTS.append((name, ok))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  -- {detail}" if detail else ""))
    sys.stdout.flush()


def sigma(R, p):
    S = {0}
    for r in R:
        S |= {(s + r) % p for s in S}
    return S


def zsf(R, p):
    """zero-sum-free: no nonempty subset sums to 0 (mod p)."""
    S = {0}
    for r in R:
        new = {(s + r) % p for s in S}
        if 0 in new:
            return False
        S |= new
    return True


def EB(B, R, p):
    Rs = set(R)
    return [b for b in B if b not in Rs and zsf(list(R) + [b], p)]


def zero_sum_subsets(X, p):
    """all nonempty zero-sum subsets (as frozensets of indices) of list X."""
    out = []
    n = len(X)
    for mask in range(1, 1 << n):
        if sum(X[i] for i in range(n) if mask >> i & 1) % p == 0:
            out.append(mask)
    return out


def atoms_masks(X, p):
    """minimal zero-sum subsets (bitmasks over indices of X)."""
    zs = zero_sum_subsets(X, p)
    zs.sort(key=lambda m: bin(m).count("1"))
    atoms = []
    for m in zs:
        if not any((a & m) == a for a in atoms):
            atoms.append(m)
    return atoms


def nu(X, p):
    """max number of disjoint nonempty zero-sum subsets (disjoint atoms suffice)."""
    atoms = atoms_masks(X, p)
    best = 0

    def rec(i, used, cnt):
        nonlocal best
        if cnt + (len(atoms) - i) <= best:
            return
        best = max(best, cnt)
        for j in range(i, len(atoms)):
            if atoms[j] & used == 0:
                rec(j + 1, used | atoms[j], cnt + 1)
    rec(0, 0, 0)
    return best


def min_atoms(A, p):
    for k in range(1, len(A) + 1):
        res = [c for c in itertools.combinations(A, k) if sum(c) % p == 0]
        if res:
            return k, res
    return None, []


def vertices(seq, p, start=0):
    v = [start % p]
    for x in seq:
        v.append((v[-1] + x) % p)
    return v


def random_zero_sum_set(p, n):
    while True:
        S = random.sample(range(1, p), n - 1)
        last = (-sum(S)) % p
        if last != 0 and last not in S:
            return S + [last]


# ---------------------------------------------------------------- Claim 1
def claim1():
    print("\n=== Claim 1: Theorem 156 (|R| <= m - nu(B) - 1 when E_B(R) nonempty) ===")
    print("Logic: if b in E_B(R) then T = R u {b} is zero-sum-free, so each of nu(B)")
    print("disjoint zero-sum subsets of B contains an element of B \\ T; these are")
    print("distinct, so nu(B) <= m - |R| - 1.  Sound.")
    tests = viol = 0
    for _ in range(4000):
        p = random.choice([7, 11, 13, 17, 19, 23])
        n = random.randint(3, min(p - 1, 11))
        A = random_zero_sum_set(p, n)
        k, cs = min_atoms(A, p)
        C = random.choice(cs)
        B = [a for a in A if a not in C]
        m = len(B)
        if m == 0:
            continue
        nB = nu(B, p)
        for r in range(0, m + 1):
            for R in itertools.combinations(B, r):
                if not zsf(R, p):
                    continue
                if EB(B, R, p):
                    tests += 1
                    if len(R) > m - nB - 1:
                        viol += 1
                        print("  violation", p, A, C, R)
    report("Claim 1 Theorem 156", viol == 0, f"{tests} (A,C,R) with E nonempty tested, {viol} violations")


# ---------------------------------------------------------------- Claim 2
def overlapping_atoms(X, p):
    at = atoms_masks(X, p)
    for a, b in itertools.combinations(at, 2):
        if a & b:
            return True, a, b, at
    return False, None, None, at


def masks_to_set(mask, X):
    return [X[i] for i in range(len(X)) if mask >> i & 1]


def claim2():
    print("\n=== Claim 2: Theorem 157 family ===")
    allok = True
    for q in (4, 5, 6):
        for M, p in ((100, 10007), (1000, 100003)):
            J = [M, 2 * M] + list(range(1, q - 1))
            A = []
            for j in J:
                A += [j % p, (-j) % p]
            A += [x % p for x in (3 * M, 4 * M, -7 * M, 5 * M, 6 * M, -11 * M)]
            assert len(set(A)) == len(A) == 2 * q + 6, "elements not distinct"
            total_abs = sum(min(a, p - a) for a in A)
            ok = sum(A) % p == 0 and 2 * total_abs < p
            k, cs = min_atoms(A, p)
            pairs = sorted(tuple(sorted((j % p, (-j) % p))) for j in J)
            ok_atoms = k == 2 and sorted(tuple(sorted(c)) for c in cs) == pairs
            line = f"q={q} M={M} p={p}: zero-sum&p>2*sum|a| {ok}; k={k}; min atoms = inverse pairs {ok_atoms}"
            ok &= ok_atoms
            m = len(A) - 2
            ok_m = m == 2 * q + 4
            ok &= ok_m
            # each minimum atom
            per = []
            for C in cs:
                B = [a for a in A if a not in C]
                ov, a1, a2, at = overlapping_atoms(B, p)
                ok &= ov
                big = 0
                ext = 0
                for r in range(m // 2 + 1, m + 1):
                    for R in itertools.combinations(B, r):
                        if 2 * len(R) > m and zsf(R, p):
                            big += 1
                            if EB(B, R, p):
                                ext += 1
                                if ext <= 3:
                                    print("   R with extension:", R)
                ok &= big > 0 and ext == 0
                nB = nu(B, p)
                sym = lambda x: x if x < p // 2 else x - p
                per.append((tuple(sym(c) for c in C), ov, len(at), big, ext, nB,
                            [sym(x) for x in masks_to_set(a1, B)] if ov else None,
                            [sym(x) for x in masks_to_set(a2, B)] if ov else None))
            print(line + f"; m={m} ({ok_m})")
            for C, ov, nat, big, ext, nB, s1, s2 in per:
                print(f"   C={C}: overlapping atoms in B {ov} (e.g. {s1} & {s2}; #atoms={nat}); "
                      f"#zsf R with |R|>m/2 = {big}; #with E nonempty = {ext}; nu(B)={nB}, m-nu-1={m-nB-1}")
            allok &= ok
    report("Claim 2 Theorem 157 family (q=4,5,6)", allok)


# ---------------------------------------------------------------- Claim 3
def claim3():
    print("\n=== Claim 3: p=17, A={1,2,3,4,5,6,8,10} ===")
    A = [1, 2, 3, 4, 5, 6, 8, 10]
    for p in (17, 13):
        s = sum(A) % p
        k, cs = min_atoms(A, p)
        print(f"p={p}: sum(A) mod p = {s}; {{3,10}} sum mod p = {13 % p}; {{5,8}} sum mod p = {13 % p}; "
              f"min zero-sum size k={k}, min zero-sum subsets={cs}")
    p = 17
    okstated = sum(A) % p == 0
    report("Claim 3 as stated (p=17)", okstated,
           "A sums to 39 = 5 mod 17, and {3,10},{5,8} sum to 13 != 0 mod 17; A is not zero-sum mod 17")
    # re-test at p = 13, where the data are consistent
    p = 13
    k, cs = min_atoms(A, p)
    ok = sum(A) % p == 0 and sorted(cs) == [(3, 10), (5, 8)]
    for C in cs:
        B = [a for a in A if a not in C]
        m = len(B)
        tails = [R for R in itertools.combinations(B, 4) if zsf(R, p)]
        exts = [(R, EB(B, R, p)) for R in tails]
        ov, a1, a2, at = overlapping_atoms(B, p)
        atoms = [masks_to_set(a, B) for a in at]
        print(f"p=13 C={C}: B={B} m={m}; zsf 4-tails={tails}; extensions={[e for _, e in exts]}; "
              f"atoms of B={atoms}; overlap {ov}")
        ok &= len(tails) == 4 and all(not e for _, e in exts) and ov
        # persistent overlap: after deleting any minimum atom of B (if any), still overlapping atoms?
        kB, csB = min_atoms(B, p)
        for C2 in csB:
            B2 = [b for b in B if b not in C2]
            ov2 = overlapping_atoms(B2, p)[0]
            print(f"     delete min atom {C2} of B (size {kB}): remaining {B2}, overlapping atoms {ov2}")
    report("Claim 3 at p=13 (corrected modulus)", ok)


# ---------------------------------------------------------------- Claim 4
def claim4():
    print("\n=== Claim 4: Theorem 159 explicit instance, p=101 ===")
    p = 101
    C = [40 % p, -40 % p]
    Bint = [1, 2, 3, 4, 5, 6, 7, 8, 28, -28, -36]
    B = [b % p for b in Bint]
    A = B + C
    ok = True
    ok &= len(set(A)) == len(A) and 0 not in A
    ok &= sum(B) % p == 0 and sum(C) % p == 0
    print("A distinct nonzero, B zero-sum, C zero-sum:", ok)
    k, cs = min_atoms(A, p)
    sym = lambda x: x if x <= p // 2 else x - p
    print(f"min zero-sum size k={k}; minimum atoms = {[tuple(sym(x) for x in c) for c in cs]}")
    ok &= k == 2 and tuple(sorted(C)) in [tuple(sorted(c)) for c in cs]
    print("C is a minimum atom (not unique: {28,-28} is also one; minimum size 2 either way)")
    pre = [7, 8, 28]
    v = vertices(pre, p)
    print("prefix (7,8,28) vertices", v)
    ok &= v == [0, 7, 15, 43]
    F = {C[0] % p, (C[0] + 7) % p}
    print("F (C-order (40,-40), d=7) =", sorted(F))
    ok &= F == {40, 47}
    ok &= not (set(v) & F)
    h = v[-1]
    coll = {b: (h + b) % p for b in (-28, -36)}
    print("h=43; next vertices for -28,-36:", coll)
    ok &= coll[-28] == 15 and coll[-36] == 7 and all(x in v for x in coll.values())
    # remaining prefix label set Q = {-28,-36}; both collide internally
    P2 = [7, 8, 28, 1, -28, -36]
    v2 = vertices(P2, p)
    print("P' vertices", v2, "distinct", len(set(v2)) == len(v2), "avoid F", not (set(v2) & F))
    ok &= v2 == [0, 7, 15, 43, 44, 16, 81] and len(set(v2)) == 7 and not (set(v2) & F)
    final = [40, 7, -40, 8, 28, 1, -28, -36, 2, 3, 4, 5, 6]
    ok &= sorted(x % p for x in final) == sorted(A)
    vf = vertices(final, p)
    print("final ordering vertices", vf)
    distinct = len(set(vf[:-1]))
    print("cyclic vertices distinct:", distinct, "returns to 0:", vf[-1] == 0)
    ok &= distinct == 13 and vf[-1] == 0
    # inverse pair in B: report whether it matters
    invB = [(a, b) for a, b in itertools.combinations(Bint, 2) if (a + b) % p == 0]
    print("inverse pairs inside B:", invB,
          "-> C is a minimum atom but not the unique one; B is not zero-sum-free-of-pairs;"
          " the ordering itself is simple regardless")
    report("Claim 4 Theorem 159 instance", ok, f"C minimum atom (k=2) but B contains inverse pair {invB}")


# ---------------------------------------------------------------- Claim 5
def claim5():
    print("\n=== Claim 5: Theorem 160 trace identity ===")
    print("Logic: B zero-sum => h = -(Sum Q + Sum R).  h+b = -s (s in Sigma(R)) <=> b = Sum Q + (Sum R - s),")
    print("and s -> Sum R - s is a bijection of Sigma(R) (complement).  Sound for every b.")
    tests = fails = 0
    for _ in range(20000):
        p = random.choice([11, 13, 17, 19, 23, 29, 31])
        n = random.randint(3, min(p - 1, 12))
        B = random_zero_sum_set(p, n)
        random.shuffle(B)
        i, j = sorted(random.sample(range(n + 1), 2))
        P, Q, R = B[:i], B[i:j], B[j:]
        h = sum(P) % p
        SR = sigma(R, p)
        negSR = {(-s) % p for s in SR}
        sQ = sum(Q) % p
        for b in range(p):
            tests += 1
            lhs = (h + b) % p in negSR
            rhs = (b - sQ) % p in SR
            if lhs != rhs:
                fails += 1
    report("Claim 5 Theorem 160", fails == 0, f"{tests} (state,b) tests, {fails} failures")


# ---------------------------------------------------------------- Claim 6
def claim6_instance(R, Q, C, p, verbose=True):
    B = R + Q
    A = [x % p for x in B + C]
    ok = len(set(A)) == len(A) and 0 not in A and sum(B) % p == 0 and sum(C) % p == 0
    k, cs = min_atoms(A, p)
    sym = lambda x: x if x <= p // 2 else x - p
    ok_atom = k == len(C) and tuple(sorted(x % p for x in C)) in [tuple(sorted(c)) for c in cs]
    ok &= ok_atom
    Bp = [x % p for x in B]
    Rp = [x % p for x in R]
    E = sorted(sym(e) for e in EB(Bp, Rp, p))
    ok_E = E == sorted(Q[:2])
    ok &= ok_E and zsf(Rp, p)
    negSR = {(-s) % p for s in sigma(Rp, p)}
    s = sum(R)
    ok_int = negSR == {(-t) % p for t in range(s + 1)}
    ok &= ok_int
    rows = []
    allblocked2 = True
    for order in itertools.permutations(Q):
        v = vertices(order, p)
        # first step i>=1 where vertex x_i is blocked: repeats an earlier vertex or,
        # being a non-final vertex, lies in -Sigma(R)
        blk = None
        for i in range(1, len(v)):
            if v[i] in v[:i]:
                blk = (i, sym(v[i]), "repeat")
                break
            if i < len(Q) and v[i] in negSR:
                blk = (i, sym(v[i]), "in -Sigma(R)")
                break
        rows.append((order, [sym(x) for x in v], blk))
        if blk is None or blk[0] > 2:
            allblocked2 = False
    if verbose:
        print(f"  R={R} Q={Q} C={C} p={p}: valid {ok}; k={k} C min atom {ok_atom}; "
              f"E_B(R)={E}; -Sigma(R)=[-{s},0] {ok_int}")
        for order, v, blk in rows:
            print(f"    order {order}: vertices {v}; first block {blk}")
    return ok, allblocked2, rows


def claim6():
    print("\n=== Claim 6: Theorem 161 example ===")
    ok, b2, rows = claim6_instance([1, 2, 3, 4, 5], [6, 7, -13, -15], [20, 21, -41], 10007)
    # count orderings blocked at step <=2 vs later
    late = [r for r in rows if r[2] is None or r[2][0] > 2]
    print(f"  orderings blocked by step 2: {24 - len(late)}/24; blocked later: {[(o, b) for o, _, b in late]}")
    report("Claim 6a Theorem 161 example (E_B(R)={6,7}, every ordering blocked)", ok and all(r[2] for r in rows),
           "every ordering of Q is blocked")
    report("Claim 6b 'blocked at the second step' (literal: by vertex x_2)", b2,
           "" if b2 else "orderings starting (6,7) or (7,6) reach x_2=13 not in [-15,0]; blocked only at x_3 "
           "(13-13=0 repeat, or 13-15=-2 in -Sigma(R)). Orderings starting -13/-15 are blocked at x_1; "
           "orderings starting 6,-13 etc. at x_2.")
    print("  Unbounded version (interpretation: R={1..r}, Q={r+1,r+2,-(2r+3),-r(r+1)/2},")
    print("  C={X,X+1,-(2X+1)} with X=10r^2, p prime > 2*sum|a|):")
    allok = True
    for r in (5, 6, 7):
        R = list(range(1, r + 1))
        s = r * (r + 1) // 2
        Q = [r + 1, r + 2, -(2 * r + 3), -s]
        X = 10 * r * r
        C = [X, X + 1, -(2 * X + 1)]
        p = 4 * (sum(map(abs, R + Q + C))) + 1
        while not all(p % d for d in range(2, int(p ** .5) + 1)):
            p += 1
        okr, b2r, rowsr = claim6_instance(R, Q, C, p, verbose=False)
        allb = all(rw[2] for rw in rowsr)
        maxstep = max(rw[2][0] for rw in rowsr if rw[2])
        print(f"   r={r}: p={p}, valid/E={{r+1,r+2}}/interval {okr}, all orderings blocked {allb}, "
              f"latest block step {maxstep}")
        allok &= okr and allb
    report("Claim 6c unbounded version r=5,6,7 (as interpreted)", allok)


# ---------------------------------------------------------------- Claim 7
def claim7():
    print("\n=== Claim 7: Theorem 162 release safety ===")
    print("Logic: if h+r = -s with s in Sigma(R\\{r}) then h = -(r+s) in -Sigma(R); h is a noninitial")
    print("prefix vertex (prefix length >= 1), contradiction.  Uses only h in the hypothesis set.")
    tests = fails = 0
    tries = 0
    while tests < 20000 and tries < 2000000:
        tries += 1
        p = random.choice([11, 13, 17, 19, 23, 29, 31, 37])
        n = random.randint(3, min(p - 1, 12))
        B = random_zero_sum_set(p, n)
        random.shuffle(B)
        l = random.randint(1, n - 2)
        rlen = random.randint(1, n - l - 1)  # Q nonempty (prefix incomplete)
        P, R, Q = B[:l], B[l:l + rlen], B[l + rlen:]
        v = vertices(P, p)
        negSR = {(-s) % p for s in sigma(R, p)}
        if any(x in negSR for x in v[1:]):
            continue
        tests += 1
        h = v[-1]
        for i, r in enumerate(R):
            Rm = R[:i] + R[i + 1:]
            if (h + r) % p in {(-s) % p for s in sigma(Rm, p)}:
                fails += 1
                print("  failure", p, P, Q, R, r)
    report("Claim 7 Theorem 162", fails == 0, f"{tests} prefix states (random, R not required zsf), {fails} failures")


# ---------------------------------------------------------------- Claim 8
def claim8():
    print("\n=== Claim 8: Theorem 163 exchange criterion (statement not supplied; tested form below) ===")
    print("Tested: for zero-sum-free R in B, r in R, b in B\\R:")
    print("  (R\\{r}) u {b} zero-sum-free  <=>  -b notin Sigma(R\\{r})  <=>  every zero-sum subset of R u {b} contains r")
    print("Also: b in E_B(R) <=> -b notin Sigma(R).")
    tests = fails = 0
    for _ in range(6000):
        p = random.choice([7, 11, 13, 17, 19, 23])
        n = random.randint(3, min(p - 1, 10))
        B = random_zero_sum_set(p, n)
        for rl in range(1, n):
            for R in itertools.combinations(B, rl):
                if not zsf(R, p):
                    continue
                SR = sigma(R, p)
                for b in B:
                    if b in R:
                        continue
                    tests += 1
                    if (b in EB(B, R, p)) != ((-b) % p not in SR):
                        fails += 1
                        print("  E failure", p, B, R, b)
                    RU = list(R) + [b]
                    zs = zero_sum_subsets(RU, p)
                    for i, r in enumerate(R):
                        Rm = R[:i] + R[i + 1:]
                        a1 = zsf(Rm + (b,), p)
                        a2 = (-b) % p not in sigma(Rm, p)
                        a3 = all(z >> i & 1 for z in zs)
                        tests += 1
                        if not (a1 == a2 == a3):
                            fails += 1
                            print("  exch failure", p, B, R, r, b, a1, a2, a3)
    report("Claim 8 Theorem 163 (assumed form)", fails == 0, f"{tests} brute-force checks, {fails} failures")


if __name__ == "__main__":
    claim1()
    claim2()
    claim3()
    claim4()
    claim5()
    claim6()
    claim7()
    claim8()
    print("\n=== SUMMARY ===")
    for n, ok in RESULTS:
        print(f"{'PASS' if ok else 'FAIL'}  {n}")
