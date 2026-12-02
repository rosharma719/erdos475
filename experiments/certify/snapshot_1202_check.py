"""Checks for the 2026-12-02 research snapshot (atom-multiplicity constructions)."""
import itertools, random
from fractions import Fraction

def atoms_of(A, add, zero, issum0):
    A = list(A); out = []
    for r in range(1, len(A) + 1):
        for c in itertools.combinations(A, r):
            if issum0(c) and not any(set(a) < set(c) for a in out):
                out.append(c)
    return [frozenset(a) for a in out]

def modp(p):
    return (lambda c: sum(c) % p == 0)

def simple_mod(w, p):
    s = 0; seen = set()
    for x in w:
        s = (s + x) % p
        if s in seen: return False
        seen.add(s)
    return s == 0

# 1. {1,2,3,14,15,16} in F_17: every element in exactly two atoms, some atoms of size 3
A = [1, 2, 3, 14, 15, 16]; at = atoms_of(A, None, 0, modp(17))
deg = {x: sum(x in a for a in at) for x in A}
print("[1] F17 atoms:", [sorted(a) for a in at], "degrees:", deg)

# 2. F_23 example: only 9 has degree two; high labels sum to 14
A = [1, 2, 3, 6, 9, 14, 18, 19, 20]; at = atoms_of(A, None, 0, modp(23))
deg = {x: sum(x in a for a in at) for x in A}
high = [x for x in A if deg[x] >= 3]
print("[2] F23 zero-sum:", sum(A) % 23 == 0, "degrees:", deg, "high sum mod 23:", sum(high) % 23,
      "identity sum (d-2)x = 0:", sum((deg[x] - 2) * x for x in A) % 23 == 0)

# 3. three-colouring obstruction in F_17
A = [1, 2, 3, 4, 8, 10, 11, 12]; at = atoms_of(A, None, 0, modp(17))
ok_col = any(all(len({col[A.index(x)] for x in a}) == 3 for a in at) for col in itertools.product(range(3), repeat=len(A)))
print("[3] F17 atoms:", sorted(sorted(a) for a in at), "zero-sum:", sum(A) % 17 == 0,
      "some 3-colouring meets every atom in 3 colours:", ok_col, "stated cycle simple:", simple_mod([1, 2, 3, 4, 11, 8, 10, 12], 17))

# 4. F_11 Boolean matrix with determinant 11
rels = [{6, 8, 9, 10}, {6, 7, 9}, {5, 8, 9}, {5, 7, 10}, {5, 6}, {4, 8, 10}, {3, 9, 10}, {3, 8}, {2, 9}, {1, 10}]
M = [[1 if j in r else 0 for j in range(1, 11)] for r in rels]
def det(M):
    M = [[Fraction(x) for x in row] for row in M]; n = len(M); d = Fraction(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None: return 0
        if piv != c: M[c], M[piv] = M[piv], M[c]; d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]; M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return d
print("[4] F11 relations all zero-sum mod 11:", all(sum(r) % 11 == 0 for r in rels), "| det =", det(M))

# 5. F_2^4 three-coset template obstruction
H = {0, 3, 5, 6}; Bs = [{1 ^ h for h in H}, {8 ^ h for h in H}, {9 ^ h for h in H}]
xor = lambda c: __import__('functools').reduce(lambda a, b: a ^ b, c, 0)
def simple_xor(w):
    s = 0; seen = set()
    for x in w:
        s ^= x
        if s in seen: return False
        seen.add(s)
    return s == 0
U = sorted(set().union(*Bs))
atomsB = all(xor(B) == 0 and not any(xor(c) == 0 for r in range(1, 4) for c in itertools.combinations(sorted(B), r)) for B in Bs)
tmpl_ok = False
for order in itertools.permutations(range(3)):
    blocks = [sorted(Bs[i]) for i in order]
    for firsts in itertools.product(*[range(4) for _ in range(3)]):
        bs = [blk[f] for blk, f in zip(blocks, firsts)]
        rests = [[x for x in blk if x != b] for blk, b in zip(blocks, bs)]
        for perms in itertools.product(*[itertools.permutations(r) for r in rests]):
            if simple_xor(bs + [x for pr in perms for x in pr]): tmpl_ok = True; break
        if tmpl_ok: break
    if tmpl_ok: break
any_cycle = False
for perm in itertools.permutations(U[1:]):
    if simple_xor([U[0]] + list(perm)): any_cycle = True; break
print("[5] F2^4: blocks are atoms:", atomsB, "| template works in some order:", tmpl_ok, "| union has a simple cycle:", any_cycle)

# 6. star-crossing seeds and ear expansion (at-most-two-atoms construction)
def interval_union_of_stars(order, stars):
    """True if some proper nonempty cyclic interval equals a union of stars of ONE side."""
    n = len(order)
    for side in stars:  # side: list of edge-sets
        unions = set()
        for r in range(1, len(side)):
            for c in itertools.combinations(side, r):
                u = frozenset().union(*c)
                if 0 < len(u) < n: unions.add(u)
        for i in range(n):
            for L in range(1, n):
                if frozenset(order[(i + t) % n] for t in range(L)) in unions: return True
    return False
def stars_of(edges):  # edges: list of (name, left, right)
    Ls = {}; Rs = {}
    for e, l, r in edges:
        Ls.setdefault(l, set()).add(e); Rs.setdefault(r, set()).add(e)
    return [list(map(frozenset, Ls.values())), list(map(frozenset, Rs.values()))]
res = []
for k in range(3, 9):
    edges = [(f"a{i}", i, i) for i in range(k)] + [(f"b{i}", (i + 1) % k, i) for i in range(k)]
    order = [f"a{i}" for i in range(k)] + [f"b{i}" for i in range(k - 2)] + [f"b{k-1}", f"b{k-2}"]
    res.append((2 * k, not interval_union_of_stars(order, stars_of(edges))))
edges = [("a1", 0, 0), ("a2", 0, 1), ("b1", 1, 0), ("a3", 0, 2), ("b2", 1, 1), ("b3", 1, 2)]   # K_{2,3}
order = ["a1", "a2", "b1", "a3", "b2", "b3"]
res.append(("K23", not interval_union_of_stars(order, stars_of(edges))))
print("[6] seeds valid (no proper interval = union of one side's stars):", res)

rng = random.Random(3); tot = ok = 0
for _ in range(400):
    k = rng.randint(3, 5)
    edges = [(f"a{i}", ("L", i), ("R", i)) for i in range(k)] + [(f"b{i}", ("L", (i + 1) % k), ("R", i)) for i in range(k)]
    order = [f"a{i}" for i in range(k)] + [f"b{i}" for i in range(k - 2)] + [f"b{k-1}", f"b{k-2}"]
    nl = nr = k; cnt = 0
    for _ in range(rng.randint(1, 3)):   # add open ears between existing vertices, keeping bipartite
        verts = [("L", i) for i in range(nl)] + [("R", i) for i in range(nr)]
        u, v = rng.sample(verts, 2)
        # path u -> ... -> v alternating sides, with length parity forced by sides
        length = rng.choice([1, 3, 5]) if u[0] != v[0] else rng.choice([2, 4])
        path = [u]
        for s in range(length - 1):
            side = "R" if path[-1][0] == "L" else "L"
            if side == "L": path.append(("L", nl)); nl += 1
            else: path.append(("R", nr)); nr += 1
        path.append(v)
        new = []
        for x, y in zip(path, path[1:]):
            l, r = (x, y) if x[0] == "L" else (y, x)
            cnt += 1; new.append((f"e{cnt}_{len(edges)}", l, r))
        e0 = rng.choice(order); pos = order.index(e0)
        before = [ne[0] for ne in new[0::2]]; after = [ne[0] for ne in new[1::2]]
        order = order[:pos] + before + [e0] + after + order[pos + 1:]
        edges += new
    edges_named = [(e, l, r) for e, l, r in edges]
    tot += 1; ok += not interval_union_of_stars(order, stars_of(edges_named))
print(f"[6'] cycle seed + 1-3 random open ears (alternate insertion around an anchor edge): property holds {ok}/{tot}")
