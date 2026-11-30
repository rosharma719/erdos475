from itertools import combinations
p = 83
C = {80, 1, 2}
P = [48, 49, 77, 76, 61, 4, 71, 60, 29, 58, 24, 31, 66, 43, 38, 67, 37]
Q = [9, 68, 69, 65, 19, 55, 53, 20, 42, 26, 27, 13, 36, 62, 50, 39, 51]
R = {5, 8, 10, 11}
F = {80, 81, 46}
B = set(P) | set(Q) | R
A = B | C
def vertices(order):
    out = [0]
    for a in order: out.append((out[-1] + a) % p)
    return out
assert len(A) == len(P) + len(Q) + len(R) + len(C)
assert sum(B) % p == sum(C) % p == 0
assert all((-a) % p not in A for a in A)
assert not any({(a + i*d) % p for i in range(3)} == F for a in F for d in range(1, p))
assert sum(R) < p / 2
assert all(sum(S) % p != 0 for j in range(1, len(R) + 1) for S in combinations(R, j))
V = vertices(P); Z = vertices([-a for a in Q])
assert len(V) == len(set(V)) and len(Z) == len(set(Z)) and set(V) & set(Z) == {0}
W = set(V) | set(Z); assert not W & F
u, v = V[-1], Z[-1]; assert (v-u) % p == sum(R) % p
for r in sorted(R):
    assert (u+r) % p in W and (v-r) % p in W
print("p=83: all assertions pass; both ends completely blocked; u,v =",u,v)
print("|W| =",len(W),"; |W ∩ (u+v−W)| =",len(W & {(u+v-w)%p for w in W}))
z3=[S for S in combinations(sorted(A),3) if sum(S)%p==0]
print("zero-sum triples in A:",len(z3),"(C is a minimum atom since A is inverse-free)")
