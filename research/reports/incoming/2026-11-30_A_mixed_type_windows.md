# Incoming report A (2026-11-30): Generalized window-type theorem false at k = 5

Digest of the external report (theorem statements, data and examples as stated; not independently verified unless noted in the main ledger).

## Claims
- General bad-window structure: for a minimum atom of size k and a simple σ of B with m ≥ k+1, a bad (k+1)-window contains a zero-sum k-subset, not obtained by deleting an endpoint. Type t_i ∈ {1..k−1} with Σ_{j=0}^{k} b_{i+j} = b_{i+t_i}; unique. Transition restriction: t_{i+1} ≠ t_i − 1. For k = 3 this forces constant type (four-window theorem); for k ≥ 4 nonconstant cycles (e.g. 1→3→1) are allowed.
- **Counterexample, k = 5, p = 1009:** C = {151,633,195,722,317} (sum 2018 = 2p), σ = (65,173,495,682,673,603,1004,574,164,612) (sum 5045 = 5p); C minimum atom (no zero-sum subsets of size ≤ 4); vertices (0,65,238,733,406,70,673,668,233,397) distinct; every 6-window bad; omission types (4,4,4,1,1,1,1,3,3,4). Caveat stated: |A| = 15, complement decomposes into two atoms (already-handled regime).
- **Stronger counterexample, k = 4, p = 36011:** λ = 14737 (order 13), D = (1,8448,25952,23184,22885), σ = (D, λD, …, λ^{12}D), C = {12587,21111,16864,21460}. |B| = 65, |A| = 69; no zero-sum subsets of size 1–3; 113 zero-sum 4-subsets; every 5-window bad, omission pattern (1,2,2,2,3)^{13}; overlapping complement atoms Z1 = {1,25952,23184,22885}, Z2 = {8448,25952,22885,14737} (share 2). Density 69/36010 ≈ 0.19%, inverse-free. Complement of any minimum atom non-atomic.
- **Periodic switching systems:** transfer matrices M_t (b_{i+k} = −Σ_{j≠t} b_{i+j}), char. poly f_t(x) = Σ_{j=0}^k x^j − x^t; periodic type pattern ⇒ monodromy M = M_{t_{L−1}}⋯M_{t_0}; eigenvector with eigenvalue λ of order q gives block-geometric σ with automatic zero sum. For (1,2,2,2,3): M = [[1,−1,0,1],[−1,1,−1,−2],[2,−1,2,2],[1,0,2,2]], char. poly g(x) = x^4 − 6x^3 + 6x^2 − 6x + 1, M s = 14737 s mod 36011 for s = (1,8448,25952,23184). Primes found via Res(g, Φ_q).
- **Explicit absorption of the p = 53 recurrence cycle:** σ = 36^i mod 53 (ord 13, 36^3 + 36 + 1 ≡ 0); C = {2,3,48}, ordering (2,1,3,48,36,24,…,28) simple, vertices (0,2,3,6,1,37,8,24,17,30,21,15,11,26,36,25). The p = 36011 example also absorbs directly: (12587,1,21111,16864,21460, B[1:]).
- **Coset vertex formula:** for σ = (D, λD, …, λ^{q−1}D), S = ΣD, K = S/(λ−1): v_{jL+r} = −K + λ^j(K+s_r), so V + K = ∪_r (K+s_r)H, H = ⟨λ⟩. Simple iff all K+s_r nonzero in distinct H-cosets; x ∈ V ⇔ (x+K)^q ∈ {(K+s_r)^q}.
- Status table: four-window constant type (k = 3) proved; generalized constant type disproved (k = 5; k = 4 with overlap); switching-recurrence description and coset formula proved; universal absorption for recurrence cycles open; unbounded RWA window at fixed k not established.

## Included verification code (verbatim)
```python
from itertools import combinations
from math import isqrt
p = 36011
lam = 14737
D = (1, 8448, 25952, 23184, 22885)
C = (12587, 21111, 16864, 21460)
types = (1, 2, 2, 2, 3)
assert all(p % d for d in range(2, isqrt(p)+1))
assert pow(lam, 13, p) == 1
assert lam != 1
B = tuple(d * pow(lam, j, p) % p for j in range(13) for d in D)
A = B + C
m = len(B)
assert m == 65
assert len(set(A)) == len(A) == 69
assert 0 not in A
assert sum(B) % p == sum(C) % p == 0
for k in range(1, 4):
    assert all(sum(T) % p != 0 for T in combinations(A, k))
def vertices(order):
    out = [0]
    for b in order:
        out.append((out[-1] + b) % p)
    return out
V = vertices(B)
assert V[-1] == 0
assert len(set(V[:-1])) == m
for i in range(m):
    W = tuple(B[(i+j) % m] for j in range(5))
    omissions = [j for j in range(5) if (sum(W)-W[j]) % p == 0]
    assert omissions == [types[i % 5]]
Z1 = {1, 25952, 23184, 22885}
Z2 = {8448, 25952, 22885, 14737}
assert Z1 <= set(B) and Z2 <= set(B)
assert sum(Z1) % p == sum(Z2) % p == 0
assert len(Z1 & Z2) == 2
order = (C[0], B[0]) + C[1:] + B[1:]
W = vertices(order)
assert W[-1] == 0
assert len(set(W[:-1])) == len(A)
print("All certificates verified.")
```
