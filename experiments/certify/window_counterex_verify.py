#!/usr/bin/env python3
"""Verify claims of the prefix-window report (Theorems 149, 150, 153, 154; Erdos #475).

Setup: A subset F_p^x zero-sum, C minimum nonempty zero-sum subset (k=|C|), B=A\\C (m=|B|).
For a C-order (c_1..c_k) and connector d: w_j=c_1+..+c_j, F={w_1..w_{k-1}, w_{k-1}+d}.
Absorbed ordering of A: c_1..c_{k-1}, d, c_k, rest of B-order.
Theorem 148: prefix P (vertices x_0=0..x_l=h), remainder R: every completion simple iff
  prefix vertices distinct, R zero-sum-free, (h+Sigma(R)) cap {x_i} = {0,h}.
All arithmetic exact mod p (Python ints)."""
import itertools, random, sys

OUT = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s); OUT.append(s); sys.stdout.flush()
RES = {}
def verdict(name, ok, extra=""):
    RES[name] = RES.get(name, True) and ok
    log(f"[{'PASS' if ok else 'FAIL'}] {name} {extra}")

def subset_sums(R, p):
    S = {0}
    for r in R:
        S |= {(s + r) % p for s in S}
    return S

def zsf(R, p):
    for t in range(1, len(R) + 1):
        for c in itertools.combinations(R, t):
            if sum(c) % p == 0: return False
    return True

def min_atoms(A, p):
    for t in range(1, len(A) + 1):
        res = [c for c in itertools.combinations(sorted(A), t) if sum(c) % p == 0]
        if res: return t, res
    return None, []

def vertices(seq, p):
    v = [0]
    for x in seq: v.append((v[-1] + x) % p)
    return v

def simple_cyclic(seq, p):
    v = vertices(seq, p)
    return v[-1] == 0 and len(set(v[:-1])) == len(seq)

def F_set(corder, d, p):
    w = [x % p for x in itertools.accumulate(corder)]
    k = len(corder)
    return set(w[:k-1]) | {(w[k-2] + d) % p}

def thm148(P, R, p):
    v = vertices(P, p); h = v[-1]
    c1 = len(set(v)) == len(v)
    c2 = zsf(R, p)
    c3 = ({(h + s) % p for s in subset_sums(R, p)} & set(v)) == {0, h}
    return c1, c2, c3, v, h

def all_completions_simple(P, R, p):
    return all(simple_cyclic(list(P) + list(o), p) for o in itertools.permutations(R))

def endpoint_expr(B, lam, p, r):
    b = sorted((lam * x) % p for x in B)
    return sum(b[:r]) + b[r + 1]

def overlap_report(A, p, tag):
    k, atoms = min_atoms(A, p)
    log(f"  {tag}: A={sorted(A)} min atom size {k}, atoms {atoms}")
    pw = all(set(a) & set(b) for a, b in itertools.combinations(atoms, 2))
    log(f"    atoms pairwise intersecting: {pw}")
    persist = True
    for C in atoms:
        Bc = sorted(set(A) - set(C))
        kb, ab = min_atoms(Bc, p)
        pwb = all(set(a) & set(b) for a, b in itertools.combinations(ab, 2))
        log(f"    delete {C}: complement {Bc} sum%p={sum(Bc)%p} min atom size {kb}, atoms {ab}; pairwise intersecting={pwb}; #atoms={len(ab)}")
        persist &= pwb and len(ab) >= 1
    return k, atoms, persist

def check_certificate(name, A, p, C, corder, d, P, R, final, vclaim):
    ok = True
    B = sorted(set(A) - set(C))
    ok &= sorted(C) == sorted(corder) and set(P) | set(R) == set(B) and len(P) + len(R) == len(B) and P[0] == d
    F = F_set(corder, d, p)
    c1, c2, c3, v, h = thm148(P, R, p)
    log(f"  {name}: C-order {corder}, d={d}, F={sorted(F)}; P={P} vertices {v} h={h}")
    hs = sorted({(h + s) % p for s in subset_sums(R, p)})
    log(f"    Thm148: distinct={c1} R zsf={c2} (h+Sigma(R)) cap V = {{0,h}}: {c3}; h+Sigma(R)={hs}")
    avoidF = not (set(v[1:]) & F)
    log(f"    prefix vertices avoid F: {avoidF}; brute-force all completions simple: {all_completions_simple(P, R, p)}")
    k = len(C)
    exp = list(corder[:k-1]) + [d, corder[k-1]] + list(P[1:]) + list(final[len(P)+k:])
    log(f"    expected absorbed ordering from construction prefix: {exp[:len(P)+k]}...; claimed {final}")
    ok &= list(final[:len(P)+k]) == exp[:len(P)+k] and sorted(final) == sorted(A)
    vf = vertices(final, p)
    simp = simple_cyclic(final, p)
    log(f"    final ordering vertices {vf[:-1]} (claimed {vclaim}); simple={simp}")
    ok &= c1 and c2 and c3 and avoidF and simp and tuple(vf[:-1]) == tuple(vclaim)
    return ok

# ---------------- Claim 1 ----------------
log("=== Claim 1: Theorem 150 endpoint inequality ===")
log("Derivation: in the lambda-frame with R's reps summing to S<p, h=p-S and the window is (h,p).")
log("Prefix vertices other than 0,h must lie in [1,h-1]; x_1=d and x_{l-1}=h-e force d,e<h (reps).")
log("T=R u {d,e} (r+2 distinct elts): S+max(d,e)=sum(T)-min(d,e) >= sum(T)-t_{r+1} >= b_1+..+b_r+b_{r+2}; need S+max<p.")

def window_valid_prefixes(A, p, C, rng=None, limit=None):
    """Yield (lam, P, R, corder, d) with |R|=k+1, |P|>=2, R reps sum < p in frame lam,
    prefix vertices distinct, avoid F, and (frame) vertices other than 0,h avoid window (h,p)."""
    k = len(C); B = sorted(set(A) - set(C)); r = k + 1
    for Rt in itertools.combinations(B, r):
        rest = [b for b in B if b not in Rt]
        for lam in range(1, p):
            S = sum((lam * x) % p for x in Rt)
            if S >= p: continue
            for P in itertools.permutations(rest):
                v = vertices(P, p); h = v[-1]
                if len(set(v)) != len(v): continue
                hl = (lam * h) % p
                if hl != p - S: continue
                if any((lam * x) % p > hl for x in v[1:-1]): continue
                for corder in itertools.permutations(C):
                    if not (set(v[1:]) & F_set(corder, P[0], p)):
                        yield lam, P, Rt, corder, P[0]
                        break

random.seed(150)
tested = viol = found = 0
for trial in range(400):
    p = random.choice([11, 13, 17, 19])
    n = random.randint(6, 8)
    A = random.sample(range(1, p), n - 1)
    last = (-sum(A)) % p
    if last == 0 or last in A: continue
    A = A + [last]
    k, atoms = min_atoms(A, p)
    for C in atoms:
        m = len(A) - k
        if m < k + 3: continue
        tested += 1
        for lam, P, Rt, corder, d in window_valid_prefixes(A, p, C):
            found += 1
            B = sorted(set(A) - set(C))
            val = endpoint_expr(B, lam, p, k + 1)
            if not val < p:
                viol += 1; log("  VIOLATION", p, A, C, lam, P, Rt, val)
log(f"  random sanity: {tested} (A,C) instances, {found} window-valid prefixes found, violations of b1+..+br+b(r+2)<p: {viol}")
verdict("Claim1 Theorem150", viol == 0 and found > 0)

# ---------------- Claim 2 ----------------
log("\n=== Claim 2: p=17 ===")
p = 17; A = [1, 2, 3, 4, 5, 11, 12, 13]
ok = sum(A) % p == 0
log(f"  sum mod 17 = {sum(A)%p}")
k, atoms, persist = overlap_report(A, p, "p=17")
ok &= k == 2 and sorted(atoms) == [(4, 13), (5, 12)]
claimed = {(4, 13): (17,18,26,27,27,24,26,27,27,25,24,29,28,25,41,38),
           (5, 12): (17,19,26,25,26,26,28,27,26,28,25,25,26,26,41,38)}
for C, seq in claimed.items():
    B = sorted(set(A) - set(C))
    got = tuple(endpoint_expr(B, lam, p, 3) for lam in range(1, p))
    log(f"  C={C}: B={B} b1+b2+b3+b5 over lam=1..16: {got}; matches claim: {got==seq}; min={min(got)} (>=17: {min(got)>=17})")
    ok &= got == seq and min(got) >= 17
c = check_certificate("cert p=17", A, p, (4, 13), (4, 13), 2, (2, 5, 3), (1, 11, 12),
                      (4, 2, 13, 5, 3, 1, 11, 12), (0, 4, 6, 2, 7, 10, 11, 5))
ok &= c
verdict("Claim2 p=17 example", ok, f"(persistent pairwise overlap of complement atoms: {persist})")

# ---------------- Claim 3 ----------------
log("\n=== Claim 3: p=23 ===")
p = 23; A = [1, 2, 3, 7, 8, 10, 11, 14, 17, 19]
invf = all((p - a) % p not in A for a in A)
log(f"  sum mod 23 = {sum(A)%p}; inverse-free = {invf}")
ok = sum(A) % p == 0 and invf
k, atoms, persist = overlap_report(A, p, "p=23")
claim_atoms = sorted([(1,3,19),(1,8,14),(2,7,14),(2,10,11),(10,17,19)])
ok &= k == 3 and sorted(atoms) == claim_atoms
mins = []
for C in claim_atoms:
    B = sorted(set(A) - set(C))
    vals = [endpoint_expr(B, lam, p, 4) for lam in range(1, p)]
    mins.append(min(vals))
    log(f"  C={C}: b1+b2+b3+b4+b6 over 22 dilations: {vals}; min={min(vals)}")
log(f"  minima {mins} (claimed [24,24,26,26,24]); all >= 23 so the strict window inequality (<23) fails for every atom: {all(x>=23 for x in mins)}")
ok &= mins == [24, 24, 26, 26, 24]
cands = [co for co in itertools.permutations((1, 3, 19)) if F_set(co, 10, p) == {3, 4, 14}]
log(f"  C-orders with d=10 giving F={{3,4,14}}: {cands}")
ok &= cands == [(3, 1, 19)]
c = check_certificate("cert p=23", A, p, (1, 3, 19), (3, 1, 19), 10, (10, 14, 11), (2, 7, 8, 17),
                      (3, 1, 10, 19, 14, 11, 7, 2, 8, 17), (0, 3, 4, 14, 10, 1, 12, 19, 21, 6))
ok &= c
verdict("Claim3 p=23 example", ok, f"(persistent pairwise overlap of complement atoms: {persist})")

# ---------------- Claim 4 ----------------
log("\n=== Claim 4: Theorem 153 example p=101 ===")
p = 101
C = [13, p - 13]
B = [x % p for x in (2, 1, -5, -7, -11, 3, 8, 9)]
A = B + C
ok = True
log(f"  A={sorted(A)} distinct={len(set(A))==len(A)} sum(B)%p={sum(B)%p} sum(C)%p={sum(C)%p}")
ok &= len(set(A)) == len(A) and sum(B) % p == 0
k, atoms = min_atoms(A, p)
log(f"  min atom size {k}, atoms {atoms}; C minimum atom: {tuple(sorted(C)) in atoms and k==2}")
ok &= k == 2 and tuple(sorted(C)) in atoms
R = [3, 8, 9]
S = sum(R); h = (-S) % p
W = set(range(h + 1, p))
log(f"  R={R} zsf={zsf(R,p)} S={S} endpoint h={h} W=[{min(W)}..{max(W)}]")
ok &= h == 81 and W == set(range(82, 101)) and zsf(R, p)
F = F_set((13, p - 13), 2, p)
log(f"  F with d=2, C-order (13,-13): {sorted(F)}")
ok &= F == {13, 15}
rest = [1, -5, -7, -11]
c1 = [(2 + x) % p for x in rest]
log(f"  after (2): candidates {c1}, outside W: {[c for c in c1 if c not in W]}")
ok &= c1 == [3, 98, 96, 92] and [c for c in c1 if c not in W] == [3]
c2 = [(3 + x) % p for x in rest[1:]]
log(f"  after (2,1): candidates {c2}, all in W: {all(c in W for c in c2)}")
ok &= c2 == [99, 97, 93] and all(c in W for c in c2)
# exhaustive: no window-valid prefix starting with d=2 (with this R)
Pset = [2, 1, p - 5, p - 7, p - 11]
nwin = 0
for perm in itertools.permutations(Pset[1:]):
    P = [2] + list(perm); v = vertices(P, p)
    if len(set(v)) == len(v) and v[-1] == h and not (set(v[1:]) & F) and not (set(v[1:-1]) & W):
        nwin += 1
log(f"  window-valid prefixes of B\\R starting with 2 (avoid F): {nwin}")
forb = {(h + s) % p for s in subset_sums(R, p)} - {0, h}
log(f"  exact-spectrum forbidden set (h+Sigma(R))\\{{0,h}} = {sorted(forb)}")
ok &= forb == {84, 89, 90, 92, 93, 98}
P = [2, 1, p - 5, p - 11, p - 7]
c1_, c2_, c3_, v, hh = thm148(P, R, p)
log(f"  prefix (2,1,-5,-11,-7) vertices {v}; Thm148 distinct={c1_} zsf={c2_} cap={c3_}; avoid F={not (set(v[1:]) & F)}")
ok &= v == [0, 2, 3, 99, 88, 81] and c1_ and c2_ and c3_ and not (set(v[1:]) & F)
goodR = [o for o in itertools.permutations(R) if not (set(vertices(P + list(o), p)[1:-1]) & F)]
full = [13] + [2, p - 13] + P[1:] + list(goodR[0]) if goodR else None
log(f"  R-orders avoiding F: {goodR}; absorbed ordering {full} simple={simple_cyclic(full,p) if full else None}")
ok &= bool(goodR) and simple_cyclic(full, p)
verdict("Claim4 Theorem153 example", ok)

# ---------------- Claim 5 ----------------
log("\n=== Claim 5: Theorem 154 (R u {d}, R u {e} zero-sum-free) ===")
log("Proof check: B zero-sum so h=-sigma(R). If d+s=0, s in Sigma(R): h+(sigma-s)=-s=d=x_1 in (h+Sigma(R)), x_1 not in {0,h} (l>=2). If e+s=0: h+s=h-e=x_{l-1}, same contradiction.")
random.seed(154)
nprefix = nviol = ninst = 0
for trial in range(300):
    p = random.choice([13, 17, 19, 23])
    n = random.randint(5, 8)
    A = random.sample(range(1, p), n - 1)
    last = (-sum(A)) % p
    if last == 0 or last in A: continue
    A = A + [last]
    k, atoms = min_atoms(A, p)
    C = random.choice(atoms)
    B = sorted(set(A) - set(C))
    if len(B) < 2: continue
    ninst += 1
    for l in range(2, len(B) + 1):
        for P in itertools.permutations(B, l):
            R = [b for b in B if b not in P]
            c1_, c2_, c3_, v, hh = thm148(P, R, p)
            if not (c1_ and c2_ and c3_): continue
            nprefix += 1
            if not zsf(R + [P[0]], p) or not zsf(R + [P[-1]], p):
                nviol += 1
                if nviol <= 5: log("  VIOLATION", p, A, C, P, R)
log(f"  {ninst} instances, {nprefix} split-breaking prefixes (Thm148, >=2 labels), violations {nviol}")
verdict("Claim5 Theorem154", nviol == 0 and nprefix > 0)

# ---------------- Claim 6 ----------------
log("\n=== Claim 6: Theorem 149 (tail shortening), interpreted as: Thm148-valid (P,R), |R|>=2, r in R => (P+r, R\\{r}) Thm148-valid ===")
log("Logic: h'=h+r in h+Sigma(R); h'!=0 (else R\\{r} zero-sum), h'!=h; so new vertex is fresh. R' zsf. h'+Sigma(R') subset h+Sigma(R) so meets old vertices only in {0,h}; h in h'+Sigma(R') iff -r in Sigma(R') (zero-sum in R), impossible. Hence cap = {0,h'}.")
random.seed(149)
nchk = nbad = 0
for trial in range(200):
    p = random.choice([13, 17, 19, 23])
    n = random.randint(5, 8)
    A = random.sample(range(1, p), n - 1)
    last = (-sum(A)) % p
    if last == 0 or last in A: continue
    A = A + [last]
    k, atoms = min_atoms(A, p)
    B = sorted(set(A) - set(atoms[0]))
    for l in range(1, len(B) - 1):
        for P in itertools.permutations(B, l):
            R = [b for b in B if b not in P]
            if not all(thm148(P, R, p)[:3]): continue
            for r in R:
                R2 = [x for x in R if x != r]
                nchk += 1
                if not all(thm148(list(P) + [r], R2, p)[:3]): nbad += 1
log(f"  extensions checked {nchk}, failures {nbad}")
verdict("Claim6 Theorem149 (as interpreted)", nbad == 0 and nchk > 0)

log("\nSUMMARY:", ", ".join(f"{k}={'PASS' if v else 'FAIL'}" for k, v in RES.items()))
with open(__file__.replace(".py", ".log"), "w") as f:
    f.write("\n".join(OUT) + "\n")
