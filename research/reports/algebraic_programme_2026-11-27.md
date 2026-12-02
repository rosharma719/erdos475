# The coinvariant / alternation programme for Graham's conjecture — techniques and status (2026-11-27)

**Scope.** This summarizes the algebraic line started after the 2026-11-26 external audit (`external_audit_2026-11-26.md`): replace "construct an ordering" by "show a specific polynomial class is nonzero mod p". Code and data are in `experiments/linear_alternation/` (see its README for exact run logs).

**Status tags used throughout**
- **[run]** reproduced by code run in this repo (independent of the source of the claim where noted)
- **[hand]** argument re-derived or checked by reading, not by machine
- **[rep]** reported by an external session; not reproduced here
- **[open]** unproved

**Bottom line.** No proof of Graham's conjecture and no counterexample. The line reduces the conjecture to a clean nonvanishing statement (below), supplies an exact computational oracle, and gives several strictly stronger certificates for the case where the simplest one fails. For admissible primes (p > rank) every certificate computed so far succeeds, so the new machinery has not yet been needed.

---

## 1. Conventions
A set A ⊆ F_p^× of size n has a valid ordering if the partial sums s_1..s_n are distinct, i.e. every interval of the ordering not starting at position 1 has nonzero sum. All results below use this convention (intervals starting at the first element are exempt).

## 2. Technique 1 — the interval polynomial and its coefficient packet
For m ≥ 3 let F_m(x_1..x_m) = ∏ (x_i+…+x_j) over 1 ≤ i < j ≤ m, (i,j) ≠ (1,m). Then Alt_m(x_r F_m) = c_{m,r} · Δ_m with integers c_{m,r} (degrees match). Let g_m = gcd_r c_{m,r}.

**Theorem A (sufficient certificate) [hand].** If p ∤ g_m, every (m+1)-subset of F_p^× has a valid ordering. Proof: pick a_0 ≠ ΣA, put it first; the rest are distinct so Δ ≠ 0, some c_{m,r} ≢ 0 gives a permutation with F_m ≠ 0; singletons and the full tail are nonzero by choice.

**Linear alternation conjecture (LAC) [open].** For every m ≥ 3 every prime factor of g_m is ≤ m+1. LAC ⇒ Graham for all p and all sizes (no other gap).

**Data.**
- c_{m,r} for m = 3..10: brute force over all m! permutations, exact integers, independent of the C++ source — **[run]**, matches the reported vectors exactly.
- m = 11..14: **[rep]** only (C++/Boost code could not be built here); the reported rows pass internal checks (Σc = 0, reversal symmetry, recomputed gcd) **[run]**.
- g_3..g_14 = 1, 1, 2, 4, 6, 12, 6, 1, 4, 8, 4, 8; all prime factors ≤ m+1.
- Consequence if m ≤ 14 values are right: Graham holds for |A| ≤ 15 at every prime. This is **not new** below Hicks–Ollis–Schmitt (m ≤ 10) and Costa–Pellegrini (m = 11) and has not been checked against the 2026 Costa et al. claim (n ≤ 20), whose certificate mechanism the audit flagged as unsound.

## 3. Technique 2 — coinvariant algebra and Poincaré duality
R_n = Z[x_1..x_n]/(e_1..e_n), top degree N_n = C(n,2), top functional λ_n(f) = Alt(f)/Δ.
- c_{m,r} = λ_m(x_r F_m), so p ∤ g_m ⇔ [F_m] ≠ 0 in R_m ⊗ F_p (Poincaré duality). **[hand]**
- **Cyclic chord polynomial** Q_n = product of all nonadjacent chords of the n-cycle of partial sums; as polynomials Q_n = F_{n−1}(x_1..x_{n−1}) **[hand]**. Q_n is invariant up to sign under cyclic rotation of the labels, and only the socle of R_n is killed by all x_i, so [Q_n] ≠ 0 ⇔ [x_n Q_n] ≠ 0 **[hand]**.
- **CNC [open]:** [Q_n] ≠ 0 in R_n ⊗ F_p for every p > n. CNC ⇒ Graham at size n for any set, zero-sum or not. CNC at rank m+1 is weaker than LAC at rank m.
- **Higher alternation criterion [hand]:** if some homogeneous W with 1 ≤ deg W ≤ m has K_m(W) := Φ_W(−1,1,−1,…) ≢ 0 mod p, Graham holds at size m+1 (a root-counting argument on deletions of a hypothetical counterexample). K_m(x_r) = c_{m,r}; K_m(W) = Alt(W F_m)/Δ at the roots ζ,…,ζ^m of unity.
- **Equivalence with CNC:** λ_{m+1}(t^{m−d} W G_{m+1}) = −K_m(W). **[run]** 18 random cases, m = 3,4,5 (exact integers vs. complex roots of unity); argument by Lagrange interpolation **[hand]**. So "some higher-degree W works" ⇔ [Q_{m+1}] ≠ 0.

## 4. Technique 3 — splitting an edge (exact rank reduction)
Replacing one label u by u−t, t gives a ring map R_{n+1} → R_n[t]/(t(t−u)) (free over R_n on 1, t); every image is A + tB. The "value" A is an interval polynomial of rank n; the "jet" B is a first-order correction. Tested at every insertion cut.
- m=7, p=3 (where g_7 = 6 kills every linear certificate): all values A_j = 0, but cut 4 has a nonzero jet (10 Artin coordinates, coefficient 1 on u₂u₃²u₄²u₅³u₆⁵u₇⁶). **[run]**, using the externally written script. Shows jets can succeed where all linear packets fail. (p = 3 ≤ m+1, so a stress test, not a Graham instance.)
- **Coordinate-intersection theorem [rep, hand-consistent]:** (x)∩(y) = (xy, x^{n−1}) in R_n, with ((x)∩(y))/(xy) ≅ R_{n−2}[−(n−1)]. Dimension count 2(n−1)! − (n−2)! checked. Gives the "canonical residue" ρ ∈ R_{n−2} and T_{n;i,j} = Q_n ∏_{k≠i,j} x_k ≅ Gysin image of ρ.
- **Residual detection (Thm 4) [hand]:** if all linear packets vanish and p > m, a first-order packet B is nonzero iff some λ(x_a(x_b−x_c)B) ≠ 0 with a,b,c unmarked. (Uses uB = 0, zero row sums, zero trace; needs p ∤ (m−1)(m−2).)

## 5. Technique 4 — exact content recurrence
Define contents: g_m (linear), b_m (all-cut first-order matrix), d_m (individual quadratic kernels T_{m;i,j}).

| rank | g | b | d |
|---|---|---|---|
| 4 | 1 | 2 | 1 |
| 5 | 2 | 2 | 1 |
| 6 | 4 | 2 | 2 |
| 7 | 6 | 2 | 2 |
| 8 | 12 | 2 | 2 |

**[run]** ranks 4–8 (exact integer Artin-basis code from the external session, rerun here, ~29 s). The claimed identity d_{m+1} = gcd(g_m, b_m) **[rep proof; not re-derived]** holds in all four testable cases (m = 4..7). Rank 9 (to test d_9 = gcd(12,2) = 2) timed out; **[open]** needs a faster implementation. Unreconciled: ProofAtlas's quoted contents ("1,1,2,2,2,2,2 for ranks 3..9") look shifted by one rank relative to ours.

## 6. Technique 5 — binary (two-marked) partial alternation
Mark two edges a, b at cyclic distance d; alternate Q_n only over the other n−2 labels z, then use e_k(z) = (−1)^k h_k(a,b). The result P_{n,d}(a,b) is a binary form of degree n−3 — below the relation degrees n−1, n of B_n = K[a,b]/(h_{n−1},h_n).

**Theorem B [hand]:** P_{n,d} ≢ 0 mod p for some d ⇒ [Q_n] ≠ 0 in R_n ⊗ F_p ⇒ Graham at size n (p > n).
- Binary content β_n = gcd of all coefficients over d. **[run, independent third implementation]** β_4..β_9 = 1,1,2,2,6,2, and β_n | g_{n−1} because P_{n,d}(1,0) = ±c_{n−1,r} (checked entry by entry, n ≤ 9). So binary certificates strictly strengthen LAC (e.g. n = 9: g_8 = 12 but β_9 = 2, so p = 3 survives).
- Reflection law (symmetric n ≡ 0,3; antisymmetric n ≡ 1,2 mod 4), P_{n,n/2} ≡ 0 for 4 | n, (a+b) | P_{n,1}, (a−b) | P when antisymmetric: **[run]** n ≤ 9.
- Not checked: the Fourier-inversion coefficient formula, the CRT coefficient bound.

## 7. Technique 6 — two-arc Vandermonde decomposition
Splitting the cycle into two arcs between the marked edges gives an exact formula for the partial alternation as a sum over label allocations of exterior minors, with an integral unipotent Pascal translation between arcs. **[rep; unchecked]**. A universal factor a(a+ΣZ) | L_s (smallest minor) is claimed. The step where the argument stalls: other exterior minors have the same degree and can cancel the smallest minor's contribution.

## 8. Known barriers
- **Representation theory alone cannot prove saturation [hand]:** H = Σ_i Δ_5(z_i..z_{i+4}) (10 variables, indices cyclic) is nonzero, harmonic, dihedrally invariant, of the right degree, yet every monomial uses ≤ 4 variables, so every two-coordinate detector vanishes on it. Any proof must use the interval-product structure of Q_n.
- Positivity/Schubert/Hessenberg geometry: factors are not simultaneously dominant; positive characteristic-0 intersection numbers can still vanish mod large p. Rational nonvanishing is not enough — control of prime support (primes ≤ rank only) is the real content.
- Summing the kernels T_{n;i,j} in one ring gives Q_n·e_{n−2} = 0 — a useless aggregate; keep them separate.
- Adjacent-only subdivisions miss the surviving jet (it appeared only at cut 4).

## 9. What is established vs. open (one table)

| Item | Status |
|---|---|
| LAC ⇒ Graham for all p, n (Thm A) | hand |
| Coinvariant reformulation; CNC ⇒ Graham | hand |
| Higher-alternation criterion ⇔ CNC | hand + run (18 cases) |
| c_{m,r}, g_m for m ≤ 10 | run (brute force) |
| g_m, m = 11..14; "|A| ≤ 15 all p" | rep |
| Split ring; m=7 p=3 jet | run |
| Coordinate intersection; content recurrence d_{m+1} = gcd(g_m,b_m) | rep (recurrence run m=4..7) |
| Residual detection | hand |
| Binary certificate; β_n | g_{n−1}; table; symmetries | hand + run (n ≤ 9) |
| Two-arc identity and minors | rep |
| **LAC / CNC / any uniform transfer theorem** | **open** |

## 10. The remaining gap and plan
Precisely: show that for p > m+1, some certificate in the chain  c_{m,r} → jets/quadratic → binary P_{n,d} → full Q_n  is nonzero mod p. The sharpest scalar form (external report): d_m ∈ (g_m, r_m)·Z[1/(m+1)!], where r_m is the residual-difference content.

Suggested next steps, in order:
1. **Close the verification gaps:** build the C++ (needs Boost.Multiprecision) or write a gmpy2 port to confirm m = 11..14; finish rank 9 of the quadratic packets with a faster implementation.
2. **Binary data beyond n = 9 (done to n = 10; no new information).** n = 10 **[run]**: β_10 = 2, constant terms equal ±c_{9,r}, rounding error < 5e-5. n = 11 is beyond float64 reliability (rounding error up to 0.5), but is forced anyway: β_n | g_{n−1} and g_10 = 1, so β_11 = 1. More generally, since g_3..g_14 have only the primes 2 and 3, β_n for n ≤ 15 can only have those primes, so binary certificates cannot show anything new before n = 16. A real LAC test now requires **g_15 and beyond** (the C++ DP: ≈ 10 GB at m = 15, ≈ 40 GB at m = 16; Boost.Multiprecision needed), or exact-arithmetic binary computations at n ≥ 16.
3. **Hunt for the transfer identity** (the two-arc / exterior-minor route): find a triangular filtration under which one minor contributes a unit and the rest lie lower. This is where all analytic attempts have stalled.
4. Keep a falsification track: a prime p > n dividing β_n (and every stronger packet) would give a precise, finite case in which to search for a genuine counterexample or for a still stronger certificate.

## 11. Caveats
- Several results are quoted from external sessions; only those tagged [run] or [hand] were checked here.
- Literature IDs for Oct-2026 papers and the ProofAtlas record were not verified; overlap with ProofAtlas's unpublished working materials is unknown. Novelty is claimed for none of this.
- "No counterexample found" refers to algebraic transfer statements at small ranks; no systematic search for counterexamples to Graham or to LAC was run.

---

# Addendum (2026-11-28): exact rank transfer, the merged-edge algebra, and the rank-6 obstruction

This addendum covers the two rounds after §11. Everything stated as computed was reproduced by code in `experiments/linear_alternation/` (`transfer_checks.py`, `witness_checks.py`, `split_edge_checks.py`, `coverage_check.py`, `smith_check.py`, with `artin.py` and `modrank.py` as support).

## 12. The insertion operator and arbitrary-order Poincaré transfer

**Setup.** On the zero-sum hyperplane write Q_m(u) = Δ(y_0..y_{m−1}) / ∏u_i with y_0 = 0, y_j = u_0+…+u_{j−1}; deg Q_m = D_m = N_m − m. Goal: [Q_m] ≠ 0 in R_m ⊗ F_p for p > m.

**Theorem 1 (edge insertion; proved, checked m = 3..8).** Split the first edge w_0 = h + x_0. Then
Q_{m+1}(h,x) = ± W_m(x)(h+x_0) Q_m(h+x_0, x_1, …, x_{m−1}), W_m(x) = ∏_{j=2}^{m−1}(x_0+…+x_{j−1}).
Write T_m(q) = W_m(x)(h+x_0)q(h+x_0,x_1,…); then Q_{m+1} = T_m(Q_m). The proof is a cancellation of the two edge factors against the new vertex's chords (y_0 = 0, y_1 = w_0).

**Theorem 2 (divided-difference descent; proved).** The operator (F − s_{h,x_0}F)/(h − x_0) commutes with symmetric polynomials, hence descends to the coinvariant algebra. Setting h = 0 gives [T_m(q)] = 0 ⇒ [q(H_1 − H_0)] = 0 in R_m, with H_0 = ∏_{j=2}^{m−1}(y_0 − y_j), H_1 = ∏_{j=2}^{m−1}(y_1 − y_j). This has no conormal error (ordinary derivatives do not preserve the ideal; divided differences do).

**Theorem 3 (centered presentation; proved, checked m = 3..6).** With u_i = x_i + h/m, p_k(u) = c_{m,k} h^k, c_{m,k} = ((m+1) − (m+1)^k)/m^k, and R_{m+1} ≅ K[u,h]/(h^{m+1}, p_k(u) − c_{m,k}h^k, 1 ≤ k ≤ m) in characteristic 0 or > m+1. In particular e_2(u) = ((m+1)/(2m)) h², so the second-order quotient is a genuine deformation of R_m, not R_m[h]/(h³).

**Theorem 4 (Poincaré rank transfer; proved, checked m = 3, 4, every r).** For G homogeneous of degree N_m + r in x_0..x_{m−1} and 0 ≤ r ≤ m,
λ_{m+1}(h^{m−r}G) = (−1)^r ((m−r)!/m!) · λ_m(E_r G), E_r = e_r(∂_{x_0},…,∂_{x_{m−1}}).
(From Δ_{m+1}(z,h) = Δ_m(z) Σ_r (−1)^r e_r(z) h^{m−r}.) Taking the h-expansion of T_m(q) (coefficient of h^j is (W_m/j!) ∂_{x_0}^j(x_0 q)) gives an exact finite formula for every packet λ_{m+1}(h^{m+1−k} g T_m(q)), and by Poincaré duality [T_m(q)] = 0 iff all of them vanish. So the transfer problem is exactly a family of lower-rank functionals.

**Boundary lemma (proved).** Polynomials P, Q ∈ K[x]/(e_1) that agree on every coordinate hyperplane x_i = 0 have ∏x_i | P − Q, hence [P] = [Q] in R_m (m ≥ 3). The Vandermonde class is therefore determined by its exact boundary polynomials, each of which is recursively Q_{m−1}·f′(y_d).

### Witnesses (computed)
- **Rank 5:** q = Σ x_i(x_{i+1}²x_{i+2}² + x_{i−1}²x_{i−2}²) defeats value-only faithfulness, and the divided-difference packet detects it: λ_5(x_1² q (H_1 − H_0)) = −2.
- **Rank 6 (in characteristic 0 and mod 13):** a degree-9 signed dihedral combination of 22 orbit sums (rotation and the reversal i ↦ m−1−i each act by −1) has all zero-edge insertion packets zero (6 of 6), all degree-2 divided-difference packets zero (21 of 21), yet λ_6(x_0x_1^5 q) = −198 ≠ 0. Its second-order packet detects it: λ_7(h^4 x_0² x_1 T_6(q)) = −7646. Consequence: no transfer theorem based only on dihedral symmetry plus low-order packets can hold. (Convention settled — see §15: this is the true symmetry of Q_6. A polynomial built with the reflection i ↦ m−i carrying the same signs is not Q-equivariant, which is why it gave different numbers.)
- Over F_1009, the residual binary directions missed by value / first / second-jet packets are, per the report, 1/0/0 (rank 5), 4/4/0 (rank 6), 9/9/9 (rank 7); this table was not reproduced.

## 13. The merged-edge algebra (exact quadratic presentation)

Let u = h + x_0, v = h x_0, H_0 = 1, H_1 = u, H_j = uH_{j−1} − vH_{j−2} (complete homogeneous polynomials in the two split variables), and A_m = K[u,v]/(H_m, H_{m+1}).

**Theorem 5 (presentation; proved, relations checked m = 3..7).** R_{m+1} ≅ B_m[h]/(h² − uh + v) with B_m = A_m[z_1..z_{m−1}]/(e_j(z) − (−1)^j H_j(u,v), 1 ≤ j ≤ m−1). B_m is free over A_m of rank (m−1)!; the extension is free of rank 2; B_m/(v) = R_m. No jet truncation is needed: every order of the deformation is retained.

**Theorem 6 (exact annihilator of the merged edge; proved, checked through the top degree for m = 3..8 by modular linear algebra).** In A_m (hence in B_m and in the quadratic extension), Ann(u) = (K_m), K_m = H_m/u for m odd and H_{m+1}/u for m even. (Proof: H_{m+1}(0,v) = (−v)^{(m+1)/2} ≠ 0 for m odd, symmetric in the other parity.)

**Parity consequence.** K_m(u,0) = u^m = 0 in R_m for m even, and u^{m−1} ≠ 0 for m odd. So specialising v = 0, the annihilator disappears in even lower rank and leaves exactly (u^{m−1}) in odd lower rank. A uniform cancellation argument that ignores rank parity cannot work.

**Theorem 7 (two-equation transfer; proved).** Reduce the insertion factor W(h) = ∏_{j=2}^{m−1}(y_j − h) modulo h² = uh − v as A + Bh, with A_1 = 1, B_1 = 0 and
A_j = y_j A_{j−1} + v B_{j−1},  B_j = (y_j − u)B_{j−1} − A_{j−1}.
Then T_m(q) = 0 iff qA = qB = 0 in B_m/(K_m). At v = 0: A_0 = ∏_{j=2}^{m−1} y_j (degree m−2) and B_0 = [∏(y_j − u) − ∏ y_j]/u (degree m−3), division exact.
- **Even m:** T_m(q) = 0 ⇒ qA_0 = qB_0 = 0 in R_m (pairing with R², R³).
- **Odd m:** T_m(q) = 0 ⇒ qA_0, qB_0 ∈ (u^{m−1}), hence uqA_0 = uqB_0 = 0 (pairing with R¹, R²).

### Coverage of the lower-rank detector (computed, F_1000003)
Packet = Π(A_0R² + B_0R³) (even) or Π(uA_0R¹ + uB_0R²) (odd); Π = projection onto the dihedral character pairing nontrivially with Q_m (computed: χ_Q(rot) = χ_Q(rev) = (−1)^{m−1}).

| lower rank | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|
| packet dim / full projected test space | 1/1 | 2/2 | 9/9 | 9/29 | 47/87 |

**Integral saturation (computed):** packet lattice vs full projected lattice has relative index 1 (rank 4), 2 (rank 5), 108 = 2²·3³ (rank 6); rank-6 Smith invariants 1,1,1,1,2,2,2,2,108 versus 1,1,1,1,1,2,2,2,2. So through lower rank 6 the packet spans the full test space after inverting 2 and 3, i.e. the descent holds for every polynomial of the right degree and symmetry in every characteristic greater than the rank. Ranks 7 and 8 are not covered by these packets alone.

### Rank-5 unrestricted-descent counterexample (verified)
In lower rank 5 take q = w_1(w_0^4 + 4w_0²e_2(w) + 3e_2(w)²). After splitting, q = w_1K_5 with K_5 = u⁴ − 4u²v + 3v², so uq = w_1H_5 = 0 and T_5(q) = 0 in R_6, while q = w_0^4 w_1 ≠ 0 in R_5 (three nonzero Artin terms). So unrestricted fixed-cut faithfulness fails even with every jet order retained. q lacks the dihedral symmetry, so this does not touch the Vandermonde kernel or the symmetric transfer.

### Chord factors beyond the merged edge (stated; not independently checked)
For a block S of k consecutive edges, L_S is the first Chern class in the Grassmannian algebra G_{k,n}, and multiplication by it is the raising derivation on Λ^k V_n; the surviving annihilator under restriction to a zero root is {b ∈ ker E : e_1 ∧ b ∈ im E}. This generalises Theorem 6 (k = 2), but for larger k the surviving annihilators are more complicated than the parity obstruction.

### Common deformation across all cuts (stated; not independently checked)
Splitting at any edge d gives (t² − ut + v)∏(t − w_i) = (t − u)t^{m+1}, so e_k(w) = (−1)^{k+1} v H_{k−2}(w_d, v) and v = −e_2(w) is the same parameter for every cut; for a polynomial q the relation error at cut d takes the form q_d = q_0 + vE(w_d, v, w) with E common to all cuts.

## 14. Updated blockers and targets
- **The remaining theorem:** show [T_m(Q_m)] = 0 ⇒ [Q_m] = 0 for all m, uniformly over Z[1/(m+1)!]. Equivalent forms: Q_mA = Q_mB = 0 in B_m/(K_m) ⇒ Q_m = 0, using the shared parameter v across all m cuts.
- **What cannot work:** (i) any argument using only dihedral symmetry plus values, first jets and adjacent divided differences (rank-6 witness); (ii) unrestricted fixed-cut faithfulness (rank-5 counterexample); (iii) any parity-blind cancellation (Theorem 6); (iv) the packets A_0, B_0 alone beyond lower rank 6 (coverage 9/29 at rank 7, 47/87 at rank 8).
- **Open mechanism:** a denominator-free interpolation in the cut variable that combines the all-cut equations, using the recursive boundary structure of Q_m (the boundary lemma) that the counterexamples lack. The differences between cut parameters are zero divisors, so ordinary Lagrange interpolation is not available; exterior-power or divided-difference substitutes are the natural candidates.
- **Computation still missing:** the F_1009 binary-direction table; first-order normal packets of the rank-6 witness; the chord-factor and common-deformation statements; rank-9 quadratic packets (d_9); g_15 and beyond.

---

## 15. Reflection convention, deformation annihilators and simultaneous interpolation (2026-11-28)

**Reflection convention (computed, m = 4..8).** For zero-sum edge vectors, Q_m(w) transforms under the dihedral group by
- rotation i ↦ i+r: sign (−1)^{r(m−1)};
- reflection i ↦ c−i: sign (−1)^{c(m−1)}.

So reversing the edge sequence (c = m−1) acts by (−1)^{m−1}, as does a rotation by one step, while the reflection i ↦ −i (c = 0) acts trivially. The rank-6 witness built with the reflection i ↦ r−1−i carrying sign (−1)^{r+1} is equivariant under this character for all 12 group elements; the variant built with i ↦ r−i and the same signs fails on all six reflections, i.e. it is not a Q-equivariant polynomial. Hence the witness values −198 and −7646 are the ones for the Vandermonde symmetry type.

**Theorem 8 (annihilators of the deformation parameter; proved, checked m = 3..8).** In A_m = K[u,v]/(H_m,H_{m+1}) (and by freeness in B_m and in the quadratic extension), Ann(v) = (H_{m−1}) and Ann(H_{m−1}) = (v). Multiplication by H_{m−1} therefore embeds R_m = B_m/(v) into B_m with a degree shift: an exact upward Poincaré-type map.

**Theorem 9 (deformation filtration; proved, layers checked m = 3..8).** v^b H_{m−b} = 0 for 0 ≤ b ≤ m and v^m = 0; the standard monomials are u^a v^b with a + b ≤ m−1 (m(m+1)/2 of them), the b-th layer of A_m has dimension m−b, and in B_m the b-th layer is ≅ R_m/(u^{m−b}) shifted by 2b.

**Theorem 10 (simultaneous trace interpolation; checked m = 3, 4, 5, every r).** Let E_r : R_m[t]_{<r} → ⊕_d R_m/(w_d^r), F ↦ (F(w_d) mod w_d^r)_d. Writing b = m−r, a tuple (f_d) lies in the image iff Σ_d w_d^{b+k} f_d = 0 for k = 0..r−1, and dim im E_r = r·m!/2 (computed: 3, 6 at m = 3; 12, 24, 36 at m = 4; 60, 120, 180, 240 at m = 5). The image is a maximal isotropic subspace for ⟨f,g⟩ = Σ_d λ(w_d^b f_d g_d) (power sums vanish in R_m); the proof of equality uses the base case rank E_1 = m!/2 via the Cohen–Macaulay squarefree quotient and induction on r. The statement is thus a denominator-free substitute for Lagrange interpolation across the cut variables. (The proof was not re-derived here; the dimension formula was checked directly.) A realisation statement — every compatible tuple at deformation order b comes from a common polynomial correction in (e_2..e_m)^b — is stated but not checked, and lower layers can interact with higher ones.

**Simultaneous saturation (computed).** Let V_m be the space of χ_Q-equivariant polynomials of degree D_m, spanned by signed dihedral orbit sums; let T_m be the (representative-level) transfer polynomial and L_m the class in R_m. Saturation means ker T_m ⊆ ker L_m, i.e. rank T = rank (T, L). Over F_1000003:

| rank m | D_m | orbit sums | rank T | rank L | joint rank | saturation |
|---|---|---|---|---|---|---|
| 4 | 2 | 2 | 1 | 1 | 1 | holds |
| 5 | 5 | 16 | 6 | 2 | 6 | holds |
| 6 | 9 | 185 | 54 | 9 | 54 | holds |

Rank 7 (2,829 orbit sums; reported rank 452 = 452 over F_11, F_13, F_1009, with the earlier boundary packet missing 20, the independent-lift deformation 19, and the full simultaneous deformation 0 of the 29 target directions) is not reproduced in this table; see the README for the status of the rank-7 run.

**Degree sensitivity (computed).** Rank 4, q = 5·O_{(0,1,2,3)} + O_{(0,0,1,5)} with O the orbit sums for the permutation-sign character: q = 40 z_1 z_2² z_3³ ≠ 0 in R_4 but T_4(q) = 0 in R_5 (and, by rotation covariance, at every cut). So saturation cannot be proved at the socle degree and descended by duality; the deficiency D_m must enter. (With the χ_Q character the same exponents give q = 0 in R_4, so no counterexample; the sign character is the relevant one at socle degree because λ transforms by the sign.)

**Status.** Simultaneous interpolation (Thm 10) is proved in all ranks per the report and dimension-checked here; simultaneous saturation at degree D_m is verified at ranks 4–6 and is the remaining open theorem in general. The next analytical problem is the interaction of the maximal-isotropic interpolation spaces with the multiplication ideals generated by the insertion factors.

---

## 16. The universal marked-root algebra and global compatibility (2026-11-28)

**The point.** The layer-by-layer trace interpolation (Thm 10) is valid but incomplete: the full deformation has additional compatible directions created by cancellations between layers. The report packages the entire simultaneous system in one algebra.

**Definition.** Let Z(T) = Σ_{j=0}^{m−1} H_j(u,v) T^{m−1−j} and P(T) = (T−u)Z(T). The marked-root algebra is
C_m = A_m[w_0..w_{m−1}] / (∏(T−w_i) = P(T)),
i.e. A_m[w] modulo e_k(w) = (−1)^{k+1} v H_{k−2}(u,v) for 1 ≤ k ≤ m (with H_m = H_{m+1} = 0 in A_m). Setting w_d = u recovers the cut-d merged-edge algebra B_{m,d} = C_m/(w_d − u).

**Computed (graded linear algebra over F_1000003).**
- dim C_m = (m(m+1)/2)·m!: 36 (m = 3), 240 (m = 4); Hilbert series symmetric with socle degree N_m + 2m − 2 (7, 12). Graded dimensions: m = 3: 1,3,6,8,8,6,3,1; m = 4: 1,4,10,19,29,37,40,37,29,19,10,4,1.
- With a_d = w_d − u, η_d = ∏_{i≠d}(u − w_i) and g = Z(u) = Σ_j H_j u^{m−1−j}: a_dη_d = 0, η_dη_e = 0 (d ≠ e), η_d² = gη_d, Σ_d η_d = g. Verified for m = 3 and m = 4.
- m = 3: Ann(a_d) = (η_d) and Ann(η_d) = (a_d) (Thm 1 of the report); (e_2,…,e_m)C = vC and C/(v) has dimension m·m! = 18 (the report's "ρ(I) = vC" and C/(v) ≅ R_m[u]/(u^m)); rank Φ = 27 = (m!/2)(dim A_m + dim gA_m) = 3·(6+3); dim v·im Φ = 12 = (m!/2)(dim vA_m + dim vgA_m) = 3·(3+1). The "separate-layer" count (m!/2)·dim vA_m is 9, so exactly 3 = (m!/2)·dim vgA_m extra compatible directions come from inter-layer cancellation, as the report predicts.
- m = 4: dimension, socle degree and the η-identities verified; the annihilator and (e_2..e_m)C = vC checks were still running when this was written (log: `experiments/linear_alternation/marked_root_m4_out.txt`).
- In A_m, u^k H_{m−1} = v^k H_{m−1−k} for 0 ≤ k < m, in particular u^{m−1}H_{m−1} = v^{m−1} (used for the sufficient identity below): verified m = 3..8.

**Statements from the report (proofs not re-derived here).**
- (Thm 1) Ann(a_d) = (η_d), Ann(η_d) = (a_d) in C_m; the adjoint of Φ : C → ⊕B_{m,d}, F ↦ (F|_{w_d=u}), is Ψ(f) = Σ η_d f_d; ΨΦ = ΦΨ = g.
- (Thm 2) Over the universal parameter ring Φ and Ψ are simultaneously diagonalisable as diag(I, gI) and diag(gI, I) in free bases (the cokernel of Ψ is the Cohen–Macaulay squarefree skeleton ring of rank m!/2); the normal form survives specialisation to the coinvariant setting.
- (Thm 3) Global trace interpolation: f ∈ im Φ iff Σ η_d f_d ∈ gC_m; with deformation order, f ∈ v^b im Φ iff f ∈ v^b⊕B_{m,d} and Σ η_d f_d ∈ v^b g C_m.
- (Thm 4) ρ(I) = vC_m (I = (e_2..e_m)) and C_m/(v) ≅ R_m[u]/(u^m); the compatible polynomial lifts of a lower-rank class q_0 are exactly q_0 + vF, F ∈ C_m.
- (Dimension formula) dim vM = (m!/2)(dim vA_m + dim vgA_m) for M = im Φ; the independent-layer count omits (m!/2)·dim vgA_m directions. Reported dimensions in the target degree and dihedral component (separate / extra / full): rank 5: 4/0/4; rank 6: 44/6/50; rank 7: 374/102/476; rank 8: 3,099/1,087/4,186; rank 9: 24,031/8,879/32,910 (the extra share rises from 12% to 27%). Not reproduced here — the unprojected m = 3 identity above is the only direct check.
- (Thm 5) Global weighted kernel: T_d(q) = 0 for all d iff ρ(q) ∈ Ann_{C_m}(J_W), J_W = Σ_d η_d(uα_d, uβ_d)C_m, where W_d(h) = α_d + β_d h mod h² − uh + v.
- (Thm 6) Duality: simultaneous saturation at degree D_m is equivalent to the weighted detector F_m = {u^{m−1}(F mod v) : H_{m−1}F ∈ J_W} filling R_m^m (or its χ·sgn component); the relevant dual degree is s_C − D_m = 3m − 2, linear in m.
- Sufficient target: v^{m−1}(R_m^m)^{χ·sgn} ⊆ J_W (using u^{m−1}H_{m−1} = v^{m−1}, verified above).

**Rank-7 saturation status.** The rank-7 run launched earlier (`saturation_check.py 7 7`) was terminated before producing a result, so rank 7 is not reproduced here; saturation is verified at ranks 4, 5, 6 only. The report states it reran rank 7 over F_11, F_13, F_1009 and found rank T_7 = rank (T_7, L_7) = 452.

**Status.** Global compatibility is solved in the report's formulation (Thms 1–4 above); weighted noncancellation (J_W-containment) is open. The structure to exploit: η_dη_e = 0, η_d² = gη_d, Ση_d = g.

---

## 17. Weighted noncancellation as a relative problem; the monomial model; a characteristic-11 obstruction (2026-11-28)

**Reformulation (stated in the report; standard algebra).** Let M_m = C_m/J_W, a graded module over the parabolic algebra A_m = K[u,v]/(H_m,H_{m+1}) (the cohomology of Gr(2,m+1), socle generator s_A = v^{m−1}, socle degree m−1 in the weighted grading). A finite module M over a local Artinian Gorenstein (self-injective) algebra satisfies sM ≠ 0 iff M has a free direct summand; in the graded case dim (sM)_{d+deg s} counts graded free summands generated in degree d. Hence the sufficient containment v^{m−1}(R_m^m)^{χ·sgn} ⊆ J_W is equivalent to: **M_m^{χ·sgn} has no graded free A_m-summand generated in degree m.** (Not all weighted generators need act injectively and M_m need not vanish; only the full parabolic deformation must fail to survive in one graded component.)

**Monomial-weight model (checked).** Replace the insertion weight W_d(h) by h^{m−2}: T_d^{model}(q) = (h+x)h^{m−2}q. Then T_d^{model}(q) = 0 for all d implies q = 0 in R_m for every homogeneous q of degree < N_m, with no symmetry assumption. Proof (short; read): multiply by h² and use h^{m+1} = 0, so h^m x q = 0; since Ann(h^m) = (h) in the upper ring (free over K[h]/(h^{m+1})), x q ∈ (h), i.e. w_d q = 0 in R_m for every cut; q lies in the socle, which sits in degree N_m. **Computed:** at m = 3, 4, 5, for every degree k < N_m, the transfer map on all monomials of degree k has the same rank as the joint map (transfer, class in R_m), so the kernel of the all-cut transfer is contained in the ideal (e_1..e_m); all cases hold (e.g. m = 5: transfer ranks 1, 4, 10, 20, 35, 55, 73, 81, 71, 46 in degrees 0..9). The actual weight has the same top coefficient, but monicity alone cannot be used: W̃(h) = h^{m−4}(h² − uh + v) is monic of the right degree yet vanishes identically in the split algebra. Extracting the leading coefficient of the true insertion weight with legitimate operations is exactly the missing step.

**Trace polynomial identity (proved, verified symbolically for m = 2..12).** With g(u,v) = Σ_j H_j u^{m−1−j}: **v·g = u^{m+1} − H_{m+1}**, hence v g = u^{m+1} in A_m (telescoping via vH_j = uH_{j+1} − H_{j+2}). So multiplication by g is tied to powers of the hyperplane class.

**Characteristic-11 obstruction (computed).** At m = 7, g = 7u⁶ − 15u⁴v + 10u²v² − v³. Multiplication by g from (A_7)_3 (basis u³, uv) to (A_7)_9 (basis u³v³, uv⁴) has matrix [[165, −198], [48, −54]] (images of u³, uv as rows), determinant 594 = 2·3³·11 and Smith form diag(3, 198). So this map loses rank mod 11 although 11 > m+1 = 8: some constituent maps have torsion at primes outside the localisation Z[1/(m+1)!]. The report finds that saturation nevertheless survives in characteristic 11 at rank 7 (marked transfer rank 562 in characteristic 11 versus 612 in characteristics 13, 101, 1009, joint ranks equal) — not reproduced here. A proof therefore has to establish that the relative saturation survives rank changes, not that all constituent maps keep their rational ranks.

**Vertex-polynomial identity (proved, read).** With f(t) = ∏_j (t − y_j): f(y_d + h) = (−1)^{m−1} v W_d(h), because h(h−u) = −v. Multiplying the transfer by v therefore removes the cut-dependent endpoint factors but loses information: reported rank-7 tests over F_1009 give 29/29 target directions for the original transfers, 9/29 for the v-multiplied ordinary transfer and 0/29 for the v-multiplied marked transfer (not reproduced here). The divided endpoint factors must be kept.

**Adjacent-cut identity.** With W̃_d(t) = ∏_{j ∉ {d,d+1}}(t − y_j): (t − y_d) W̃_d(t) = (t − y_{d+2}) W̃_{d+1}(t) (both are the product over all vertices except y_{d+1}). Trivially true; it provides a division-free way to exchange factors between adjacent cuts and is proposed as the main source of new weighted identities. It has not yet been combined with the global compatibility and Gysin maps.

**Marked-root saturation (stronger conjecture).** Allowing independent marked-root inputs F(u,v,w) = u^k O_a(w) (0 ≤ k ≤ m−1), the report finds marked transfer rank = joint rank at ranks 4–6 (characteristics 11, 101) and 7 (characteristics 11, 13, 101, 1009), ranks 2/10/83/562-or-612 etc. This is **not reproduced here**: it needs a normal form for C_m beyond m = 4, which was not built.

**Updated hierarchy of targets.** Actual Vandermonde descent (weakest sufficient, open) ⇐ universal dihedral simultaneous saturation (verified ranks 4–6 here) ⇐ highest-layer containment v^{m−1}R^m ⊆ J_W (reported through rank 7) ⇔ no degree-m free A_m-summand in M_m^{χ·sgn}. Degree-independent saturation is false (rank-4 counterexample, §15).

**Open.** (A) a relative Lefschetz / free-summand argument for M_m^{χ·sgn}; (B) recover the monomial model inside the actual transfer, using the adjacent-cut identity with the global compatibility maps. Literature context (Maeno–Numata–Wachi strong Lefschetz elements of type A, which require pairwise-distinct coefficients and so exclude the 0/1 interval forms; Thorup's splitting algebras; Pham–Sauermann for large primes) is quoted from the report and was not checked.

---

## 18. Coefficient extraction fails below the socle; Catalan structure of the trace operator; cofactor identities; boundary-packet contents (2026-11-28)

**Adjacent-cut identities (trivial algebra, read).** With P_d(t) = ∏_{j≠d}(t − y_j) and W̃_d(t) = ∏_{j∉{d,d+1}}(t − y_j): w_d W̃_d(t) = P_{d+1}(t) − P_d(t), hence Σ_d w_d W̃_d = 0 and Σ_{d=i}^{j−1} w_d W̃_d(t) = (y_j − y_i)∏_{k∉{i,j}}(t − y_k). These cannot simply be carried into the cut quotients because the cuts evaluate t at y_d + h with different quadratic relations.

**Degree-independent extraction is false below the socle (computed).** At rank 5, with the trivial dihedral character (χ_Q = +1 for odd m), take q = Σ c_a O_a over the 12 orbit sums of degree 8 listed in the report (exponents 00017, 00026, 00035, 00044, 00116, 00125, 00134, 00143, 00152, 00161, 00224, 00233, with coefficients −410, −1605, −3640, −5110, −639, −1470, −3290, −3640, −1204, −933, 560, 280). Exact reduction: **T_d(q) = 0 for every cut** (cut 0 computed; the others follow by rotation covariance), while in R_5
q = −980 (w_2w_3³w_4⁴ − w_2²w_3³w_4³ + w_1w_3³w_4⁴ + 2w_1w_2w_3²w_4⁴ + w_1w_2²w_3w_4⁴ + w_1w_2²w_3²w_4³) ≠ 0
(reproduced term by term). Since the degree is below the socle (8 < 10), the monomial-model theorem (§17) forces the model transfers not all to vanish, so actual-weight vanishing does not imply monomial-weight vanishing even with the right symmetry.

**Saturation by degree (computed, ordinary simultaneous saturation; missing directions = rank(T,L) − rank T on χ_Q-equivariant polynomials):**

| degree | D_m | D_m+1 | D_m+2 | D_m+3 | D_m+4 | D_m+5 |
|---|---|---|---|---|---|---|
| rank 5 (D=5) | 0 | 0 | 0 | 1 | 0 | 1 |
| rank 6 (D=9) | 0 | 0 | 0 | 2 | 2 | 0 |

So saturation holds in the target degree and slightly above it at ranks 5 and 6, but it is not a consequence of a degree-independent cancellation theorem: the deficiency D_m (or the structure of Q_m) must be used.

**Rank 8 (reported, not reproduced).** A Schubert/Monk-formula verifier reportedly shows that at rank 8 (D_8 = 20, characteristics 11 and 101) ordinary simultaneous saturation fails — 27 of 87 lower-rank directions undetected (ranks of T_8 and (T_8, L_8): 2650/2677 over F_11, 2652/2679 over F_101) — and the stronger marked-root saturation fails with all 87 undetected, with an explicit degree-20 dihedral witness (2,390 compressed terms; lower normal form has 1,289 terms including 7·w_4²w_5⁵w_6⁶w_7⁷ mod 11). The bundle was not attached and my Artin-basis code cannot reach R_9 in degree ~26, so this is unconfirmed here. If correct, simultaneous saturation (the strategy of §15–17) is dead as a route and any proof must use properties specific to Q_m.

**Catalan structure of the trace operator (computed).** For g_m = Σ_j H_j u^{m−1−j} in A_m = K[u,v]/(H_m,H_{m+1}) with λ(v^{m−1}) = 1:
- λ(g_m u^{m−1−2k} v^k) = Catalan(m−k): verified for m = 3..9, all admissible k (exact rationals).
- Multiplication by g_m, (A_m)_d → (A_m)_{d+m−1}, is the matrix (C_{m−i−j}); with a = ⌊d/2⌋+1, b = ⌊(m−1−d)/2⌋+1 its rank is min(a,b) in characteristic 0 and min(a, b, max(0, a+b−1−m+(p−1)/2)) in characteristic p > m+1 (Catalan C_k ≡ 0 mod p iff k ≥ (p+1)/2, plus the shifted Catalan Hankel determinant). **Verified on 819 (m,p,d) cases** (m = 3..14, p ∈ {11,…,37} with p > m+1, and characteristic ≈ 0): 0 mismatches. This explains the rank loss mod 11 at m = 7, d = 3 (rank 1 of 2): the previous round's integral Smith data.

**Vandermonde cofactor identities (computed, exact rationals, m = 3..7).** For upper vertices Y_0..Y_{n−1} (n = m+1), edges x_i = Y_{i+1} − Y_i (cyclic) and q_i the lower kernel after deleting vertex i (lower cycle listed in index order):
Σ_i (−1)^i Y_i^k q_i (1/x_{i−1} + 1/x_i) = 0 for 0 ≤ k < m, and = (−1)^m Q_{m+1} for k = m.
(This is the report's 𝒟_k with the signs written out; it follows from cofactor expansion of the Vandermonde determinant, divided by the product of upper edges, and the identity ∏(lower edges)/∏(upper edges) = (x_{i−1}+x_i)/(x_{i−1}x_i).) The report adds that these identities force q = c·Q_m among polynomials of the right symmetry (the Vandermonde matrix has a one-dimensional nullspace); not reproduced.

**Boundary-packet nonvanishing for the actual kernel (computed).** For even m, Q_{m+1} = 0 ⇒ Q_m A_0 = 0 in R_m (§13, Thm 7 and its corollary), A_0 = ∏_{j=2}^{m−1} y_j. Using the alternation functional with Q_m = F_{m−1}, the content c_m = gcd_g λ_m(Q_m A_0 g) over degree-2 monomials g is
m = 4: 1; m = 6: 2; m = 8: 6; m = 10: 1 (all pairings nonzero: 10/10, 21/21, 36/36, 55/55).
So Q_8A_0 ≠ 0 in R_8 ⊗ F_p for every prime p > 3 (in particular p = 11, as reported), and by the boundary descent Q_9 ≠ 0 mod p for all p > 9; similarly Q_{11} ≠ 0 for every p > 11 (all p). These are consistent with, but do not extend, the |A| ≤ 15 coverage. A larger check needs an exterior-algebra dynamic programme for this packet (m = 12 already needs 12! ≈ 4.8·10⁸ permutations; the first useful rank is m = 16).

**Revised assessment.** (i) Degree-independent coefficient extraction: disproved (rank 5, degree 8). (ii) Universal degree-specific simultaneous saturation: reported disproved at rank 8; verified here only through ranks 4–6. (iii) The actual kernel is not obstructed: the boundary packet is nonzero through m = 10 at every prime, and the cofactor identities give constraints unavailable to arbitrary lifts. Next attempts should target the actual Vandermonde boundary packets (A_0 and the corresponding quadratic/cubic packets) and use the cofactor identities, rather than universal faithfulness of the transfer.

---

## 19. The "boundary-content conjecture" is LAC (2026-11-28)

A later report proposes the narrower target B_m = Q_m ∏_{j=1}^{m−1} y_j = Q_{m+1}|_{h=0} (degree N_m − 1, one below the socle), with boundary coefficients c_{m,j} = λ_m(w_j B_m) and content δ_m = gcd_j c_{m,j}, and conjectures that δ_m ≠ 0 has no prime divisor > m+1 (so B_m ≠ 0 ⇒ Q_{m+1} ≠ 0 ⇒ Graham at size m+1).

**Identification (computed, m = 4..9; also immediate algebraically).** In R_m, B_m = ± F_m, the interval polynomial of §2: Q_m = F_{m−1}(w_1..w_{m−1}); F_m = F_{m−1}·y_{m−1}·∏_{i=2}^{m−1}(w_i+…+w_m), and in R_m (zero total sum) each w_i+…+w_m = −y_{i−1}. Direct alternation computation of λ_m(w_j B_m) and λ_m(w_j F_m) over all m! permutations gives identical vectors for even m and exactly negated vectors for odd m (e.g. m = 7: (966, 1662, 1338, 0, −1338, −1662, −966) vs the negative of §2's), with contents 1, 2, 4, 6, 12, 6 for m = 4..9, sum zero and reversal law c_{m+1−j} = (−1)^{N_m}c_j. Hence δ_m = g_m and the table of boundary contents (ranks 3..14: 1, 1, 2, 4, 6, 12, 6, 1, 4, 8, 4, 8) is the g_m table of §2 (ranks 11–14 still rely on the external C++ run). **The new conjecture is LAC in different notation; its numerical support is the same data, not independent evidence, and it does not extend the verified range.**

**What the report adds (the notation, not new coverage).**
- Confluent Vandermonde form: B_m = det(y_i^{j+1})_{1≤i,j≤m−1} / ∏w_i, since det(y_i^{j+1}) = ∏y_i² · Δ(y_1..y_{m−1}) and Δ(y_0 = 0, y_1, …) = ∏y_i · Δ(y_1..): verified algebraically (equals Q_m∏y_j).
- A signed-prefix exterior recursion P(S) = Σ_{i∈S} ± P(S∖{i}) ∧ v(s(S)) with v(t) = Σ_{r=2}^m t^r e_r: this is the same subset dynamic programme as §2.1 (state count about C(2m−1, m−1) ≈ 4^m).
- A normalised version G(S) = P(S)/(Δ(S)∏a_i), integral and symmetric, with a "symmetric remainder recursion" G_k(E) = t^{k−1}(A_k(t) mod F_k(t)), and a partial-flag divided-symmetrisation formula for c_{m,j} (cross-block Vandermonde denominators of block sizes (j−1, 1, m−j)). These are stated with proof sketches; not checked here.
- Remark: an individual coefficient cannot suffice (c_{7,1} = −966 = −2·3·7·23, but the vector has content 6).

**Status.** The open problem is unchanged: prove LAC (p > m+1 ⇒ p ∤ g_m). The new integral recursion for G_k is a possible route to a relation between g_m and g_{m+1}; no such relation has been found.

---

## 20. Near-top Artin coefficients, Pascal recurrence, two-coefficient content (2026-11-28)

This round reformulates LAC (§19) as arithmetic of the near-socle class B_m ∈ R_m^{N_m − 1}, which is an (m−1)-dimensional space, rather than of the whole (m!-dimensional) algebra.

**Artin coefficients (computed).** The monomials M_i = (w_1^0 w_2^1 ⋯ w_m^{m−1})/w_i, 2 ≤ i ≤ m, form the Artin basis in degree N_m − 1, and λ_m(w_j M_i) = δ_{j,i} − δ_{j,i−1}. Writing B_m = Σ_i b_{m,i} M_i: c_{m,1} = −b_{m,2}, c_{m,j} = b_{m,j} − b_{m,j+1} (2 ≤ j < m), c_{m,m} = b_{m,m}, and b_{m,i} = −Σ_{j<i} c_{m,j}. Consistent with all stored c-vectors for m = 3..14, and gcd(b) = gcd(c) = g_m. **Direct integral Artin reduction of B_m = Q_m∏y_j in R_m (m = 4..7)** gives a normal form supported exactly on the M_i with coefficients ±b_{m,i} (e.g. m = 7: 966, 2628, 3966, 3966, 2628, 966, gcd 6; m = 6: 28, 68, 88, 68, 28 — gcd 4). So the "intrinsic" content of the boundary class is g_m (the LAC quantity) in any basis.

**Pascal recurrence (computed).** Let v(t) = Σ_{i=2}^m t^i/i! e_i, P_k(x_1..x_k) = Σ_σ sgn σ · v(x_σ1) ∧ v(x_σ1+x_σ2) ∧ … ∧ v(x_σ1+…+x_σk), and κ(A,I) the coefficient of (x^A/A!) e_I (A, I increasing sets of distinct positive integers; κ = 0 unless ΣA = ΣI; κ({a},{i}) = δ_{a,i}). The recurrence
κ(A,I) = Σ_ℓ (−1)^{ℓ−1} Σ_{|C|=k−1, ΣC = ΣI − i_ℓ} det(binom(a, c))_{a∈A, c∈{0}∪C} · κ(C, I∖{i_ℓ})
matches the definition computed directly from polynomial arithmetic on all 254 pairs tested (k = 1, 2, 3, I ⊆ {2..7}), 0 mismatches; it is integral, so valid in every characteristic. The complementary contraction
c_{m,r+1} = Σ_{A,I ⊆ U_m, |A|=|I|=r, ΣA=ΣI} (−1)^{r + ΣI^c} κ(A,I) κ(A^c, I^c), U_m = {2..m}
reproduces the boundary vector exactly for m = 3..8, up to a global sign (+ for odd m, − for even m — a normalisation convention). Likewise |c_{m,1}| = |κ(U_m,U_m)| and the c_2 formula Σ_a (−1)^a κ(U_m∖a, U_m∖a) hold in magnitude (up to the same global sign) for m = 3..8.

**Complementary minors (computed).** For the Pascal matrix (7×7, all |A| = |D| ≤ 4), det P_{A,D} = det P_{D^c,A^c} exactly (no sign), so near-full Pascal minors can be replaced by small complementary ones. (Jacobi's identity with the signed inverse binom matrix.)

**Two-coefficient content (computed from the stored vectors, m = 3..14).**

| m | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gcd(c_1, c_2) | 1 | 1 | 2 | 4 | 6 | 12 | 12 | 2 | 8 | 24 | 4 | 8 |
| full content g_m | 1 | 1 | 2 | 4 | 6 | 12 | 6 | 1 | 4 | 8 | 4 | 8 |

At every tested rank the first two coefficients alone have no prime factor > 3; gcd(c_1,c_2) is a multiple of g_m (so the two-coefficient conjecture "p > m+1 ⇒ (c_1, c_2) ≢ (0,0) mod p" would imply LAC). It is the same data as the g_m table (m ≥ 11 resting on the external run), not independent evidence. Individual coefficients are not enough (c_{7,1} = −966 = −2·3·7·23).

**Statements not checked here:** the proof sketches of the Pascal recurrence in general k, the symmetric-remainder/flag-pairing reformulations, and any proof strategy built on top of them (which would need a noncancellation invariant surviving the signed sums — the report notes this is Step 3 and remains open).

**Status.** The proof obligation is unchanged: LAC (equivalently, the integral content of B_m / its Artin coefficient vector has no prime factor > m+1). The new representation is purely integer-combinatorial (Pascal minors on subsets of {2..m}), which is a candidate setting for an inductive or cofactor argument; none has been found.

---

## 21. Unique-matching expansion and the component expansion of the boundary polynomial (2026-11-29)

**Expansion of κ (computed).** For increasing sets A = {a_1<…<a_k}, I = {i_1<…<i_k} with ΣA = ΣI, sum over nonnegative integer k×k matrices M with row sums i_r and column sums a_s that have a **unique perfect matching** π_M:
κ(A,I) = Σ_M sgn(π_M) · ℓ(D_M) · W(M), W(M) = ∏ a_s! / ∏ m_rs!,
where D_M is the DAG obtained by contracting the matching edges (vertex r ↔ row r/column π_M(r); edge r → r′ when m_{r,π(r′)} > 0, r′ ≠ r) and ℓ is its number of linear extensions (edge orientation does not matter for this count). Verified against the Pascal recurrence (§20), which was itself verified against the direct definition: **493 pairs (A,I), k = 1..4, I ⊆ {2..7}, 0 mismatches**. The mechanism: the signed sum over row/column orderings of the multinomial terms is a determinant of 0/1 rows (1,…,1,0,…,0) that vanishes unless the row "first-positive-entry" positions are all distinct, forcing a triangular support with a unique diagonal matching; every matrix with several perfect matchings cancels exactly.

**Component expansion (computed, m = 3..6).** With U = {2..m}, n = m−1 and Ĉ_m(z) = Σ_r C(n,r) c_{m,r+1} z^r (binomials are units mod p > m+1, so Ĉ_m ≢ 0 ⇔ C_m ≢ 0):
Ĉ_m(z) = Σ_M sgn(π_M) ℓ(D_M) W(M) ∏_{H ∈ components of D_M} ((−z)^{k_H} + (−1)^{s_H}),
over square matrices with row and column margins both U, k_H = |H|, s_H = Σ_{vertices in H} (margin). Reproduces the boundary polynomial exactly for m = 3, 4, 5, 6 (up to the global sign (−1)^{m−1}, a normalisation), summing over 2, 14, 378, 39,802 unique-matching tables respectively.

**Consequences (checked).**
- The constant and linear coefficients are c_{m,1} = (−1)^S Σ_M μ(M) and n·c_{m,2} = (−1)^{S+1} Σ_M μ(M) Σ_{i ∈ isolated vertices of D_M} (−1)^i, S = Σ_{i=2}^m i, with μ(M) = sgn(π_M)ℓ(D_M)W(M) (algebraic consequence of the expansion; consistent with the magnitudes of c_1, c_2 checked in §20).
- **Identity-matching contribution.** The only unique-matching table with matching = identity is diag(2,3,…,m) (verified for m = 3, 4, 5; follows because identity matching makes off-diagonal flows balanced, hence zero on an acyclic graph). Its weight is μ = n!, every vertex is isolated, and it contributes n! ∏_{i=2}^m ((−1)^i − z) to Ĉ_m — verified symbolically for m = 3..6. At m = 3 this is 2(z²−1); the only other surviving table contributes −3(z²−1); they sum to 1 − z² = Ĉ_3(z). So the canonical diagonal term is cancelled by other matchings: one cannot extract it by evaluating z.

**Syzygy limitation (stated; not checked here).** The exterior syzygies Σ_{i∈I} ± A_i K(I∖i) = 0 are satisfied by the degenerate family K̃(∅) = 1, K̃({i}) = e_i, K̃(I) = 0 for |I| ≥ 2 (all boundary contractions vanish), so any backward-propagation proof must use the creation operator in the raising recursion, not just the syzygies.

**Rank 17 (reported, not reproduced).** A memory-efficient modular version reportedly completes rank 17 in characteristics 19 and 23 with the boundary vector surviving (rank 17 mod 19: (12,5,17,15,4,7,10,3,6,3,10,7,4,15,17,5,12)). Not reproducible with the code in this repository (the subset dynamic programme has ~4^m states); the integral data in this repo are brute force to m = 10 and the external run to m = 14.

**Status.** The remaining theorem is unchanged (LAC / boundary primitivity). The graph formulation is exact and verified, and the consecutive-margin condition U = {2..m}, not yet used analytically, is the structure a sign-reversing involution or a flow-switching argument would have to exploit.

---

## 22. Signed height walks, the Weyl-algebra form, and the exterior determinant representation (2026-11-29)

**Triangular-flow summation (computed).** For ordered margins i_1..i_k, a_1..a_k with surplus h_r = Σ_{j≤r}(i_j − a_j), the sum of W(M) = ∏a_s!/∏m_rs! over upper-triangular nonnegative integer matrices with positive diagonal and these margins equals ∏_r [C(i_r + h_{r−1}, i_r) − C(h_r, i_r)] (zero if some h_r < 0). Verified on all 1,841 margin pairs with k ≤ 3, entries ≤ 5.

**Signed-height walks (computed).** With T_{i,a}(h) = C(h+i, i) − C(h+i−a, i) for the step h → h+i−a (forbidden if the new height is negative):
κ(A,I) = Σ_{σ,τ} sgn(σ)sgn(τ) ∏_r T_{i_σ(r), a_τ(r)}(h_{r−1}).
Verified on all 493 pairs (k ≤ 4); the "remove the last transition" dynamic programme F(A,I) = Σ_{i,a} (−1)^{pos(i)+pos(a)} T_{i,a}(h − i + a) F(A∖a, I∖i) agrees with the Pascal κ on the same pairs, and the complementary contraction built on it reproduces the boundary vector exactly for m = 3..10 (up to the global sign (−1)^{m−1} seen before). This is the simplest independent implementation so far (about 12 s for m ≤ 10).

**Weyl algebra (computed + algebra).** With U b_h = (h+1) b_{h+1}, D b_h = b_{h−1}, [D,U] = 1, U_i = U^i/i!: [D^a, U_i] b_h = T_{i,a}(h) b_{h+i−a} — checked for h ≤ 8, i, a ≤ 5.
**Modular truncation (computed):** for p ∈ {11, 13, 17, 19}, h < p and 2 ≤ i,a ≤ p−2, every step to h + i − a ≥ p has T ≡ 0 (mod p); so modulo p walks live in heights 0..p−1 (a finite-dimensional representation, V_p = F_p[t]/(t^p)).

**Exterior determinant representation — with a sign correction.** Take odd (anticommuting) generators α_i, β_a (i, a ∈ U = {2..m}), X = Σα_iU_i, Y = Σβ_aD^a, so X² = Y² = 0. The report writes H = YX − XY and also H = Σ α_iβ_a [D^a, U_i]. With odd coefficients these are **not** the same: computed with a Grassmann implementation, tr(XY) = −tr(YX) ≠ 0, tr(H) ≠ 0 for H = YX − XY, whereas **H = XY + YX = −Σ α_iβ_a [D^a, U_i] has tr(H^k) = 0 for k = 1..4** (and the argument is truncation independent: H^k = (XY)^k + (YX)^k since cross terms vanish, and tr(XY)^k = −tr(YX)^k). So the correct matrix is the commutator form (up to the harmless overall sign), and then det(I − zH) = 1 by Newton's identities (denominators ≤ m only). The coefficient extraction then holds: for H = Σ α_iβ_a[D^a, U_i], **(H^k)_{00} = ε(k) Σ_{|A|=|I|=k} κ(A,I) α_Iβ_A, ε(k) = (−1)^{k(k−1)/2}** — verified coefficient by coefficient for U = (2,3), k ≤ 2 and U = (2,3,4), k ≤ 3. Since det(I − zH) = 1, the adjugate identity gives det(I − zH^+) = Σ_k z^k (H^k)_{00}, where H^+ deletes the height-0 row and column.
The boundary polynomial is then C_m(z) = [α_Uβ_U] det(I + zH_+^+) det(I − H_−^+), with H_− built from X ↦ Σ(−1)^iα_iU_i. By hand: the sign factors ε(k)ε(l)(−1)^{kl} (k + l = n) are the constant ε(n), the shuffle signs for sorting I ∪ I^c and A ∪ A^c cancel because ΣI = ΣA, and (−z)^k(−1)^{ΣI^c} is exactly the contraction weight, so this reproduces the verified complementary-contraction formula up to a global sign. The product itself was not recomputed as determinants.

**Negative results (computed, exact).**
- Arbitrary distinct margins are not enough: κ({a,b},{a,b}) = 2 − C(b,a), so κ({2,7},{2,7}) = −19 and the contraction polynomial for U = {2,7} is 19 − 19z², identically zero mod 19 although 19 > 8.
- The two-coefficient shortcut fails for shifted consecutive margins: for U = {13,14,15,16} the contraction polynomial is 293541560 + 41340z − 9464z² + 41340z³ + 293541560z⁴, and gcd of the first two coefficients is 13780 = 2²·5·13·53, so both vanish mod 53 (53 > 17) while the middle coefficient does not. Reproduced exactly.
So the proof must use the margins 2, 3, …, m, and the full vector (not just two coefficients) is the right target.

**Rank 17 (reported, not reproduced).** The report gives exact c_{17,1}, c_{17,2} (about 63 digits each) with gcd 48 = 2⁴·3, matching modular values mod 19 and 23, and two-coefficient contents 32, 192, 48 at m = 15, 16, 17. Not reproducible here (the subset dynamic programmes need ~4^m states); our integral data stand at brute force to m = 10 and the external run to m = 14.

**Status.** Remaining theorem unchanged: for p > m+1 the boundary vector (equivalently C_m(z), equivalently the g_m content) is nonzero mod p. New usable structure: a finite-dimensional Weyl-algebra/exterior-determinant model, exact flow summation, and a certified list of what cannot hold for general margins. The proposed first target is to exploit the consecutive powers of the Weyl generators inside the height-zero cofactors.

---

## 23. The pairing matrix P_{m,d,j}, exact rank descent, and counterexamples to intra-rank propagation (2026-11-29)

**Definition.** With Q_m = F_{m−1}(w_1..w_{m−1}), y_k = w_1+…+w_k (y_0 = 0): P_{m,d,j} = λ_m(Q_m w_j^d e_{m−d}(y)), 1 ≤ d ≤ m−1 (degree check: (N_m − m) + d + (m − d) = N_m). Row d = 1 is the boundary vector (e_{m−1}(y) = ∏_{k≥1} y_k).

**Computed (exact alternation, m = 3..8, rank 9 for the packet table):**
- **Rank-lowering identity:** P_{m,m−1,j+1} − P_{m,m−1,j} = (−1)^{m−1} m c_{m−1,m−j}, with c_{m−1,·} the first row of P_{m−1}. Holds exactly for m = 4..8.
- **Generating-function descent:** (−1)^m (1 − z) Σ_{r=0}^{m−1} P_{m,m−1,r+1} z^r = C′_{m−1}(1)(1 − z^m) − m ε_m z C_{m−1}(z), ε_m = (−1)^{C(m−1,2)}, C_{m−1}(z) = Σ_j c_{m−1,j}z^{j−1}. Holds exactly for m = 4..8; this is the report's identity (1−z)x^{m−2}𝒢_m = ((m−1)/(m−2)!)[…] once x^{m−2}𝒢_m = ((m−1)(−1)^m/(m−2)!)·Σ_r P_{m,m−1,r+1}z^r is substituted. Hence: **if the penultimate row of P_m is constant then C_{m−1} = 0**, and iterating down to C_3 = 1 − z² gives a contradiction. So the induction reduces to: *first row of P_m zero ⇒ penultimate row constant*, for the actual Q_m.
- **Quadratic packets:** boundary / Hessian H_{ij} = λ(Q_m w_iw_j e_{m−2}(y)) / split A_{ij} = λ(Q_m w_iw_j ∏_{k=2}^{m−1} y_k) / reflected divided-difference J content:
  m = 3: 1/1/1/1; 4: 1/3/1/2; 5: 2/1/2/2; 6: 4/2/2/2; 7: 6/2/2/6; 8: 12/2/6/6; 9: 6/1/1/1 — **reproduced exactly** (J = A_{ij} − (−1)^{m−2+⌊(m−1)/2⌋}A_{ρ(i)ρ(j)}, ρ fixing edge 1 and reversing the rest). Notably at m = 9 both quadratic packets are primitive although the boundary content is 6.

**Counterexamples to intra-rank propagation (computed, exact).** The implication "first row zero ⇒ penultimate row constant" is false for general polynomials of the right degree and symmetry:
- Rank 5: q = Σ_i w_i(w_{i+1}²w_{i+2}² + w_{i−1}²w_{i−2}²) (the §12 witness) has P_5(q) with rows d = 1..5 equal to (0,0,0,0,0), (0,−7,0,7,0), (0,−2,4,−2,0), (0,5,0,−5,0), (0,0,0,0,0): first row zero, penultimate row (0,5,0,−5,0) not constant. Reproduced entry by entry (valid mod every prime > 6).
- Rank 6: q = f·∏_{i=1}^6 (w_i + w_{i+1}) (cyclic), f = 5O_{(3,0,0,0,0,0)} − 26O_{(1,1,1,0,0,0)} + 35O_{(1,1,0,1,0,0)} (signed dihedral orbit sums, rotation and reversal acting by −1): P_{6,1,•}(q) = 0 and P_{6,5,•}(q) = (0, −144, 216, −216, 144, 0). Reproduced exactly. This q retains all six factors w_i + w_{i+1} (every non-diameter chord of Q_6), so retaining the non-diameter chord factors does not suffice either.
(Reported, not reproduced: the rank-8 restricted-family ranks 24/3/6.)

**Harmonic vertex-insertion polynomial (computed).** V_m(ℓ) = λ_m(Q_m ∏_{i=0}^{m−1}(y_i + L)), L = Σℓ_jw_j, has degree ≤ m in ℓ. Computing all of its coefficients exactly for m = 4, 5, 6 (46, 210, 898 nonzero monomials): the Laplacian Σ_j ∂²/∂ℓ_j² V_m and e_1(∂)V_m vanish identically, as the report states (e_1 because Σw_j = 0; the Laplacian because the coefficient involves e_1(∂)² − 2e_2(∂) and e_2(w) = 0). The gradient at ℓ = −(indicator of the first d edges) is a rotated copy of the boundary vector by the product rule. The report's higher-order detection theorem (vanishing of all Taylor coefficients through order m−2 at a vertex forces q = 0, via harmonicity) was not re-derived.

**Cofactor decomposition (computed, m = 3..8).** Splitting the contraction formula c_{m,r+1} = Σ_{I,A} (−1)^{r+ΣI^c}κ(A,I)κ(A^c,I^c) into the diagonal part (A = I) and the off-diagonal part (A ≠ I): for m = 3, 4 the boundary vector is purely diagonal; from m = 5 the off-diagonal part is nonzero only in the middle positions (m = 5: −30 at position 3 against diagonal 26; m = 6: ∓320 at positions 3, 4; m = 7: 8392 at positions 3, 5; m = 8: contents of off-diagonal and diagonal parts both 4). The first two coefficients c_1, c_2 are always purely diagonal. The off-diagonal contents (30, 320, 8392, 4) show no small-prime structure on their own; the cancellation between diagonal and off-diagonal parts is where the work is.

**Not reproduced.** The two-copy Weyl covariance identities, the normal-symbol polynomial G_{m,r}(x) = Σ_d (d(−1)^{r+d−1}/(d−1)!) P_{m,d,r+1}x^{d−1}, the translated-determinant identity 𝒢_m(z,ts) = [α_Jβ_J] det(I + zH_1^+(t,s)) det(I − H_2^+(t,s)), and the reported integral contents through rank 17 (rank 18 not claimed).

**Status.** Intra-rank propagation for the actual Q_m is open; generic propagation and propagation under retention of the non-diameter chord factors are disproved by exact witnesses (reproduced). The exact descent (rank-lowering identity + generating-function identity) is verified; it makes "first row zero ⇒ penultimate row constant" (equivalently the constant and highest-x coefficients of 𝒢_m) the single remaining implication.

---

## 24. The Witt differential on the exterior coefficients; collision derivatives (2026-11-29)

Here κ(A,I) is the Pascal-recurrence coefficient with **all** positive exponent indices allowed (including 1), v(t) = Σ_{i≥1} (t^i/i!) e_i.

**Exponent-one insertion (computed).** Let d be the graded derivation on the exterior algebra with d(e_c) = Σ_{a<b, a+b=c+1} (C(c,a) − C(c,b)) e_a∧e_b (equivalently d v(t) = v(t)∧v′(t), checked by coefficient comparison). The first-order coefficient of x_1 in P_k(x_1..x_k) equals (e_1∧ − d)P_{k−1}(x_2..x_k) (the report's "x_1P_k = …" has to be read as this leading-order statement, since the right side does not depend on x_1). In κ terms: κ({1}∪A′, I) = Σ_J κ(A′,J)·[e_I](e_1∧ − d)e_J. **Verified on 138 cases (k = 2, 3), no mismatch.**

**Adjoint and self-adjointness (computed).** With ⟨e_A,e_I⟩ = δ_{A,I}∏a!, the adjoint merges exponents: d*(e_a∧e_b) = (b−a)e_{a+b−1} (checked algebraically: (C(c,a) − C(c,b))a!b!/c! = b − a for c = a+b−1). κ(A,I)∏_{i∈I} i! = κ(I,A)∏_{a∈A} a!: **verified on 1,927 pairs (k ≤ 4, entries ≤ 8, including exponent 1).**

**Homotopy (computed).** ι_1 d + d ι_1 = ν·id with excess ν(J) = Σ(j−1); hence ι_1 D + D ι_1 = (1 − ν)id for D = e_1∧ − d. Verified on every e_J with |J| ≤ 4, entries ≤ 8. For the consecutive set U_m = {2..m}: ν(U_m) = C(m,2) and 1 − ν = −(m−2)(m+1)/2, a unit mod every prime p > m+1.

**Diagonal merge recurrence (computed).** For A without exponent 1:
κ({1}∪A,{1}∪A) = (1 − ν(A))κ(A,A) − ⟨d*e_A, M d*e_A⟩/∏_{a∈A} a!,
M(e_J) = Σ_I κ(J,I)e_I, with d*e_A computed as the adjoint of d (so no sign convention is assumed). **154 sets A (|A| = 2..4, entries 2..9): 0 mismatches**, including A = U_3, U_4, U_5. Together with κ({1..m},{1..m}) = 0 (verified for m = 2..7) this gives the exact recurrence (1 − C(m,2))κ(U_m,U_m) = ⟨d*e_{U_m}, M d*e_{U_m}⟩/∏_{a=2}^m a!, which lowers exterior degree by one, at the price of merged (non-consecutive) exponent sets. Terms whose merged exponent a+b−1 equals an existing index vanish, and modulo p only merges with m+1 ≤ a+b−1 ≤ p−1 survive.

**Collision-derivative identity (computed, m = 3..7).** For S_m = {1..m} and 1 ≤ r ≤ m−1 put
F_{m,r}(q) = Σ_{A,I ⊆ S_m, |A|=|I|=r, ΣA=ΣI} ε(A,A^c)ε(I,I^c)(−1)^{ΣI^c} q^{ΣI} κ(A,I)κ(A^c,I^c)
(ε = shuffle sign of concatenating the sorted subset and sorted complement). Then F_{m,r}(1) = 0 for every r, and F′_{m,r}(1) = ±(−1)^r Σ_{j=1}^{m−r} c_{m,j}, the sign being the global sign (−1)^{m−1} (derivative vectors, m = 3..7: (−1,1), (−1,0,1), (4,−2,−2,4), (28,−68,88,−68,28), (966,−2628,3966,−3966,2628,−966), i.e. the partial sums of the boundary vector, b_{m,i} of §20). Since the c_{m,j} sum to zero, C_m ≡ 0 (mod p) iff (q−1)² divides every F_{m,r}(q) mod p: a simple-root formulation of boundary primitivity.

**Content of [Q_m] (computed).** gcd over all degree-m monomials g of λ_m(Q_m g): m = 4: 1; m = 5: 1; m = 6: 2; m = 7: 2 (reproducing the report's 1, 2, 2 for ranks 5–7). Ranks 8 and 9 (report: 2 and 1) not reproduced here. The boundary content is a stronger sufficient quantity than this direct one (e.g. m = 5: 1 vs 2; m = 7: 2 vs 6).

**Not reproduced.** The report's examples of F_{m,r} polynomials (typeset table lost), the rank-7 insertion-identity count (236 identities), and any statement about closing the merge recursion on consecutive sets.

**Status.** All of the new identities hold in the cases checked; none closes the induction. The merge recurrence is exact but leaves the set of consecutive exponents (the merged sets are not consecutive), and the simple-root form needs a statement about common double roots at q = 1. Open as before: p > m+1 ⇒ boundary vector (equivalently the g_m content) nonzero mod p.

---

## 25. Schur endpoint packets, the Witt merge vector, and the open-path generating polynomial (2026-11-29)

**Schur endpoint pairing (computed, m = 3..6).** For a partition μ ⊢ m−d with at most m−1 parts, E_{m,d,μ} = λ_m(w_1^d Q_m s_μ(y_1..y_{m−1})) (Schur polynomial via Jacobi–Trudi in the prefix vertices) equals ±κ(I_μ, J_d), where I_μ = {j + μ_{m−j}}_{j=1}^{m−1} (μ padded with zeros) and J_d = {1..m}∖{d}. **All 4, 7, 12, 19 tests for m = 3, 4, 5, 6: no mismatch**; the sign is uniformly (−1)^{C(m+1,2)} on our orientation (the report states (−1)^{C(m+1,2)−1}: an orientation convention). This extends the diagonal pairings κ(J_d,J_d) to the whole exterior packet.

**Packet contents (computed, m = 5..7; m = 8 in progress).**
| m | 5 | 6 | 7 | 8 (report) | 9 (report) |
|---|---|---|---|---|---|
| d = 1 Schur packet gcd (P(m−1) tests) | 4 | 28 | 14 | 12 | 18 |
| combined gcd over all d, μ | 2 | 4 | 2 | 12 | 6 |
| merge-image gcd (gcd of A b_m) | 4 | 2 | 1 | 2 | 6 |
Ranks 3–4 give 1, 1 (d = 1 packet: 2 and 3 tests). Ranks 5–7 reproduce the report exactly; rank 8 (14 × 14 matrix, κ on 7-element sets) was still running at write-up time (`experiments/linear_alternation/schur_tables_out.txt`). The d = 1 packet of the report (ranks 3–11: 1, 1, 4, 28, 14, 12, 18, 44, 44) is reproduced through rank 7. All of these contents have only the prime factors 2, 3, 7 and 11 at these ranks (7 | 28, 14; 11 | 44 appears in the report's higher ranks) — each ≤ m+1 or inside the admissible range, never a prime > m+1 dividing the full packet.

**The Witt merge vector and the compressed operator (computed, m = 6; dimensions m = 4..12).**
- dim W_{m−2}^{N_m} (sets of m−2 distinct indices ≥ 2 with excess Σ(a−1) = N_m) = P(m−1) − 1: verified by enumeration for m = 4..12 (2, 4, 6, 10, 14, 21, 29, 41, 55). The single-element-at-the-minimum argument: the unique minimal-excess set of size m−1 is U_m.
- m = 6: with basis (2,3,4,10), (2,3,5,9), (2,3,6,8), (2,4,5,8), (2,4,6,7), (3,4,5,7), the merge vector d*e_{U_6} (restricted to indices ≥ 2) is **b_6 = (−1, 2, −1, −3, 2, 4)**, coefficients (b−a) over the merges with a+b−1 > m exactly as described; the compressed matrix A_{I,J} = κ(J,I) has **det A = 18,208,418,112 = 2⁶·3³·43·191·1283** and **A b_6 = (10, 52, 74, 102, 92, 88)** (content 2). All three reproduced exactly. So A is singular modulo 43, 191, 1283 (all > m+1 = 7) while the specific vector b_6 is not in its kernel: kernel avoidance, not invertibility, is the right target.
- The exponent-1 components of M(e_{U_6}) are κ(U_6, {1}∪K) = −(A b_6)_K and κ(U_6,U_6) = −28, i.e. M(e_{U_m}) = κ(U_m,U_m) e_{U_m} ∓ e_1∧A b_m, as claimed (sign convention aside).
- **Vector-valued merge criterion (consequence):** M(e_{U_m}) = 0 ⇔ A_{m−2}^{N_m} b_m = 0 (and κ(U_m,U_m) = 0 is then automatic by (1 − N_m)κ(U_m,U_m) = ⟨b_m, A b_m⟩/∏a!). b_m is nonzero: the pair (m−1, m) always survives with merged index m+1 (< p for p > m+1) and coefficient ±1, and no other merge produces that set.

**Open-path generating polynomial (computed, k = 3, 4, 5).** Φ_k(t;x) = Alt_x Δ(0, s_1, …, s_k, t), s_j = x_1+…+x_j, S = s_k. Checked at random integer points: L_k = Φ_k / (Δ(x)∏x_i · S · t(t−S)) is integer-valued, symmetric in the edges, homogeneous of degree k − 2 (so the factors Δ(x), ∏x_i, S, t, t−S do divide Φ_k and the reduced degree is k − 2), and Φ_k(S−t; x) = (−1)^{C(k+1,2)+1} Φ_k(t; x) (m = k+1) — reflection law confirmed. **Collision recurrence:** ∂_hΦ_k(t;h,x)|_{h=0} = (−1)^{k−1} Alt_x[Δ(y_0..y_{k−1},t) Σ_i (t − y_i) f′(y_i)], f(t) = ∏(t − y_i): exact for k = 3 (−528000) and k = 4 (−873698918400), by exact polynomial interpolation in h (note: one needs degree up to C(k+2,2) in h; with too few nodes the identity appears to fail).

**Content of [Q_m] (computed):** m = 4..8: 1, 1, 2, 2, 2 (rank 8 now reproduced; rank 9 in the report: 1).

**Not reproduced.** The rank-9..11 packet and merge-image tables (the report lists d = 1 packet 18, 44, 44; merge image 6, 16, 4; combined gcd 6, 4 at ranks 9, 10), the block-form theorem for M with the insertion/self-adjointness constraints (derived there by algebra; not re-derived), the two-zero determination of L_k, and the unfinished rank-18 boundary run.

**Status.** Route A (prove A_{m−2}^{N_m}b_m ≠ 0 mod p for p > m+1) is a cleaner target than the scalar contraction: b_m is explicitly nonzero, the matrix dimension is P(m−1) − 1, and invertibility of A fails already at m = 6 (singular mod 43, 191, 1283) so a kernel-avoidance argument specific to b_m is required. Route B (open-path collision induction) has verified exact identities but no noncancellation argument for the symmetric collision weight under edge alternation. Neither closes the induction.

---

## 26. The Grassmannian two-root reduction (2026-11-29)

**Schur expansion of the open-path determinant (computed, m = 3..6).** For k = m−1 edges, P_k(t;x) = Φ_k(t;x)/(Δ(x)∏x_i) satisfies
P_k(t;x) = Σ_{d=1}^m (−1)^{m+d} t^d Σ_{|A|=k, ΣA=ΣJ_d} κ(J_d, A) s_{λ(A)}(x), λ(A)_j = a_{k+1−j} − (k+1−j), J_d = {1..m}∖{d}.
Verified at random rational points for m = 3, 4, 5, 6 with global sign +1 (exactly the report's formula). Proof sketch (re-derived): expanding the (m+1)×(m+1) Vandermonde along the t-row and using that the vertex 0 row is (1,0,…,0) leaves Alt det(s_i^{a}), a ∈ J_d; Alt det(s^{J_d}) = ∏J_d! · [e_{J_d}]P^{ext} = Σ_A κ(J_d,A) det(x^A) by the factorial adjointness κ(A,J)∏J! = κ(J,A)∏A!, and det(x^A) = Δ(x)∏x_i s_{λ(A)}. (My first test failed only because of an off-by-one in my own partition map.)

**Grassmannian truncation (read).** For p > m+1 and w = p − m, the Schur terms with λ_1 > w come with a rightmost factorial divisible by p and drop out; the survivors are the Schur basis of G_{k,w} = K[e_1..e_k]/(h_{w+1},…,h_{w+k}). Hence the complete endpoint Schur packet vanishes mod p iff P_k = 0 in G_{k,w}[t]. The total-sum factor S t (t − S) can be cancelled because deg L_k = k − 2 is below the first relation degree and t(t−S) is monic in t. With w ≥ 2, setting all but two complementary roots to zero (e_j ↦ (−1)^j h_j(a,b)), a nonzero two-root specialisation 𝓛_m(t,a,b) mod p implies Q_m ≠ 0 mod p. Algebra of the substitution: s_λ(x) ↦ (−1)^{|λ|}s_{λ′}(a,b); only sets A ⊆ {1..m+1}, i.e. A_{d,r} = {1..m+1}∖{r, m+1+d−r}, survive, with λ′ = (m−r, r−d) (checked by hand), and
P̃_m(t,a,b) = Σ_{d=1}^m t^d Σ_{r=d}^{⌊(m+d)/2⌋} q_{m,d,r} s_{(m−r,r−d)}(a,b) = −(a+b)t(t+a+b)𝓛_m(t,a,b), q_{m,d,r} = κ(J_d, A_{d,r}).
The number of coefficients is ⌊(m+1)²/4⌋ (checked against the (d,r) count for m = 3..15).

**Projected merge relation (computed, m = 3..8).** For d = 1, with q_{m,r} = q_{m,1,r}: Σ_r (−1)^{r−1} q_{m,r} = 0 (m odd), Σ_r (−1)^{r−1}(m+2−2r) q_{m,r} = 0 (m even). Verified exactly. Example m = 7: (q_{7,1}, …, q_{7,4}) = (966, 3430, 4650, 2186), 966 − 3430 + 4650 − 2186 = 0, gcd(3430, 4650, 2186) = 2. So the diagonal coordinate κ(U_m,U_m) is determined by the ⌊(m−1)/2⌋ off-diagonal ones: the projected Witt vector g_m = (q_{m,r})_{r≥2} is the whole certificate (and q_{m,r} = −(A_{m−2}^{N_m}b_m)_{C_{m,r}}, C_{m,r} = (U_m∖{r, m+2−r}) ∪ {m+1}, as observed at m = 6).

**Contents (computed, m = 3..11; exact via the signed-walk DP).**

| m | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|
| projected Witt gcd, g_m = gcd_{r≥2} κ(J_1, A_{1,r}) | 1 | 2 | 4 | 4 | 2 | 2 | 6 | 16 | 4 |
| full two-root packet gcd, entries κ(A_{d,r}, J_d) | 1 | 1 | 4 | 4 | 2 | 12 | 6 | 4 | (4 in report) |

The report's two columns coincide with these: the "projected Witt" column uses κ(J_d, A) and the "full packet" column uses the Schur-pairing convention κ(A, J_d) (computing both conventions for all (d, r): κ(J_d,A) gives full gcd 1, 1, 4, 4, 2, 2, 6, 16; κ(A,J_d) gives 1, 1, 4, 4, 2, 12, 6, 4). The two conventions differ by the factor ∏J_d!/∏A!, a unit mod every prime p > m+1 (all indices ≤ m+1), so their sets of "bad primes" above m+1 agree; only the small-prime content differs. Every computed gcd has no prime factor above 3. Ranks 12–15 (report: projected 16, 8, 64, 8) were not computed here.

**Rank-7 closed form (computed).** In S = a+b, Z = a−b, T = 2t+a+b:
𝓛_7 = −(1/8)(13461 S⁴ − 8595 S²T² + 2889 S²Z² + 140 T⁴ − 245 T²Z² + 78 Z⁴) — reproduced exactly (random rational (t,a,b), 5 samples). The denominators from centering are powers of two. The parity/dihedral structure in T and Z² is as the report states (even in Z, definite parity in T).

**Collision weight (algebra).** Σ_i (t − y_i) f′(y_i) is the sum of residues at the roots of (t − z) f′(z)²/f(z) — true by the residue at a simple root; its expression through power sums p_r(y) is exact but the compatibility between vertex-symmetric multiplication and the two-root projection of edge symmetric functions is not established, so the collision recurrence (verified exactly in §25) does not yet yield an induction.

**Status.** The object to analyse is the binary symmetric polynomial 𝓛_m(0,a,b) ↔ g_m; it has ⌊(m−1)/2⌋ independent coefficients (mod the relation above), is p-independent, and passes the exact arithmetic checks computed here (through rank 11; the report states rank 15). The open problem is a uniform recurrence or arithmetic invariant for it.

---

## 27. Where the programme stands, and the missing step (2026-11-29)

### 27.1 Checks of the latest report (all reproduced)
- **Two-marked-edge certificate.** V_m(a,b) = 𝓛_m(−b,a,b) gives ∂_xQ_{m+1} = (a+b)V_m(a,b): divided symmetrization of Q_{m+1}(x_1..x_{m−1},a,b) (last vertex −b), evaluated at x with e_j(x) = (−1)^j h_j(a,b), equals (a+b)V_m with ratio 1 to 1e-15 at m = 4, 5, 6. Hence V_m ≢ 0 (mod p) ⇒ Q_{m+1} ≠ 0, and R_m ≢ 0 ⇒ Q_m ≠ 0, where R_m(a,b) = 𝓛_m(0,a,b) = −C_1(a,b)/(a+b)², C_1 = Σ_r q_{m,1,r}s_{(m−r,r−1)}(a,b); V_m = P̃_m(−b,a,b)/((a+b)ab).
- **Contents of R_m and V_m (exact):** m = 4..12: content(R_m) = 1, 4, 4, 2, 2, 6, 16, 4, 16; content(V_m) = 1, 4, 28, 6, 2, 12, 16, 8, 8 — rank 8–12 values agree with the report's ρ = 2, 6, 16, 4, 16 and η = 2, 12, 16, 8, 8. Rank 13: projected gcd 8; **the last two coordinates have gcd 152 = 8·19 and the vector mod 19 is (13, 10, 17, 8, 7, 0, 0)**, exactly as reported (so the two-coordinate shortcut genuinely fails at rank 13 mod 19 while the full binary packet survives). Higher ranks (14–17) not recomputed.
- **Extra-vertex descent (exact):** G_{k,ℓ}(T;X) = S Σ_{u∈X} [∏_ν (t_ν − S + u)/f_X′(u)] G_{k−1,ℓ+1}((S,T); X∖u), G_{1,ℓ} = 1, verified for k = 2, 3, 4, ℓ = 1, 2; and G_{k,1} = S·L_k.
- **Non-decomposability (exact):** for x = (1,2,4), the Plücker coordinates of the prefix two-vector modulo v(7) are p_23 = 0, p_24 = 96, p_25 = 1680, p_34 = 1008, p_35 = 15120, p_45 = 47040 and p_23p_45 − p_24p_35 + p_25p_34 = 241920 = 2⁸·3³·5·7 ≠ 0.
- **Not reproduced:** the two-slice descent identity 𝓛_m = z^{m−3}𝓗_{m−2} + t z^{m−2}𝓗_{m−2} and the A_q/B_q column-sector formula (symbolic through rank 5 per the report); combined contents ζ_m and ranks 14–17.

### 27.2 What is established
1. **Reduction.** For a zero-sum set (general sets reduce to these), Graham at size m+1 ⇐ [Q_{m+1}] ≠ 0 in R_{m+1} ⊗ F_p for p > m+1 (via λ_{m+1}(Q_{m+1} f) ≠ 0 for some f, then the alternation argument). Everything below only strengthens or localises this.
2. **Certificates, from strongest to weakest sufficient condition:** the linear packet (g_m, LAC) ⇒ binary certificates R_m / V_m (strictly smaller, p-independent, ⌊(m−1)/2⌋ independent integer coordinates after the projected merge relation) ⇒ [Q] ≠ 0. These are exact integer objects with rich verified structure (Pascal recurrence, unique-matching/component expansion, signed-height walks, Weyl/exterior determinants, Witt differential with contracting unit 1 − C(m,2), Schur/Grassmannian truncation, rank-descent identities).
3. **Numerical coverage.** Exhaustive search p ≤ 43; linear packet g_m for m ≤ 14 (m ≤ 10 brute-forced here, m = 11–14 external): Graham for every |A| ≤ 15 at every prime; boundary/binary contents computed here through rank 13 (and reported through 17) with no prime factor above 3 anywhere. Large primes: literature (Pham–Sauermann et al.).
4. **Structure that is a theorem, not data:** the exact identities of §§12–26 (insertion, rank-lowering P_{m,m−1,j+1} − P_{m,m−1,j} = (−1)^{m−1}m c_{m−1,m−j}, collision derivatives, the two-marked-edge and Schur-expansion formulas).

### 27.3 The missing step, stated exactly
The programme has been reduced, without loss, to **one arithmetic statement about explicit integer polynomials**:

> **(★)** For every m ≥ 3 and every prime p > m+1, the binary polynomial R_m(a,b) (equivalently the vector g_m = (q_{m,1,r})_{r≥2}, equivalently the content of the boundary class B_m) is not ≡ 0 (mod p) — or, at least, R_m and V_{m−1} are not both ≡ 0 (mod p).

All the exact identities give a *way to compute* these integers (and a rank-lowering recursion R_m = B_{m−2}(−a−b,0) + (a+b)A_{m−2}(−a−b,0) in terms of the "almost-full" and "full" column sectors of the lower determinant); **none gives a mechanism that prevents the signed sums from being divisible by a large prime.** Formally missing: a noncancellation theorem — an invariant or an inductive relation between consecutive ranks (for example a Bézout-type identity D·g_m ∈ ideal(g_{m−1}, …) with D having only prime factors ≤ m+1, or kernel avoidance A_{m−2}^{N_m}b_m ≠ 0 mod p, or a closed recurrence on the binary packet) that forces the content to have no prime factor > m+1.

### 27.4 Why the natural routes do not close it (all verified here unless marked)
- **Universal saturation / transfer theorems are false** (rank-5 degree-8 witness, rank-6 witness; rank-8 failure of simultaneous saturation is reported, not reproduced). Intra-rank propagation "first row zero ⇒ penultimate row constant" fails for general polynomials of the right degree and symmetry (rank-5 and rank-6 witnesses), even retaining all non-diameter chord factors.
- **Representation theory / harmonicity / symmetry alone cannot work** (cyclic sum of 5-variable Vandermondes; matrix A singular mod 43, 191, 1283 at rank 6 while b_6 ∉ ker).
- **The consecutive margins 2, …, m must be used:** arbitrary margins fail (κ({2,7},{2,7}) = −19; U = {13,14,15,16} gives two coordinates vanishing mod 53).
- **A single coefficient, two coefficients, or the last two coordinates do not suffice:** c_{7,1} = −966 = −2·3·7·23; shifted margins; rank 13 last two coordinates vanish mod 19.
- **The recursion is exact but sign-cancelling:** the diagonal merge recurrence lands on non-consecutive exponent sets; the collision recurrence and the open-path descent need a compatibility between vertex-symmetric multiplication and two-root projection that has not been proved; the prefix exterior vectors are not decomposable (Plücker obstruction above), so determinantal closure is unavailable; the identity-matching term is cancelled by other matchings (m = 3: 2(z²−1) − 3(z²−1) = 1 − z²).

### 27.5 Honest bottom line
No proof of Graham's conjecture and no counterexample. We have a verified chain reducing the conjecture to (★) and a large toolkit for computing and structurally describing the polynomials in (★). The finite-characteristic gap is closed only for |A| ≤ 15 (and p ≤ 43), plus whatever the asymptotic literature covers for large p. Closing (★) requires a new noncancellation idea; the evidence (contents only ever 2^a3^b) is suggestive but is not a proof.

---

## 28. Why a one-vertex induction cannot close the binary certificate (2026-11-29)

**Setting.** R_{q+2}(a,b) = B_q(−u,0;a,b) + u A_q(−u,0;a,b), u = a+b, where A_q, B_q are the full-column and almost-full-column Schur sectors of the lower second moment G_{q,2}(T;X) (§27, Section 5 of that report). An induction that recovers A_q, B_q from the preceding one-vertex moment G_{q,1}(t;X) = S_X L_q(t;X) alone would need the sectors to be determined by Schur branching, homogeneity, divisibility by S_X, reflection covariance, and the leading-coefficient identity t_1^{q−1}G_{q,2}(t_1,t_2;X) = G_{q,1}(t_2;X).

**Schur-slice flexibility (extraction formulas computed, q = 3..8).** Perturb G_{q,2} by P(X) = S_X s_λ(X), independent of the extra vertices (so the preceding one-vertex moment is untouched), with |λ| = 2q − 3. After the complementary-root substitution the effect on the binary certificate is E(P) = [z^{q−1}] (a+b+z) s_μ(a,b,z), μ = λ′. Verified by explicit Jacobi–Trudi/Pieri computation:
- μ = (q−2, r, q−1−r), ⌈(q−1)/2⌉ ≤ r ≤ q−2: **E(P) = s_{(r,q−1−r)}(a,b)**;
- μ = (q−1, q−2, 0): **E(P) = 2s_{(q−1)} + 2s_{(q−2,1)}**.
These vectors span the whole space of binary symmetric polynomials of degree q−1 (⌊(q−1)/2⌋ + 1 Schur functions; the factor 2 is invertible in odd characteristic). Hence the listed structural constraints leave the binary certificate completely free: one can change R_{q+2} by an arbitrary symmetric polynomial of degree q − 1 while keeping the preceding one-vertex packet and every listed identity. (That the perturbation is independent of the extra vertices, divisible by S, and homogeneous of the right degree is immediate; reflection covariance and the exact class of such perturbations in the true moment hierarchy are as stated in the report and were not re-derived.)

**Worked example (checked).** q = 4 (rank 6): R_6 = 28a³ + 60a²b + 60ab² + 28b³ = 28s_{(3)} + 32s_{(2,1)}, R_5 = −4(a+b)² (both reproduced from the exact packets). With E(S_X s_{(3,2)}) = s_{(2,1)} (μ = (2,2,1)) and E(S_X s_{(2,2,1)}) = 2s_{(3)} + 2s_{(2,1)} (μ = (3,2,0)), replacing G_{4,2} by G_{4,2} − 14P_2 − 4P_1 makes the extracted certificate zero (s_{(3)}: 28 − 28 = 0; s_{(2,1)}: 32 − 28 − 4 = 0) with the first moment unchanged.

**What this establishes.** It is not a counterexample to (★) (R_m ≢ 0 mod p); it is an obstruction to proving (★) by induction using only the preceding one-vertex certificate and generic structural properties — the same pattern as the earlier failures of universal saturation and intra-rank propagation. The mixed moments M_{q,i}(X) = Alt_X[Δ(0,s_1..s_q)∏_{j<q}(−s_j) e_i(s_1..s_{q−1})]/(Δ(X)∏x_j) carry the information the one-vertex packet loses; the exact identity R_{q+2} = (−1)^q u^{q−1}R_{q+1}(1,0) + (−1)^{q−1} Σ_{i=1}^{q−1} u^{q−1−i} z^{q−1}Ω_3(M_{q,i}) (reported) isolates the known lower-rank contribution from the genuinely new mixed-moment terms (not re-derived here; Ω_3 is the three-root Schur projection). The report's rank-17 observation (all three natural specialisations of R_{17}(1,b) vanish mod 47 while the polynomial does not) was not reproduced; I have no access to the rank-17 packet here.

**Status.** Unchanged: (★) is open. A proof must control the collective arithmetic of the mixed moments M_{q,i} using something specific to the signed prefix determinant (Witt-differential insertion identities are the candidate), not just Schur, symmetry, homogeneity and reflection structure.

---

## 29. Modular height barrier and the midpoint (rank-halving) identity (2026-11-30)

**Signed-height recurrence.** F(A,I) = Σ_{i∈I,a∈A} (−1)^{pos(i)+pos(a)} w_{a,i}(g,h) F(A∖a, I∖i), h = ΣI − ΣA (current height), g = h − i + a (height before the last step), w_{a,i}(g,h) = C(g+i,i) − C(h,i), negative heights contributing 0 (this is the walk DP of §22; F = κ with the first argument the x-exponents).

**Height barrier (computed + proof re-read).** If all exponents lie in {1..p−1}, every upward step from g < p to h ≥ p has weight ≡ 0 (mod p): by Lucas, with p ≤ h < g+i < 2p, C(g+i,i) ≡ C(g+i−p, i) = 0 because g+i−p < i, and C(h,i) ≡ C(h−p,i) = 0 because h−p < i. Verified exhaustively for p = 5, 7, 11, 13 (10, 35, 165, 286 crossings with all i, a ∈ [1,p−1]): no weight with a crossing is nonzero mod p. Hence modulo p the recurrence is exactly the recurrence restricted to heights 0..p−1 (the report's p-adic strengthening, higher powers of p for higher multiples, was not tested).

**Reversed-step identity (computed, exact).** For h = g + i − a, w = C(g+i,i) − C(h,i) and w′ = C(h+a,a) − C(g,a) satisfy w·g!·i! = h!·a!·w′ (since g+i = h+a). Verified for g ≤ 14, i, a ≤ 8. It telescopes along a walk.

**Midpoint (rank-halving) identity (computed).** For equal-weight sets A, I and a split A = A_1 ⊔ A_2, I = I_1 ⊔ I_2 with |A_1| = |I_1| = k and h = ΣI_1 − ΣA_1 ≥ 0:
K(A,I) = Σ ε(A_1,A_2)ε(I_1,I_2) · (∏_{a∈A_2} a!)/(h! ∏_{i∈I_2} i!) · F(A_1,I_1) F(I_2,A_2),
ε = sign of the shuffle that sorts the concatenation. **Verified over ℚ (all heights, exact rationals) on 32 random cases with r = 2..5 and every split size k = 1..r−1: 0 mismatches.** Modulo p with the barrier restriction (0 ≤ h < p, all exponents in 1..p−1): 26 cases at p = 7 and 14 cases at p = 11, 0 mismatches, including cases where terms with h ≥ p were dropped (3 and 6 respectively). So a rank-r coefficient is a bilinear pairing of two half-rank walk packets with no factorial divisible by p. The identity is an exact rational identity valid at any split size, not only k = ⌊r/2⌋.

**Two-hole sets and the coefficient transform (computed, m = 3..10).** With U = {2..m}, r = m − 1, J_j = {1..m+1} ∖ {j+1, m+1−j} (so J_j = A_{1,j+1} and k_j = K(U,J_j) = κ(U,J_j) = q_{m,1,j+1} of §26):
u²R_m(a,b) = −Σ_{j=0}^{⌊r/2⌋} k_j v^j h_{r−2j}(a,b), u = a+b, v = ab,
and, expanding h_n = Σ_ℓ (−1)^ℓ C(n−ℓ,ℓ) u^{n−2ℓ}v^ℓ, the coefficient of u^{r−2−2ℓ}v^ℓ in R_m is C_{m,ℓ} = −Σ_{j=0}^ℓ (−1)^{ℓ−j} C(r−ℓ−j, ℓ−j) k_j. Verified for m = 3..10 including divisibility of the sum by u². **m = 7:** k = (966, 3430, 4650, 2186) gives R_7 = −966u⁴ + 1400u²v − 156v² exactly as reported (A_7 = −k_0, B_7 = −156). The transform is integral and unitriangular, so content(R_m) = gcd(k_0, …, k_{⌊r/2⌋}); checked: 1, 1, 4, 4, 2, 2, 6, 16 for m = 3..10 (consistent with the R_m contents of §27). For even m the projected-row gcd (r ≥ 2) and content(R_m) can differ by a factor dividing m, as seen at m = 4.

**Not reproduced.** The report's counts (6,562 midpoint checks over several characteristics, 196 vanishing high-height states), its normalisation remark about an older verifier comment (the specific numerical example was lost in transmission), and the p-adic strengthening.

**The remaining obstacle, as the report states it.** Each k_j is a pairing ⟨V_U, W_{J_j}⟩_p of half-rank walk packets indexed by exponent subsets and midpoint heights; the missing theorem is that V_U ∉ (span{W_{J_0}, …, W_{J_{⌊r/2⌋}}})^⊥ for every p > m+1. Nondegeneracy of the ambient pairing does not imply this (isotropic vectors exist over finite fields), so a statement about these specific packets is needed; candidate routes are exterior rank propagation (do the symmetric two-hole packets span a space containing a dual witness?), the truncated Weyl algebra on F_p[t]/(t^p) (the barrier justifies the finite-dimensional representation), and a midpoint-height filtration looking for an extremal height whose component cannot cancel. All three are open; none has been tried beyond the reformulation.

**Status.** New exact tools: a modular truncation theorem and a rational midpoint factorisation, both verified. The open statement is still (★): for p > m+1, R_m (equivalently k_0, …, k_{⌊r/2⌋} jointly) is not ≡ 0 mod p.

---

## 30. Exterior rank descent, surjectivity of the nuisance maps, and the one-hole operator criterion (2026-11-30)

**Exterior rank-descent identity (computed, m = 4, 5, 6, untruncated).** With K_A = Σ_B κ(A,B)e_B (A = vertex exponents, B = edge exponents, positive indices), E the raising derivation (Ee_i = e_{i+1}), U = {2..m}:
K_U = Σ_{a=2}^m (−1)^a E^a(e_0 ∧ K_{U∖a}).
The e_0-components of the right side cancel exactly and the positive part equals K_U. (Mechanism: expand det(s_j^c) along the last vertex S, S^c ↔ E^c, the lower determinant alternated over one more variable ↔ e_0∧.)

**Surjectivity of the nuisance maps (computed).** With T_2(v) = E²(e_0∧E³v), T_3(v) = E³(e_0∧E²v) on Λ^{m−2}V (V = span{e_0..e_{m+1}}, E e_{m+1} = 0), weight w = Σ_{a=2}^m a: the combined image is the whole weight-w part of Λ^{m−1}V, checked over F_p for (m,p) = (5,7), (7,11), (9,11), (10,13), (11,13), (14,17), (15,17) (target dimensions 4, 7, 10, 12, 14, 21, 24). Hence the desired lower row cannot be isolated from the upper row by this linear map alone, as the report states. (The proof via three-variable Schur duals was not re-derived; Smith invariants for the small ranks 5, 6 were not reproduced.)

**Coupled version (computed; sources restricted to positive exponents).** With the exact coupling (7), T̃_2(q) = E²(e_1∧E²q), T̃_3(q′) = E³(e_0∧E³q′), q, q′ in the positive exterior space, weights w−5 and w−6: ranks reproduce the report's table exactly — (m,p) = (5,7): 4, 4, 3; (7,11): 7, 7, 7; (9,11): 10, 10, 9; (10,13): 12, 12, 12; (11,13): 14, 14, 13; (14,17): 21, 21, 21; (15,17): 24, 24, 23; (17,19): 30, 30, 29; (17,23): 30, 30, 30 (columns: weight-space dimension, rank(T_2+T_3), coupled rank). **The coupled image has codimension exactly one precisely when p = m+2, and is everything otherwise** — in all nine tested pairs. (With sources allowed to contain e_0, the coupled image was full even at p = m+2; the positive-exponent restriction is what produces the codimension, because genuine determinant rows have no exponent-zero components.) So even imposing the genuine coupling between the two lower rows leaves enough freedom to cancel the desired certificate; the induction must use more.

**Weyl-operator formulation (computed, m = 3, 4, 5).** With V_p = F_p[x]/(x^p), e_h = x^h/h!, T_{a,i} = [D^a, X^i/i!] (weights C(g+i,i) − C(g+i−a,i), checked in §22; [D,T_{a,i}] = T_{a,i−1}, [X,T_{a,i}] = −aT_{a−1,i} by direct algebra), and W(A,I) = Σ_{σ,τ} sgnσ sgnτ ∏_j T_{a_σ(j), i_τ(j)}:
- W(U,U) is diagonal on e_h with eigenvalue **W_m(h) = Σ_{d=1}^m d·C(h,d−1)·K(J_d,J_d)**, J_d = {1..m}∖{d}: verified exactly for h = 0..7, m = 3, 4, 5, with either product order;
- **W({1..m−1},{1..m−1}) = 0** (the consecutive set starting at 1): verified, eigenvalue 0.
- **Alternation identity (11):** Alt_{S_m}[x_m^d det(s_j^c)_{j≤m−1,c∈J_d}] = (−1)^{m−d}K(J_d,J_d)Δ(x)∏x_j: verified at random rational points for all d, m = 3, 4, 5.
So if any K(J_d,J_d) ≢ 0 (mod p), every zero-sum m-set has an ordering with nonzero prefix determinant.

**Observation (new, derived here).** W_m(h) is a polynomial in h of degree ≤ m−1 < p, so it vanishes at every h ∈ F_p iff it is the zero polynomial iff all K(J_d,J_d) ≡ 0. Hence **W(U,U) ≠ 0 over F_p ⇔ some one-hole diagonal coefficient K(J_d,J_d) is nonzero mod p.** The report's "standard polynomial" criterion (12), s_{2m−2}(D²..D^m, X²..X^m) ≠ 0 on F_p[x]/(x^p), is therefore equivalent (via the report's reduction, not re-derived) to non-vanishing of the *diagonal* one-hole packet, a different packet from the boundary vector. Its content (computed): gcd_d K(J_d,J_d) for m = 3..11 = 1, 1, 4, 4, 2, 12, 18, 16, 8 — no prime factor above 3 (single entries do carry large primes: c_{7,1} = K(J_1,J_1) = 966 = 2·3·7·23). K(J_m,J_m) = 0 always (m = 3..8 shown; m = 9..11 consistent with the printed digit counts).

**Not reproduced.** Surjectivity proofs, equation (6)–(7) (explicit common-component decomposition of the two lower rows), the equivalence with the standard polynomial (12) and its Amitsur–Levitzki context, equation (9) (the adjoint-lowering identity; only its consequence (10) was tested), and the 190 modular height configurations.

**Status.** (★) is open. This round adds a clean, exact reformulation (the one-hole diagonal packet / the operator W(U,U), i.e. the polynomial W_m(h)), additional obstructions to rank-descent induction (surjectivity and the p = m+2 codimension-one phenomenon), and verified supporting identities. A uniform proof that gcd_d K(J_d,J_d) has no prime factor > m+1 (equivalently that W_m ≢ 0 as a polynomial over F_p) is still missing.

---

## 31. Experiment: how small a subpacket of the diagonal one-hole packet certifies (2026-11-30)

**Question.** By §30, W(U,U) ≢ 0 over F_p ⇔ some K(J_d,J_d) ≢ 0 (mod p), where W_m(h) = Σ_d d·C(h,d−1)·K(J_d,J_d) is its eigenvalue on e_h. Evaluating at h = 0 and h = 1 gives W_m(0) = K(J_1,J_1) and W_m(1) = K(J_1,J_1) + 2K(J_2,J_2); so for odd p the pair (K(J_1,J_1), K(J_2,J_2)) vanishes mod p iff W(U,U) annihilates both e_0 = 1 and e_1 = x. Is that two-entry subpacket already certifying (no prime p > m+1 divides both)?

**Result (computed, m = 3..11; exact via the signed-walk DP; log `experiments/linear_alternation/witness_search_out.txt`).**

| m | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|
| gcd(K(J_1,J_1), K(J_2,J_2)) | 1 | 1 | 4 | 4 | 2 | 12 | 18 | 16 | 8 |
| gcd of first three entries | 1 | 1 | 4 | 4 | 2 | 12 | 18 | 16 | 8 |
| full gcd over d (§30) | 1 | 1 | 4 | 4 | 2 | 12 | 18 | 16 | 8 |
| primes > m+1 dividing K(J_1,J_1) alone | – | – | – | – | 23 | 30539 | 9989341 | 21966239 | 3019, 13647452681 |

So through rank 11 **the first two entries already carry the whole content** (no prime factor above 3 in any of them), while the first entry alone fails at ranks 7–11 (c_{m,1} = K(J_1,J_1) has large prime factors 23, 30539, 9989341, 21966239, 3019, 13647452681). For every prime p with m+1 < p ≤ 2000 the smallest index d with K(J_d,J_d) ≢ 0 (mod p) is d = 1 except at m = 7, p = 23, where d = 2 is needed (checked for m = 3..11). Rank 12 was still running when this was written.

**What this is and is not.** It is exploratory evidence for a narrower target than the full packet: "W(U,U) does not kill both 1 and x modulo any prime p > m+1", equivalently gcd(K(J_1,J_1), K(J_2,J_2)) has no prime factor > m+1 (for p odd). It is **not** a proof, and two-coefficient shortcuts have failed before in neighbouring settings (shifted margins {13..16}; the last two coordinates of the projected Witt packet at rank 13 vanish mod 19). Here the two entries are the first two (not the last two), the margins are consecutive from 2, and the data stop at m = 11, so no extrapolation is justified. A proof would need to show directly that W(U,U)·1 and W(U,U)·x cannot both vanish in F_p[x]/(x^p) — an explicit pair of vacuum-type matrix elements of the alternating commutator product, which is a smaller object than the whole operator.

---

## 32. The sparse cyclic difference operator and the reciprocity criterion (2026-11-30)

**Setting.** r = m−1, U = {2..m}, w = ΣU, p > m+1 prime. W(U,U) is the alternating commutator product of §30; its eigenvalue on e_h is W_m(h) = Σ_d d·C(h,d−1)·K(J_d,J_d). The report replaces the dense staircase matrix B (B_ij = 1 for i ≤ j, −1 for i > j; symmetric ordering e^{uD}e^{vX} = e^{uv/2}e^{uD+vX}) by its sparse inverse.

**Sparse inverse (computed).** With B_θ = B + θ·11ᵀ and λ = (1−θ)/(1+θ): B_θ⁻¹ = ½C_λ, C_λ = 1 on the diagonal, −1 on the superdiagonal, last row (λ, 0, …, 0, 1), and det B_θ = 2^{r−1}(1+θ). Verified exactly for r = 2..7 and five values of θ.

**Complementary-exponent duality (computed).** Define c_T(J) = [t^J] Alt_t Δ_J(Tt) in F_p[t_1..t_r]/(t_i^p), J ⊆ {0..p−1} increasing, J^∨ = {p−1−j} (sorted). Then c_T(J) = det(T)^{p−1} c_{T^{−1}}(J^∨). Verified on 36 random (T,J) pairs at p = 5, 7 with r = 2, 3 (no mismatches; most values nonzero). This pins down the reading of the report's notation (coefficient of t^J in the alternation).

**Main equivalence (computed, 7 cases).** With A = U^∨ = {p−m−1..p−3} (size r), f_{m,p}(λ) = c_{C_λ}(A) (degree ≤ p−3) and ε = (−1)^{r+w}:
Φ(θ) := (1+θ)^{p−1} f(λ) + ε(1−θ)^{p−1} f(1/λ) = Σ_{d=1}^m d·K(J_d,J_d)·((θ−1)/2)^{d−1} (mod p).
Checked for (m,p) = (3,5), (3,7), (3,11), (4,7), (4,11), (4,13), (5,7) at every θ ∈ F_p∖{±1} (λ ≠ 0): the two sides agree **exactly (ratio 1)**, with many nonzero values. Hence W(U,U) ≠ 0 over F_p ⇔ f_{m,p}(λ) + ελ^{p−1}f_{m,p}(1/λ) ≢ 0 (the report's theorem (3)), at least in these cases.

**Componentwise structure (computed over Z).** Writing f_A = Σ_{b∈A} f_{A,b} (terms whose last-row exponent is b; each of degree ≤ b):
- Reciprocity (6): f_{A,b}(λ) = (−1)^{r−1+L−b} λ^b f_{A,b}(1/λ), L = ΣA: **37 (A,b) cases, 0 mismatches** (35 nontrivial; sets A of sizes 3–5 with entries ≤ 7, including 0).
- Rank-lowering (5): [λ^M]f_A = (−1)^{r−1+L−M} f_{A∖{M}}(0), M = max A: 11 sets, 0 mismatches.
- Consequently G_{m,p}(λ) = f + ελ^{p−1}f(1/λ) = Σ_b (1 − (−λ)^{p−1−b}) f_{A,b}(λ) (algebra: ε(−1)^{r−1+L−b} = −(−1)^b since L ≡ w mod 2).

**Abstract cancellation model (arithmetic checked).** F_M = (1+λ³)(1 − ελ^{p−6}), F_{M−1} = −(1−λ²)(1 − ελ^{p−6}) have the right degrees (M = p−3), F_M(0) = 1, satisfy the reciprocity signs, and (1−λ²)F_M + (1+λ³)F_{M−1} = 0. So reciprocity plus the extreme-coefficient identity cannot by themselves force nonvanishing; a proof must use further relations among the genuine flow components. (These are abstract polynomials, not determinant coefficients.)

**Centered eigenvalue polynomial (computed, m = 3..11).** W_m(−h−1) = ±W_m(h) as polynomials, signs −, +, +, −, −, +, +, −, − for m = 3..11 (period 4); in the centered variable z = 2h+1, W_m is even or odd. The two highest nonzero coefficients (denominators cleared) have no prime factor > m+1 for every m = 3..11; the leading coefficient alone acquires large primes from m = 9 (569 at m = 9, 1974029 at m = 10, 4608319 at m = 11) and cannot be a uniform witness — as reported. Degrees of W_m: 1, 2, 2, 3, 5, 6, 6, 7, 9 (m = 3..11).

**Diagonal one-hole contents.** gcd_d K(J_d,J_d), m = 3..12: 1, 1, 4, 4, 2, 12, 18, 16, 8, 16 (rank 12 now computed here: 16; the first two entries again carry the whole content, and K(J_1,J_1) alone has the large prime factors 29 and 12953077208391719881 at m = 12, with witness index 2 at p = 29). The report lists 8, 32, 32 for ranks 13, 14, 15; not recomputed.

**Not reproduced.** The proofs of the sparse-flow rank-lowering identity and of the Fourier-automorphism symmetry (the symmetry itself was verified numerically above); the exact normalisation relating Φ to the standard polynomial (we verified the identity against W_m(h) directly); eq. (8)/(9) in the lost-symbol form; the counts of 90 + 374 identity checks; ranks 13–15 gcds.

**Status.** The conjecture (★) is unchanged and open. New exact facts: the dense Weyl calculation is equivalent to the sparse cyclic polynomial f_{m,p} and a reciprocity-failure statement, with an explicit rank-lowering identity and component-wise reciprocity; and an explicit abstract model shows these structures alone do not force nonvanishing. The remaining task is a joint relation among the flow components f_{A,b}, b ∈ A, specific to the genuine determinant, that rules out Σ_b(1 − (−λ)^{p−1−b})f_{A,b} ≡ 0 — still missing.

---

## 33. Singular-point multiplicity, a sharper cancellation obstruction, and the multivariate flow lemma (2026-12-01)

This round is mostly a strategy memo; the statements below were checkable and were checked.

**t-form of the eigenvalue polynomial (computed).** Put H_{m,p}(t) = G_{m,p}(−t), G = f_{m,p}(λ) + ελ^{p−1}f_{m,p}(1/λ) (§32). Then
H_{m,p}(t) = Σ_{h=0}^{p−1} W_m(h)t^h = Σ_{d=1}^m d·κ_{m,d}·t^{d−1}(1−t)^{p−d} (mod p), κ_{m,d} = K(J_d,J_d).
The binomial-sum identity Σ_{h<p} C(h,k)t^h ≡ t^k(1−t)^{p−1−k} (mod p) holds for all k < p at p = 5, 7, 11, 13; and G(−t) (computed from the sparse cyclic polynomial of §32) equals the right-hand side at every nonzero t ∈ F_p for (m,p) = (3,7), (4,11), (4,13), (5,7). Since the d-th summand vanishes to order exactly p−d at t = 1 and d < p, **ord_{t=1} H_{m,p} = p − max{d : κ_{m,d} ≢ 0 (mod p)}**, so (T) is equivalent to a bound on the multiplicity of the root t = 1 of the genuine cyclic-flow polynomial (this is the setting where C_λ degenerates to the rank-(r−1) cyclic difference matrix with kernel spanned by the all-ones vector).

**Sharper abstract-cancellation theorem (computed).** Let P_n^η = {q : deg q ≤ n, q(t) = η t^n q(1/t)}, N = p−1, and let g_2 ∈ P_{N−2}^{−ε}, g_3 ∈ P_{N−3}^{−ε}. The map (g_2,g_3) ↦ (1−t²)g_2 + (1−t³)g_3 into P_N^ε has image exactly {H ∈ P_N^ε : H(1) = 0}: verified over ℚ by rank for N = 4..14 and both signs (image dimension equals dim P_N^ε minus the one condition for ε = +1, and equals dim P_N^{−1} for ε = −1, where H(1) = 0 is automatic); the image lies in the target by direct reciprocity check, so equal dimension means equality. The kernel contains (g_2,g_3) = ((1+t+t²)q, −(1+t)q) since (1−t²)(1+t+t²) = (1−t³)(1+t) (checked). **Consequence:** two abstract reciprocal components suffice to cancel every other component; a proof of (T) cannot rest on degree bounds, componentwise reciprocity, a nonzero extreme coefficient, or the known parity/vanishing constraints alone.

**Multivariate flow polynomial and the diagonal-flow lemma (computed).** F_A(t_1..t_r) = [x^A] Alt_x det((x_i − t_i x_{i+1})^{a_j}), x_{r+1} = x_1. Verified by direct expansion on A = (2,3,5), (1,3,4), (2,4,5), (1,2,3,4), (2,3,4,6) and every 0 ≤ k ≤ min A:
[t_1^k⋯t_r^k] F_A = (−1)^{rk} r! ∏_{a∈A} C(a,k),
nonzero mod p for p > max A (elementary: equal transfers force the two exponent permutations to coincide). **Caveat (mine):** the univariate polynomial f_A(λ) is the specialisation t_i = 1 (i < r), t_r = −λ, which sums *all* flow monomials with weights; the diagonal coefficients are single terms among many, so their nonvanishing does not by itself constrain f_A. The "projection faithfulness" the memo proposes (vanishing of the reciprocal univariate projection forces a diagonal-flow coefficient to vanish) is exactly the unproved step and, as stated, would need an argument that recovers an individual coefficient from a sum of weighted ones.

**Shifted families.** The rank-lowering identity applied to A = {p−m−1..p−3} removes its maximum; complementing again gives {3..m}, not {2..m−1}. So the natural induction passes through shifted intervals U_{r,c} = {c, …, c+r−1} (and probably holed sets), not through the preceding instance of the target.

**Not checked.** The parity/multiplicity table (lost in transmission); the symplectic-automorphism and sl_2 arguments; the claimed relevance of Dzhumadil'daev–Yeliussizov path decompositions (not read); the comparison with the ProofAtlas program.

**Status.** (★)/(T) remains open. Verified new facts: the t-form identity and multiplicity formula, the exact image theorem for two reciprocal components, and the diagonal-flow lemma. Still missing: a joint relation among the genuine flow components (or a faithfulness statement linking the univariate projection to the multivariate polynomial) that rules out ord_{t=1}H_{m,p} = p.

---

## 34. Attempt to close the gap: two structural searches, both negative (2026-12-01)

**Search 1 — cross-rank structure of the eigenvalue polynomials W_m (computed, m = 3..11).** In the centered variable z = 2h+1, with W_m(h) = Σ_d d·C(h,d−1)·κ_{m,d} (exact):
W_3 = z; W_4 = (3z²+1)/4; W_5 = 3z²+1 = 4·W_4; W_6 ∝ z(5z²−26); W_7 ∝ z(21z⁴ − 17330z² + 63677); W_8 ∝ 147z⁶ − 533645z⁴ + 17803649z² + 6183801; W_9 ∝ 111524z⁶ − 116873785z⁴ + 2923472606z² + 1029196599; W_10, W_11 odd in z with coefficients up to 10²¹.
The relation W_5 = 4W_4 is a small-rank coincidence. For m ≥ 6 the only common factor between any two of these polynomials (checked for all pairs m, m−s, s ≤ 4, by exact polynomial gcd and division) is z, which comes from parity (odd-type ranks), so there is **no cross-rank factorisation or recursion** between the W_m. The hope that the polynomials build on each other (which would have given an induction) is false.

**Search 2 — the shifted intervals produced by the rank-lowering identity (computed).** Let D(r,c) = κ(I_{r,c}, I_{r,c}), I_{r,c} = {c, …, c+r−1}. Exact finite-difference analysis:
- r = 2: D = 1 − c (degree 1; agrees with κ({a,b},{a,b}) = 2 − C(b,a) at b = a+1).
- r = 3: D = −c⁴/4 + … (degree 4 in c, fourth difference constant −6 on 15 data points; values 0, 1, −6, −36, −110, −255, −504, −896, …).
- r = 4: degree 10 in c (15 data points, differences of order 11 vanish).
- Degrees 1, 4, 10 = C(r+1,3) (r = 2, 3, 4); r = 5 not resolved with 12 points (degree ≥ 11, presumably 20).
- D(r,1) = 0 (the known vanishing for the interval starting at 1) and D(r,c) ≠ 0 for 2 ≤ c ≤ 14 (r = 2..4).
- The values at c = 2..8 carry large primes with no product pattern (e.g. D(4,4) = 2·397, D(4,7) = 2²·3·7·7901, D(5,3) = 2²·569, D(5,7) = 2²·3·7²·18502153), so there is **no closed product formula** in c.
So the family needed for an induction through shifted intervals consists of values of explicit polynomials in c of degree C(r+1,3) with huge, structureless coefficients. That is consistent with the earlier picture: the individual coefficients are not controllable, and only the collective content (gcd over d) behaves.

**Honest conclusion.** The conjecture (★) remains open. Nothing found here, or in any earlier section, proves that the content of the diagonal one-hole packet (equivalently R_m, equivalently W_m ≢ 0 mod p) has no prime factor above m+1. What the programme has produced is (i) a chain of exact reductions to this one arithmetic statement, (ii) several equivalent finite formulations (binary polynomials R_m, V_m; the diagonal one-hole packet; the Weyl operator W(U,U); the sparse cyclic polynomial; the multiplicity of a root at t = 1), (iii) extensive verified numerical evidence (only the primes 2 and 3 ever occur, through rank 12–13 verified here and 17 reported), and (iv) a catalogue of proof strategies that are *provably insufficient* (universal saturation, intra-rank propagation, one-vertex induction, reciprocity plus degree bounds, linear rank descent, cross-rank factorisation). Closing the gap requires a genuinely new ingredient specific to the signed alternating structure of these determinants.

---

## 35. The deformed exterior algebra, the hypersurface F_m, and rank lifting with at most one exceptional parameter (2026-12-01)

**The algebra (computed).** Odd generators ξ_1..ξ_m, η_1..η_m, tensored with the normally ordered Weyl algebra ([D,X] = 1); u_k = Σ_{i≥k} ξ_i X^{i−k}/(i−k)!, v_k = Σ_{a≥k} η_a D^{a−k}/(a−k)!, Z_m(c) = Σ_k c_k u_k v_k, F_m(c) = top (ξ_1⋯ξ_mη_1⋯η_m) coefficient of Z_m(c)^m. Verified exactly (rational arithmetic, symbolic Weyl normal ordering):
- cross-relation (1): v_k u_l = −Σ_{s≥0} u_{l+s}v_{k+s}/s! (m = 3, all k, l);
- expansion (2): Z_m(c*) = Σ_{i,a} ξ_iη_a [D^a/a!, X^i/i!] at c* = (1/k!) (m = 3, 4);
- **the top coefficient is always a pure scalar** (no X^iD^j with (i,j) ≠ (0,0)), so F_m is an ordinary polynomial; F_2 = c_1(c_1−2c_2), F_3 = −(3/2)c_1(c_1−2c_2)(c_2−2c_3), F_4 = (1/3)c_1(c_2−2c_3)(c_1² − 3c_1c_2 − 6c_1c_3 + 18c_1c_4 + 18c_2c_3 − 36c_2c_4) all reproduced at random rational points;
- cyclicity τ(fg) = τ(gf) for even elements (16 random trials, m = 3, 4; all equal);
- gradient formula (5): ∂F_m/∂c_d = m·τ(u_dv_d Z^{m−1}), checked against exact derivatives (m = 3, 4);
- **recursion (9):** F_m(c_1..c_m) = F_m(c_1..c_{m−1}, 0) + (−1)^{m−1} m c_m F_{m−1}(c_1..c_{m−1}) (m = 3, 4, 5);
- F_m(c*) = 0 for m = 2..7.

**Factorial-point gradients (computed; primitive integer vectors, m = 2..7).** ∇F_m(c*) ∝ (1,−2); (−1,2,0); (1,−6,12,0); (1,−6,12,0,0); (−7,−26,240,−480,0,0); (483,3314,−24840,41280,50400,−100800,0); each has content 1 over ℤ[1/m!] (the scaled integer vector has gcd 1), so ∇F_m(c*) ≢ 0 modulo every prime p > m+1 for m ≤ 7 — consistent with (7)–(8) and with T_m ≠ 0.

**Rank lifting (consequence of (9); computed).** With c′ = (1/k!)_{k<m} and t the last parameter: ∇F_m(c′,t) = (ℓ_m + (−1)^{m−1} m t·g_{m−1}, 0), ℓ_m = ∇L_m(c′), g_{m−1} = ∇F_{m−1}(c′). Verified for m = 3..8 (including the last component and F_m(c′,t) constant in t). Exceptional t (where the gradient vanishes) exists only if ℓ_m ∥ g_{m−1}. **Computed:**

| m | ℓ_m ∥ g_{m−1}? | gcd of 2×2 minors of (ℓ_m, g_{m−1}) | exceptional t | factorial value 1/m! |
|---|---|---|---|---|
| 3 | yes (ℓ = −¾·g) | – | t₀ = 1/4 | 1/6 |
| 4 | no | 1 | none | – |
| 5 | yes (ℓ_5 = 0) | – | t₀ = 0 | 1/120 |
| 6 | no | 1 | none | – |
| 7 | no | 7 | none | – |
| 8 | no | 1 | none | – |

So in every case computed the factorial parameter is not exceptional (at m = 3, 5 an exceptional value exists but differs from 1/m!; at m = 4, 6, 7, 8 there is none, and the minor gcds 1, 1, 7, 1 have no prime factor above m+1). This is exactly the "leakage" condition (11) of the report, ℓ_m ≠ ((−1)^m/(m−1)!)g_{m−1}, evidenced here for m ≤ 8; it is equivalent to ∇F_m(c*) ≠ 0 and hence to T_m ≠ 0 (Theorem 1), so proving it is the original problem again (the rank-lifting theorem itself, "all but at most one t is smooth if rank m−1 is smooth", is rigorous and verified, but does not exclude t = 1/m!).

**Gauge counterexample (computed).** p = 7, A = {4,5}: f_1(t) = F_A(1,t) ≡ t + 3t² + 6t³ + 3t⁴ + t⁵; its reciprocal antisymmetric projection f_1(t) − t⁶f_1(1/t) vanishes identically; in the gauge z = (1,4) (t_1 = z_1/z_2, t_2 = t z_2/z_1) the projection equals 5 + 3t + 4t⁵ + 2t⁶ ≠ 0 — reproduced exactly. So vanishing of the identity-gauge reciprocal projection does not force vanishing of other gauges for A = {4,5} (a consecutive set starting at 4, not the shifted target set). The character-orthogonality averaging formula (12), f̄(t) = r!Σ_k (−1)^{rk}(∏_{a∈A}C(a,k))t^k, is consistent with the diagonal-flow lemma verified in §33 (not separately recomputed).

**Individual-pattern identities (computed).** (13): P_r({0}∪A, {0}∪B) = S_{r−1}(A,B) for the D-first alternating pattern P and S = P + (−1)^rQ (Q = X-first): verified on three cases (r = 3, 3, 4). (15): if S_{m−2}({2..m−1},{2..m−1}) = Σ a_kX^kD^k then P_{m−1}({1..m−1},{1..m−1}) = Σ_k a_k/(k+1)² X^{k+1}D^{k+1}: verified for m = 4, 5 (all ratios exactly 1).

**Not reproduced.** The hypersurface-smoothness equivalence proof details beyond the consistency checks above, the explicit statement that the full consecutive standard polynomial vanishes for the scalar argument, the counts "rank-16 gcd(κ_{16,1}, κ_{16,2}) = 96", and the lost gradient table (our primitive gradient vectors are listed above for m ≤ 7).

**Status.** (★) is unchanged and open. New exact structure: a single-element nilpotence formulation (Z_m(c*)^{m−1} = 0), the hypersurface F_m with the exact recursion (9), and the leakage condition (11); in all computed ranks (m ≤ 8) the factorial point is smooth, with no exceptional parameter at all for m = 4, 6, 7, 8. A proof of (11) in general would complete the induction; it is the same arithmetic content as before.

---

## 36. Removing the lowest generator pair: Bernoulli extension and the four-component recurrence (2026-12-01)

**Setting.** In the deformed exterior algebra of §35 (Z_m = Σ u_iv_i/i!, with Z_m^{m−1} ≠ 0 ⇔ T_m ≠ 0), put P = u_1, Q = v_1, n = m−1, U_j = u_{j+1}, V_j = v_{j+1} (the copy of the rank-n algebra), C = Z_n = Σ_{j=1}^n U_jV_j/j!, B = Σ_j U_jV_j/(j+1)!.

**Exact structure (computed, m = 3, 4, 5).**
- PQ + QP = −C, P² = Q² = 0, [P,C] = [Q,C] = 0, Z_m = PQ + B.
- S = PQ + ½C satisfies S² = ¼C².
- **Bernoulli rank extension (3):** B − ½C = −Σ_{k≥1} (B_{2k}/(2k)!) L^{2k−1}C, L(U_iV_j) = U_{i+1}V_{j+1}. Verified in the algebra (and by hand: the coefficient identity is Σ_{r=0}^i C(i+1,r)B_r = 0), so Z_m = S − (1/12)Z_{m−2}^{shifted} + (1/720)Z_{m−4}^{shifted} − …

**Four-component recurrence (computed, m = 3..6).** Writing Z_m^k = A_k + PU_k + V_kQ + PH_kQ (A_k, H_k even; U_k, V_k odd; all in the lower-rank algebra) with the super-derivations δ_P = [P,·]_super, δ_Q = [Q,·]_super:
A_{k+1} = A_kB + V_k δ_QB, U_{k+1} = U_kB + H_k δ_QB, V_{k+1} = −δ_PA_k + V_k(B−C), H_{k+1} = A_k + δ_PU_k + H_k(B−C), with A_0 = 1, U_0 = V_0 = H_0 = 0.
Verified by rebuilding Z_m^k = A_k + PU_k + V_kQ + PH_kQ from the recursion and comparing with direct multiplication in the full algebra: **exact for every k = 0..m−1 at m = 3, 4, 5, 6**. Consequences checked: H_1 = 1, H_2 = 2B − C, H_3 = 3B² − 2BC − CB + C² + δ_Pδ_QB (m ≥ 4), and Z_m^{m−1} ≠ 0 together with H_{m−1} ≠ 0 at each rank. (With the Bernoulli correction switched off, B = C/2: H_n^{(0)} = 2^{1−n}C^{n−1} for n odd and 0 for n even, from S² = C²/4, so the odd and even rank inductions behave differently.)

**Boundary identity (12) (computed).** For Y = u_{m−1}v_{m−1} + ½u_mv_m: Y² = 0 and Y·f·Y = u_{m−1}u_mv_{m−1}v_m E_uE_v f for f = u_av_b, all a, b (m = 4: 16 cases, m = 5: 25 cases, no mismatch).

**New exact numerical identity (computed, m = 3..11).** Σ_{d=1}^m (−1)^{d−1} κ_{m,d} = 0 (equivalently W_m(−1) = (−1)^{...}·…; it is identity (6) of the report), i.e. the one-hole diagonal coefficients satisfy one fixed alternating linear relation at every rank tested.

**Adjacent-gradient transversality table (computed; exact match with the report).** With G_{m,d} = Σ_{e≥d} (−1)^{e−d}(e!/(e−d)!) κ_{m,e}, the gcd of all 2×2 minors of (G_m, G_{m−1} padded with 0): m = 4: 4; 5: 0 (parallel); 6: 64; 7: 2240; 8: 192; 9: 3024; 10: 9216; 11: 2816. Every nonzero gcd has only prime factors ≤ m+1 (2240 = 2⁶·5·7, 3024 = 2⁴·3³·7, 2816 = 2⁸·11). Rank 5 is the genuine exceptional (proportional) case, as reported.

**Centered parameters (algebra).** b_i = Σ_{j≤i} (−1/2)^{i−j}c_j/(i−j)! turns the factorial point into Σ b_it^i = 2sinh(t/2), so b_{2j} = 0 and b_{2j+1} = 1/(2^{2j}(2j+1)!); the Fourier involution then acts by b_i ↦ (−1)^{i+1}b_i. (Consistency of the claimed parity support of the gradient with the eigenvalue parity of §32 was not separately re-derived.)

**Not reproduced.** The proof of the factorization theorem (Z_m^k = A_uι_{u_1}Z_m^k), the lowest-pair detection corollary (7) (only consistent), the marked-moment formula (13) and its vanishing at ranks 6–7, and the recurrence check at ranks 7–8.

**Status and the exact target.** Conjecture (14): in the rank-n algebra, C^{n−1} ≠ 0 ⇒ H_n ≠ 0 (mod every p > n+2), where H_n is produced by the recurrence above with B = (½ − L/12 + L³/720 − …)C. By (9) this is literally the induction step "rank n certificate ⇒ rank n+1 certificate", i.e. the problem is unchanged; what is new is that all interfering terms are now explicit expressions in C, its raising derivation L, and the super-derivations δ_P, δ_Q (δ_P² = δ_Q² = 0, δ_Pδ_Q + δ_Qδ_P = −ad_C). Open.

## 37. Single-transfer operator on the smaller exterior algebra (report of 2026-11-27, late)

Scripts: `experiments/linear_alternation/transfer_checks.py`, `transfer_ops.py`, `transfer_claims.py` (exact rational arithmetic; Phi^{-1} by triangular peeling on the (0,0) Weyl coefficient).

**Reproduced (exact, n = 2..5, i.e. algebra ranks m = 3..6 for the identities; n = 3..5 for the operator claims):**
- Component reconstruction (Thm 1): U_k = R_v H_k, V_k = R_u H_k, A_k = (R_uR_v + K) H_k, with E^s the s-th power of the raising derivation and ordinary exterior wedge. The wrong-order variants fail where the test is non-degenerate (k = 2, 3), so the formulas are pinned down.
- Transfer identity: T(f) = (R_u + delta_P)R_v f + K f + f*(B - C) satisfies T(H_k) = H_{k+1} for all k (n up to 5). So H_k = T^{k-1}(1).
- T preserves the balanced grading B_{n,k} -> B_{n,k+1}.
- Terminal vanishing (6): T(B_{n,n-1}) = 0 (n = 3,4,5).
- Terminal surjectivity (5): rank of T: B_{n,n-2} -> B_{n,n-1} is n-1 = dim M_n and the image has zero e_n row (n = 3,4,5).
- Pivot (8): coefficient of e_{n-1} in T(a_n) equals -C(n,2)/(n+1)! (-1/8, -1/20, -1/72).
- Obstruction example: h = 24U1V1 + 12U2V2 + 5U3V3 has T_3(h) = 0; ker T on B_{3,1} is exactly one-dimensional, spanned by it.
- P_n = T^{n-2}: B_{n,1} -> M_n has rank n-1 and P_n(H_2) != 0, P_n(q_n) != 0 for n = 3,4,5. rank{P(H_2), P(q_n)} = 2, 1, 2 for n = 3, 4, 5 (the n = 4 proportionality matches the report's non-injective rows). Smith invariants of the 2-column map: n=3 {1,16}, n=5 {1,4320} (primes 2,3,5 only).

**Not reproduced:** Smith table for ranks 6-8 (run for n = 6, 7 started, not finished at time of filing); seed rigidity (9) (the discrepancy operator E_n is not defined in the paste, so it cannot be tested as written); the proofs of Thm 1, (5), (6), (8) beyond the small-rank checks.

**Status.** Everything checkable is consistent. The step "P_n(H_2) != 0 mod p for all p > n+1" is the same open statement (14) in a more explicit linear-algebra form; no proof of it, or of Graham's conjecture, is claimed.

**Addendum to §37 (n = 6, 7 finished).** Exact, same checks as n = 3..5: grading, T(B_{n,n-1}) = 0, rank T|B_{n,n-2} = n-1 = dim M_n, rank P_n = n-1, P_n(H_2) and P_n(q_n) nonzero and independent (rank 2). Pivot coefficients -1/336 (n=6) and -1/1920 (n=7) match -C(n,2)/(n+1)!. Smith invariants of [P(H_2)|P(q_n)]: n=6 {1, 4233600}, n=7 {1, 161280}; prime support {2,3,5,7} in both, i.e. only primes <= n+1 (and P_n(H_2) alone has content 1). Ranks 8+ not run. The all-n statement remains open.

## 38. Insertion-kernel form of the transfer and its exterior adjoint (report of 2026-11-27, third round)

Scripts: `experiments/linear_alternation/dual_checks.py`, `fit_kernel.py`, `minor_table.py` (exact rational arithmetic).

**Reproduced:**
- **Insertion form (1)-(3).** T_n = sum_{h,a,b} c_{h,a,b} M_{h-a,h-b} E_u^a E_v^b with M_{ij} = wedge by U_iV_j and the paste's c_{h,0,b}, c_{h,a,b}, matches the transfer T from §37 on every balanced monomial for n = 3, 4, 5. Note: the sum must run over h up to 2n-1 (a, b up to n-1 reaches h > n). A first run with h <= n failed for exactly that reason (residual terms U2V2U4V4 etc.), so the paste's "indices outside the range are zero" is the only truncation.
- **Dual kernel (4)-(6).** D_h(x,y) = C_h(-1-x,-1-y) reproduces d_{h,A,0} = 0 and formulas (5), (6) as a polynomial identity for h = 1..8; the operator built from d satisfies <Tf,g> = <f,T^dagger g> on sampled complementary pairs (n = 3, 4). Hence T^dagger = R_n E_v ((9)) is immediate from (4).
- **Sign property.** Every nonzero d_{h,A,B} has sign (-1)^{h+1} (read off (5), (6)).
- **Kernel counter-example to a first-coordinate argument.** For n = 5 the primitive integral kernel vector of P_n is (1974067200, 957254160, 353244840, 95068908, 17985731), which is (0,4,4,12,3) mod 17, exactly as stated.
- **Minor table.** Large-prime (> n+1) part of the maximal-minor gcd of P_n: n=4: 7; n=5,6,7: 1. Large-prime part of the gcd of 2x2 minors of [P(H_2)|P(q_n)]: n=4: 0 (rank 1); n=5,6,7: 1.

**Not reproduced:** the compatibility equations (7a_1 - 30a_2 + 60a_3 = 1 mod 17 etc.) since the discrepancy operator is not defined in the paste; the claim "the first three compatibility equations suffice for n <= 10"; ranks 10 (the run is cost-prohibitive here); any proof of (12). Ranks 8, 9: see the addendum if present.

**Status.** All checkable identities hold; (12) (injectivity of R(E_v R)^{n-3} on adjacent-index space) is a restatement of the same open noncancellation statement (14). No proof of Graham's conjecture is claimed.

## 39. Attempt on the gap: explicit P_n(H_2), single-coordinate witnesses, kernel vectors (own work, not from a report)

Scripts: `experiments/linear_alternation/ph2_vectors.py`, `dual_orbit.py`, `kernel_vec.py`, `minor_table.py`; output `minor_table_8_9.txt`, `orbit9.txt`.

**Findings (exact):**
- P_n(H_2) in the basis e_1..e_{n-1} for n = 3..7 is computed explicitly (`ph2_vectors.py`). For n = 6, 7 the top two coordinates e_{n-2}, e_{n-1} are clean: numerator +-1, only primes <= n+1, ratio 1:2. Other coordinates carry large primes (13, 1657, 13553, 41, 241, ...).
- The clean pattern does NOT persist. n = 8: the e_{n-1} = e_7 coordinate is exactly 0 and e_6 = -569/3009871872000 (569 prime > n+1). The e_{n-1} coordinate vanishes at n = 4, 5, 8 and is nonzero at n = 3, 6, 7. A fixed-coordinate witness for P_n(H_2) != 0 mod p therefore cannot work uniformly (same lesson as the first-coordinate obstruction of the report).
- Kernel generators of P_n (n = 3..7) have no visible closed form: denominators are 5, 7, 17985731, 431607920920116839023, ... , so a "H_2 is not in the kernel" argument via an explicit kernel is out.
- n = 8 rows of the minor table (exact): large-prime part of the maximal-minor gcd = 1 (full factorization 2^44 3^30 5^17 7^5); of the 2x2 seed-minor gcd = 1 (2^10 3^5 5 7^2). So the compatible-seed injectivity and full rank statements hold for all primes > n+1 through n = 8.

**Status.** This narrows the search (coordinate-wise and kernel-explicit routes are ruled out) but does not close the gap; nothing here proves Graham's conjecture. n = 9 coordinates were still running when filed.

**Addendum to §39 (n = 9 finished).** e_8 coordinate of P_9(H_2) is exactly 0; e_7 = -1075790663/1747555687858176000000 (numerator contains primes > 10). So the top coordinate vanishes at n = 4, 5, 8, 9 and the clean pair of n = 6, 7 does not persist.

## 40. Testing the "two alternating word patterns / roots at both ends" closure idea (own reconstruction)

Source: a screenshot of another model's in-progress claim ("if the standard polynomial vanishes, one pattern must have m roots at each end of the height range, while its degree is at most 2m-2; that forces the pattern to vanish, and inserting two identity exponents recovers the preceding-rank standard polynomial"). No full text was available, so I made the most natural precise version and tested it. Scripts: `experiments/linear_alternation/word_patterns.py`, `word_roots.py`, `word_modp.py`.

**Precise setting.** With c_k = 1/k!, Z_m = sum_{i,a} xi_i eta_a [A_a, B_i], A_a = D^a/a!, B_i = X^i/i!. The balanced coefficient of Z_m^{m-1} at xi_{[m]\d} eta_{[m]\d} is an alternating sum of products of m-1 commutators. Any word with two adjacent B's (or A's) cancels under the alternation (X-powers commute, D-powers commute), so only two patterns survive:
G_d = S_AB + (-1)^{m-1} S_BA, S_AB = sum sgn(s)sgn(t) A_{t1}B_{s1}...A_{tk}B_{sk}, S_BA = same with B A order.
Acting on t^h each is a polynomial in the height h.

**Proved/verified:**
- Only the two alternating patterns survive (argument above; exact check: G_d equals +-the Z^{m-1} coefficient for m = 2,3,4, all d).
- deg S_AB = deg S_BA <= 2m-2 (m <= 5, all d; e.g. m=5: 7,6,5,4,3 for d = 1..5).
- **New exact symmetry:** S_BA(h) = +-S_AB(-1-h) for every m <= 5 and d (the X<->D anti-automorphism). Hence G_d(h) = S_AB(h) +- S_AB(-1-h) is the (anti)symmetrisation of ONE polynomial about h = -1/2, and "G_d = 0 mod p" is equivalent to "S_AB is (anti)symmetric about -1/2 mod p".

**The root-counting step fails.** S_AB is forced to vanish only at h = -1 (from the leftmost D^{t_1}, t_1 >= 1) and, for d = 1, at -2; S_BA mirror-wise at 0 (and 1). Over Q the end-root counts are 1 or 2 for all m <= 5. Mod p (all primes m+1 < p < 40) the counts in the top/bottom m heights are 1-3, never m. Under the hypothesis G = 0, the reflection only transfers these roots to the other end, giving <= 2r roots with r <= 2 (3 at sporadic p), while deg S_AB goes up to 2m-3. So the degree argument has nothing to bite on from m = 3 onward, and the induction is not closed by this mechanism as reconstructed. (Since G_d != 0 mod p in every computed case, the implication "G = 0 => many roots" cannot be refuted by data; it is the proof mechanism that is missing: the patterns themselves do not carry m forced end-roots.)

**Salvageable content.** The reformulation G_d(h) = S(h) +- S(-1-h) is exact and simpler than before: (*) becomes "the single alternating word sum S_AB is not (anti)symmetric about -1/2 modulo p". Not a proof.

## 41. Boundary recurrence report; BUG in the fast insertion routine (correction notice for §38-§39)

**Bug.** `dual_checks.op` (fast insertion-kernel form of T) summed h only up to 2n-1. A derivation power E^a spreads its total raise over several generators, so a (hence h) can exceed that bound at high exterior degree. The routine was validated against the true transfer only for n <= 5. Fixed (h up to n + n^2/4 + 1). With the fix the highest-pair intertwining T_n(f q_n) = -T_{n-1}(f) q_n (sign from moving U_n past V_B) holds exactly on every balanced monomial for n = 5..8; before the fix it failed at n = 7, 8 on degree >= 2 monomials.
**Consequence:** the n = 8, 9 numbers in §38 (n = 8 minor row) and §39 (n = 8, 9 coordinates, "e_{n-1} = 0 at n = 8, 9", the 569 and 1075790663 numerators, n=8 kernel/coordinate statements) were computed with the truncated routine and are WITHDRAWN pending recomputation. n <= 6 results are unaffected; n = 7 Smith data agreed with the independent true-transfer computation of §37. Recomputation (`validate_op.py`, `boundary_recurrence.py`, `minor_table.py 8`, `ph2_vectors.py 9`) is running; results will be appended.

**Report checks (n <= 7, true values):** w_n = T^{n-2}q_n = +-q_n v_{n-1} (sign alternates); block-triangularity (T never removes U_n or V_n) verified n = 4,5,6; the split h_n = j h_{n-1} - (n-1)/(n+1)! q_n and T_{n-1}^{n-2} h_{n-1} = 0 are immediate. Dichotomy: n = 4: v_4 is parallel to w_4 with total scalar 1/30 (unit for p > 5); n = 5, 6, 7: v_n not parallel to w_n, and the gcd of 2x2 minors of [v_n | w_n] has no prime factor > n+2. Note every coordinate e_d (d < n) contains U_nV_n, so both terms of (2) live in the same sector; the sector decomposition does not separate the induction term from the correction. No proof of the induction step.

**§41 update (corrected routine).** Validation: the corrected insertion form agrees with the true transfer on all balanced monomials at n = 6 (119/119) and n = 7 (347/347). Boundary-recurrence dichotomy with the corrected routine: w_n = +-q_n v_{n-1} exactly for n = 4..9 (sign (-1)^n); n = 4 parallel with unit total scalar 1/30; for n = 5..9, v_n is not parallel to w_n and the gcd of the 2x2 minors of [v_n | w_n] has no prime factor > n+2. Hence v_n = T_n^{n-2}(H_2) != 0 mod p for every p > n+2 through n = 9 (exact). Corrected n = 8 minor table and n = 8, 9 coordinates still running.

## 42. Corrected two-pattern analysis: moment theorem (report of 2026-11-27, late) + vacuum test

Scripts: `experiments/linear_alternation/two_pattern_v2.py`, `vacuum.py`. Unnormalised patterns P(A,B) = sum sgn D^a X^b ... (X applied first), Q(A,B) = sum sgn X^b D^a ..., S = P + (-1)^r Q, U = {2..m}.

**Reproduced exactly (m = 3, 4, 5):**
- Degree bounds: deg P_m = deg Q_m <= 2m-2 (4; 5; 7), deg S_m <= m-1 (1; 2; 2).
- Reflection P_m(-h-1) = (-1)^{sum U} Q_m(h).
- Two-identity descent P({0} u A, {0} u B) = +-S(A,B) as operators (tested on t^h, all balanced A, B subsets of {1..m} of size m-2).
- **Moment theorem (3):** Q_m(h) = (-1)^{m-2} sum_{k=2}^{2m-2} M_{m,k} h^(k) (falling factorial), M_{m,k} = sum over i<j, a<b with i+j = a+b = k+1 of (j-i)(b-a) S(A_ij, A_ab)(vacuum), A_ij = {1..m} \ {i,j}. Moments: m=3 {6, 8, 1}; m=4 {-288, -768, -300, -24, 0}; m=5 {-103680, -161280, 72000, 62208, 9408, 384, 0}. M_{m,2} = S({3..m},{3..m})(0) as stated.
- m = 3: S_3 = -24h - 12 and Q_3(0) = Q_3(1) = 0, Q_3(2) = -12 as stated. The displayed P_3, Q_3 in the report have typos (actual P_3 = h^4 + 2h^3 - 7h^2 - 20h - 12, Q_3 = -h^4 - 2h^3 + 7h^2 - 4h).
- Hence the original root-count step is invalid (agrees with §40).

**New consequence and its failure.** Since every term of Q_m has h^(k), k >= 2, Q_m(0) = Q_m(1) = 0, and by reflection the vacuum value S_m(0) = +-Q_m(-1) = +-sum_k (-1)^k k! M_{m,k}. If S_m(0) were always +- a product of primes <= m+1, the conjecture would follow. It is not: S_m(0) = -12, 288, 138240, -696729600 for m = 3..6 (primes <= m+1 only), but S_7(0) = 121147342848000 = 2^17 3^8 5^3 7^2 23. So a single-vacuum witness fails at m = 7, p = 23 (like the fixed-coordinate witnesses of §39).

**Status.** The moment theorem is an exact, useful identity expressing one pattern through rank-(m-1) vacuum coefficients. The remaining statement (S_m = +-Q_m(-h-1) +- Q_m(h) is not identically 0 mod p) is still the open noncancellation problem; no proof.

**§41 recomputation finished (corrected routine; replaces the withdrawn §38/§39 numbers).**
- n = 8 minor table: large-prime (> n+1) part of the maximal-minor gcd of P_8 = 1 (2^44 3^30 5^17 7^5, unchanged); of the 2x2 minors of [P(H_2)|P(q_8)] = 1 (now 2^10 3^2 7^2).
- P_n(H_2) coordinates (`ph2_fixed.txt`): n <= 6 unchanged. n = 7 e_1, e_2 change (65003/210691031040000, -1243/1950842880000; the §39 values 13553/..., -9881/... were wrong), e_3..e_6 unchanged. n = 8: e_7 = 0, e_5 = 569/6019743744000, e_6 = 569/3009871872000 (prime 569 > 9), e_1..e_4 with large primes. n = 9: e_8 = 0, e_6 = -1974029/5461111524556800000, e_7 = 2 e_6.
- So the qualitative conclusions of §39 survive with the corrected numbers: the top coordinate e_{n-1} vanishes at n = 4, 5, 8, 9; the top nonzero pair always has ratio 1:2 but its numerator is not a unit from n = 8 on (569, 1974029). Fixed-coordinate witnesses fail.

## 43. Transfer vectors = diagonal Weyl packets; adjacent-rank minors; three-coefficient target (report of 2026-11-27, late)

Script: `experiments/linear_alternation/packet_checks.py` (kappa via walk DP, cached in `kappa_cache.pkl`; v_n from `ph2_fixed.txt`).

**Reproduced exactly:**
- (1) v_n[j] = c_n (j+1)! kappa_{n+1,j+1} with one constant c_n for all j, n = 3..9 (c_3 = -1/288, c_4 = -1/34560, ...); zero coordinates match kappa_{m,m} = 0.
- kappa_{m,m} = 0 and sum_d (-1)^{d-1} kappa_{m,d} = 0 for all computed m.
- Adjacent-rank minor table (A_n = [kappa_{n+1,d} | kappa_{n,d}], d = 2..n+1): full / first-three-rows gcd = n=5: 32/32, 6: 1120/1120, 7: 48/192, 8: 1512/7560, 9: 576/2880, matching the report; no prime > n+1. n = 4: rank 1 (v_4 = w_4/30).
- Odd-rank factorization (3): gcd of 2x2 minors = content(n+1) * content(n) up to primes <= n+1 at n = 5, 7, 9.
- (4) gcd(kappa_{m,2}, kappa_{m,3}, kappa_{m,4}) has no prime > m+1 for m = 4..10 (m = 11..16 running; see addendum).
- Highest-pair sign: w_n = (-1)^n J_n(v_{n-1}) agrees with §41.

**Heuristic caveat on (4).** The individual kappa_{m,d} contain large, apparently random primes (e.g. kappa_{12,2} = 2^6 * a 21-digit prime). If k fixed coordinates behaved like random integers, the expected number of (m, p > m+1) failures is ~ sum_m sum_{p>m} p^{-k}: divergent for k = 2 (consistent with the observed failures of two-coordinate witnesses in §39), convergent for k = 3 (~0.04 expected failures beyond m = 10). So three coefficients is the smallest fixed witness that is heuristically plausible for all ranks, and data alone cannot separate "structural" from "lucky" here: (4) needs an algebraic identity. Not proved.

## 44. Complementary-hole contraction recurrence and the factorial-seed obstruction (report of 2026-11-27, late) + seed-split tests

Scripts: `experiments/linear_alternation/hole_recurrence.py`, `seed_split.py`, `seed_det.py`. F_r^{(m)} has coordinates S(m\A, m\B)(0) indexed by hole sets A, B of size m-r; H = sum_s s! d^(s) (x) d^(s) (divided powers of d e_i = i e_{i-1}), J = (-1)^{weight of first factor}, R = HJ, C_j = iota_{e_j} (x) iota_{e_j}, L = C_0 R.

**Reproduced exactly:**
- Recurrence (3): F_r = (-1)^{r-1+C(m+1,2)} L F_{r-1}, checked against directly computed vacuum packets at every r for m = 3, 4, 5, starting from F_0 = top (x) top.
- Rank-one seed at m = 5: (120, 24, 6, 2, 1) = a!.
- Modified-seed obstruction: replacing 120 by -360 makes the upper packet F_4 vanish identically while C_5 F_3 = (288, 432, 96) is unchanged (exactly the genuine rank-4 packet).
- (The reflection-only tensor F* and the ambiguity-dimension table were lost in the paste and are not reproduced.)

**Why the obstruction works (own observation).** Lowering never creates the index m, so the seed entry for exponent m never reaches C_m. By linearity F_{m-1} = A + m! B with B = L^{m-2} delta_m fixed and A determined by the other seed entries; at m = 5, A = 360 B.

**Seed-split tests (own):**
- A is proportional to B only at m = 5 (lambda = 360, lambda + 5! = 480 = 2^5 3 5). For m = 4, 6, 7 it is not, so there is no scalar collapse.
- Seed-free sufficient condition: N_m = [L^{m-2} delta_a]_{a=1..m} is m x m; if invertible mod p, then F_{m-1} = 0 would force a! = 0 mod p. det N_m: m=4: 2^12 3^4; m=5: 0 (rank 4); m=6: -2^62 3^22 5^8 13^2; m=7: -2^94 3^37 5^17 7^8 12087000659; m=8: 2^161 3^58 5^25 7^12 31 3847507177691 86349130662493. Large primes appear from m = 6, so the seed-free route fails; mod those primes some seed kills the upper packet, and only the genuine factorial seed survives. This independently confirms the report's diagnosis: the proof must use the specific seed a!.

**Status.** The gap is now: show sum_a a! L^{m-2} delta_a is nonzero mod p for p > m+1. No proof.

## 45. Factorial-seed rigidity (report of 2026-11-27, late)

Scripts: `experiments/linear_alternation/seed_rigidity.py`, `v3check.py`, `mod13.py`.

**Reproduced exactly:**
- The genuine seed f_a = a! satisfies the rank-one identity (2) (k = 1..12) and the rank-two identity (4) (b = 2..12).
- The rank-two formula (3) for V_f(a,b) agrees with the diagonal F_2 coordinates generated by the contraction recurrence from random integer seeds (m = 4..7), up to a global sign depending only on m (+1, -1, -1, +1 for m = 4..7; convention, irrelevant for the homogeneous identity (4)).
- **Rigidity theorem (1):** the solution space of (2) + (4) is span{(1!,...,m!)} for even m and span{(1!,...,m!), e_m} for odd m, for every m = 3..12, over Q and modulo every prime p with m+1 < p < 60. Ranks of the constraint system: 1, 3, 3, 5, 5, 7, 7, 9, 9, 11 (m = 3..12), matching the report's table through m = 8.
- m = 6, p = 13: the seed (-5, 3, -4, -3, 0, -2) is killed by G_6 mod 13, satisfies all rank-one constraints mod 13, and violates the last rank-two constraint (value 12 mod 13). The genuine upper packet mod 13 is (8,0,6,4,0,0), i.e. -(5,0,7,9,0,0) as reported (sign convention).
- The hand proof of the rigidity step (first deviation g_k with k odd, g_{k+1} = (k+1)^2 g_k / 2, contradiction 2(k+1)^2 g_k = 0) is consistent with the computed solution spaces; I did not re-derive every sign in it.

**Status.** Rigidity explains the odd-rank modified-seed obstruction of §44 (e_m is exactly the extra compatible direction). At even ranks it reduces the induction step to "G_m(1!,...,m!) != 0 mod p", which is the original statement; rigidity alone does not imply it. Open.

**Addendum to §43.** The m = 11..16 run hit its time limit after caching kappa through m = 14 (`kappa_cache.pkl`). From the cache: gcd(kappa_{m,2}, kappa_{m,3}, kappa_{m,4}) = 2^3, 2^5, 2^3, 2^5 for m = 11..14, so (4) holds (no prime > m+1) through m = 14. m = 15, 16 not computed.

## 46. One-sided contraction operators (report of 2026-11-28)

Scripts: `experiments/linear_alternation/onesided.py`, `onesided_ratios.py`. X f = sum_{s>=1} (-1)^s (iota_{e_0} d^s (x) iota_{e_s}) f (ordinary powers of d), Y = swap X swap.

**Reproduced exactly (m = 3..6):**
- (5) X F_0 = Y F_0 = +-(factorial seed) with F_0 = top (x) top.
- (6) One-sided persistence: every genuine packet F_r (from the contraction recurrence of §44) equals +-X^r F_0, r = 1..m-1. So the whole sequence is generated by one-sided deletion in the second factor.
- (3), (4): on every balanced positive basis tensor (m = 4, 5, all degrees), L^2 = XY = YX and LX = YL, LY = XL. With my tensor-sign convention the signs come out + where the report has -; the difference is the Koszul convention for iota (x) iota, not a mathematical discrepancy.

**Not reproduced:** the path formula (8)/(9) as a separate computation (it is a restatement of (6) with Pascal-minor weights); the "diagonal paths give -12 at rank 5" number; the rank-12 integer computation.

**Status.** (6) is a genuine simplification (one-sided operator, deletions only in one factor), but sum_sigma sgn(sigma) N_{sigma,d} != 0 mod p is the same open noncancellation statement. Not proved.

## 47. Terminal joint image and prescribed-kernel-projection obstruction (report of 2026-11-28)

Scripts: `experiments/linear_alternation/terminal_joint.py`, `terminal_modp.py`.

**Reproduced:**
- Closed forms (2) for X E_ab and (3) for L E_ab on diagonal two-hole tensors agree in absolute value with the operators of §44/§46 for every a < b, m = 4..8 (signs differ only by convention).
- Theorem 2 (joint terminal image): rank of F -> (XF, LF) on two-hole tensors equals 2m-2 for m = 6, 7, 8 (also when restricted to diagonal inputs), over Q and modulo every prime m+1 < p < 200. For m = 4, 5 the rank is 2m-3 (the theorem is stated for m >= 6).
- Theorem 3 (prescribed kernel projection): on symmetric balanced two-hole tensors, the common kernel of X, Y, L has dimension 6, 12, 22 for m = 5, 6, 7, and its image under pi_m = iota_{e_m} (x) iota_{e_m} is exactly the hyperplane sum_d (-1)^d d! g_d = 0 (dimension m-2), over Q. The genuine rank-6 packet (-696729600, 646963200, 663552000, 82944000, 0) lies in that hyperplane, so it is the pi_7-projection of a tensor killed by all three contractions.
- Not reproduced: the specific minors (96, -2^22 3^8 5^5, 2(-1)^{m+1} m^2) individually; the commutation relations (8), (9).

**Status.** Terminal-step arguments cannot propagate rank by themselves (Theorem 3); the proof must use the whole ordered product X^{m-1} F_0. Open.

## 48. Root-of-unity determinant reduction (report of 2026-11-28, strategy memo)

Scripts: `experiments/linear_alternation/rootunity.py`, `geomorder.py`, `geomsum.py` (complex double precision; outputs are rationals recognised exactly to < 1e-9).

**Reproduced:**
- Reduction (2), in a sharper form: with t_i = zeta^i (zeta a primitive m-th root of unity, i = 1..m-1), B_m(t, z) = Alt_t D_m(t,z) / (Delta(t) prod t_i) equals +- sum_d (-1)^d kappa_{m,d} z^d exactly, m = 3..7 (e.g. m = 7: z-coefficients 280, -840, -3440, 8280, -3314, -966 versus kappa_7 = 966, -3314, -8280, -3440, 840, 280). So nonvanishing of the evaluation is literally equivalent to nonvanishing of the packet (B is a polynomial in e_j(t) with integer coefficients, so the specialisation also holds mod p).
- Formula (3) for a geometric ordering (zeta^k, zeta^{2k}, ...), gcd(k,m) = 1, holds exactly with T = C(m+1, 2) (m = 5, 7, all k).

**New observations (own):**
- D vanishes exactly when two partial sums of the ordering collide or a partial sum is 0, so B_m is a signed sum over orderings of mu_m \ {1} with distinct partial sums (a Graham-type count in the cyclotomic field / its F_p analogue).
- The non-geometric orderings do NOT cancel among themselves: B minus the geometric part is nonzero for m = 5, 6, 7, 8 (zero only for m = 4). Over C every ordering contributes for prime m = 5, 7 (24/24, 720/720); for m = 6, 8 only 14/120 and 1296/5040 do. Contributions come in Galois orbits ((Z/m)^x acting by zeta -> zeta^k); the geometric orderings form one orbit. Any proof along this route must evaluate the remaining orbit sums.

**Status.** Exact restatement plus one explicit orbit; noncancellation of the full orbit sum is open.

## 49. Geometric Bézout certificate and cycle-orbit decomposition (reports of 2026-11-28)

Scripts: `experiments/linear_alternation/cycle_orbits.py`, `orbit_check.py`, `kappa12.py` (output `kappa12_out.txt`).

**Reproduced exactly (m = 4..7):**
- Individual-cycle formula (1): summing B_a(z) = (-1)^{m-1} m rho(a) Q_a(z-1) over all orderings a of mu_m with a_m = 1 gives +- sum_d (-1)^d kappa_{m,d} z^d (same as §48).
- Geometric contribution G_m(z) = (-1)^{m-1} m sum_{ord q = m} ((1+(q-1)z)^m - 1)/(q-1)^T, T = C(m+1,2).
- Bézout identity: with R(X) = X^{T-1} mod Phi_m(1+X) = sum r_j X^j, Lambda_m(P) = sum_{k=1}^{phi(m)} r_{k-1}/C(m,k) [z^k]P gives Lambda_m(G_m) = (-1)^{m-1} m phi(m): -8, 20, -12, 42 for m = 4..7. (The proof is one line: [z^k]((1+wz)^m - 1) = C(m,k) w^k and w R(w) = w^T for w = q-1.) So the geometric part is nonzero mod every p > m.
- m = 5: r = (5000, 10000, 8625, 3625), Lambda_5(G_5) = 20, Lambda_5(full) = Lambda_5(4z(z-1)(2z-1)) = -1100 = 2^2 5^2 11, so mod 11 the other orderings cancel the geometric certificate exactly, as reported. Lambda_m(full) = -8, -1100, -122/15, -96448856 for m = 4..7: not a universal certificate.
- Orbit theorem (2) (rotation-rescaling orbits): the orbit sum equals ((-1)^{m-1} m / h_a) rho(a) sum_i Q_a(v_i + a_i z) for every orbit (8, 24, 108 orbits for m = 5, 6, 7), and sum over orbits of rho/h = 0 (identity (5)) to machine precision.

**Not reproduced:** the m = 5, p = 11 per-coefficient table (row labels lost in the paste); the block factorization (6)-(7) for nontrivial stabilizers; the Hasse-moment identity (8). Ranks 17-19: recomputation of gcd(kappa_{m,1}, kappa_{m,2}) for m = 15..19 started (see addendum when it finishes).

**Status.** Every valid orbit is individually nonzero, and the geometric orbit has an explicit all-rank Bézout certificate; joint noncancellation over all orbits is the open statement.

**Addendum to §49.** `orbit_extra.py`: the block factorization (6) Q_a(c+x) = prod_{j<l} (x^h - (v_j - c)^h) holds for every orbit with nontrivial stabilizer (2, 4, 6, 6 such orbits for m = 4..7, including the geometric ones), and the Hasse-moment identity (8) reproduces the orbit sum coefficient by coefficient (m = 4..7). The repeated paste of the orbit report contained nothing beyond these.

## 50. Symmetry-grouped separation and adjacent-swap determinants (report of 2026-11-28)

Script: `experiments/linear_alternation/swap_family.py`; G_m, N_m from `cycle_orbits.py`.

**Reproduced exactly:**
- G_5 = 21/5 z - 58/5 z^2 + 22/5 z^3 + 5 z^4 - 2 z^5, N_5 = B_5 - G_5 = -1/5 z - 2/5 z^2 + 18/5 z^3 - 5 z^4 + 2 z^5; G_6 = 36z + 90z^2 - 240z^3 + 90z^4 + 36z^5 - 12z^6, N_6 = -8z - 38z^2 + 80z^3 - 10z^4 - 36z^5 + 12z^6. The functionals Lambda = [z] + (1/10)[z^5] (m=5) and [z^4] + (5/6)[z^6] (m=6) kill N_m and give 4 and 80 on G_m.
  *Caveat:* since [z^5]B_5 = 0 and [z^6]B_6 = 0, these functionals evaluated on the full polynomial are just the coefficients [z]B_5 = 4 and [z^4]B_6 = 80 (= kappa entries); the "separation certificate" is equivalent to reading off one nonzero coefficient of B_m and adds no all-rank mechanism.
- m = 9, p = 37 swap family: edges (16,7,34,26,10,12,9,33,1) are the ninth roots of unity mod 37; with independent swaps of the first four adjacent pairs, all 16 orderings are valid (distinct vertices), fixed vertices {0, 9, 23, 31, 36}, intermediate pairs (16,7), (20,12), (19,21), (3,27), and the 16 contributions sum to the zero polynomial mod 37. Complete cancellation of an all-valid swap family is real.
- The adjacent-swap pair theorem (two orderings differing by one adjacent swap cancel only if both are invalid) has a two-line proof as given; consistent with the above.

**Not reproduced:** the cyclotomic Galois-grouped spans and Smith factors at m = 7, 8 (U_m = V_m with Smith 1, 2, 70 and 2, 6, 12); the swap-family statistics table; the incidence/Vandermonde factorization (6) and interpolation criterion (8) (plausible, not run).

**Status.** Local (swap-family) noncancellation fails in general; global symmetry quotients fill the whole space from m = 7. The needed identity is a common functional / conservation law on the actual weighted sum. Open.

## 51. Zero-edge confluent rank descent and stable specialization (report of 2026-11-28)

Scripts: `experiments/linear_alternation/confluent.py`, `confluent2.py` (mpmath, 400 digits, zero edges replaced by edges of size 1e-40; B_m is a polynomial in t so the limit is continuous).

**Reproduced:**
- Confluent rank descent (1): B_{n+1}(z) = sum_a P_a(z) ((z-1) A_a - B_a), A_a = sum_i Q_a'(v_i), B_a = sum_i v_i Q_a'(v_i), for n = 3, 4, 5, 6 (exact to 1e-6 in double precision).
- Geometric moments: A_a = 0 and B_a = n^2/(q-1)^n for every geometric ordering (n = 5, 7, all q). Hence the lifted geometric Bézout identity (4) follows by the same one-line argument.
- Stable specialization (8): deg(B_m - B_{m;n}) <= m - n for every m = 5..8 and n = 2..m-1. In fact the difference is identically 0 for small numbers of zero edges (k <= 2 for m <= 7, k <= 3 for m = 8), and otherwise its degree is often below the bound. Example: m = 8, a single nonzero edge (-1) plus six zero edges reproduces the top two coefficients 52920, -15120 of B_8.
- Two-coefficient gcd (10): gcd(kappa_{m,d_m}, kappa_{m,d_m-2}) = 4, 40, 168, 756, 224, 504, 10080, 2688, 1056 for m = 6..14, matching the report; no prime > m+1.

**Own observation.** The top coefficient alone is NOT a witness: kappa_{m,d_m} contains 569 (m = 9), 1974029 (m = 10), 4608319 (m = 11), ..., the same primes as the top coordinates of P_n(H_2) in §41 (consistent with v_n ~ kappa_{n+1}). The adjacent coefficient shares them (2 kappa_{d-1} = d kappa_d), so (10) is the minimal pair of this type.

**Not reproduced:** the m = 7, p = 113 obstruction matrix (determinant 39) and the lifted-span table; formula (11) as a separate computation (the numerical limit computes the same object).

**Status.** Exact descent identities verified; (10) holds through m = 14 but is unproved. Open.

## 52. Fixed-core confluent programme (research plan of 2026-11-28) and the elementary-basis structure of the top coefficients

Script: `experiments/linear_alternation/ebasis.py` (exact Fractions; B_m evaluated at 7 random rational configurations, top four z-coefficients solved in the e-basis, consistency checked on the extra points).

**Comment on the plan.** The plan's analytical statements (factorization (2)-(3), differential extraction (4), single-cluster cancellation, disjoint-exponent selection rule (6)-(7)) are plausible and standard but were not tested here; no recurrence is claimed in the plan. A simplification that bears on it: the coefficient of z^{m-j} (j <= 4) in B_m(t, z) is a homogeneous symmetric polynomial of degree j in t with integer coefficients, i.e. it is fixed by p(j) <= 5 integers. The confluent configuration is only one way to evaluate it at e_i = (-1)^i; the genuine unknowns are these integer sequences in m.

**Computed e-basis expansions (exact):**
- m=4: z^3: -2 e1; z^2: -3 e1^2; z^1: -e1^3.
- m=5: z^4: 0; z^3: 8 e1^2; z^2: 12 e1^3; z^1: 4 e1^4.
- m=6: z^5: 0; z^4: 80 e1^2; z^3: 160 e1^3; z^2: -6 e3e1 - 12 e2e1^2 + 70 e1^4.
- m=7: z^6: -280 e1; z^5: -840 e1^2; z^4: 490 e2e1 + 2950 e1^3; z^3: 980 e2e1^2 + 7300 e1^4.
- m=8: z^7: 15120 e1; z^6: 52920 e1^2; z^5: -46592 e2e1 - 524104 e1^3; z^4: -116480 e2e1^2 - 1442560 e1^4.
(m = 9 running, `ebasis9.txt`.)

**Observations.** The top coefficients are very sparse: through m = 8 only monomials e1^a e2^b appear (plus e3e1 once at m = 6). The ratio of the top two is (m-1)/2 (the reflection identity). Where no e3, e4, e2^2 terms occur, the top four coefficients depend only on (e1, e2) = (-1, 1), which the primitive cube roots of unity realise: a THREE-edge core (omega, omega^2, plus zero edges) suffices at m = 7, 8 (matches the n = 3 rows of §51). It fails at m = 6 for the z^2 coefficient (58 versus 52) because of the e3e1 term, so this is not universal.

**Status.** Reformulation: (10) concerns explicit integer sequences (e-basis coefficients of the top four symmetric polynomials). No closed forms found; open.

**Addendum to §52 (m = 9).** z^8: 0; z^7: -68826240 e1^2; z^6: -240891840 e1^3; z^5: 22777020 e3e1 + 120766464 e2e1^2 + 380773512 e1^4. So an e3e1 term appears again in the fourth coefficient (as at m = 6): for m = 1, 2 mod 4 the needed coefficient kappa_{m,d_m-2} depends on e3, and the three-edge (cube-root) core is not sufficient there; four or five nonzero edges are needed, as the plan said. Still no e4 or e2^2 terms through m = 9. The gcd(kappa_{m,1}, kappa_{m,2}) run for m = 15..19 has not finished m = 15 after more than an hour.

## 53. Sparse elementary-basis sequences and rim-hook rank descent (report of 2026-11-28)

**Checked against §52 data (exact):**
- Divisibility of every F_{m,j} by e_1: holds in all computed expansions (m = 4..9).
- The sparse coefficients agree with `ebasis.py`: m=6 (a,b,c,d) = (80, 70, -12, -6); m=7 (a,b,c) = (-280, 2950, 490); m=8 (15120, -524104, -46592); m=9 (-68826240, 380773512, 120766464, 22777020). The relation F_{m,2} = +-(m-1)/2 a_m e_1^2 holds (sign differs by the z versus w convention).
- The gcd table (m = 6..14) is the same as §51 (4, 40, 168, 756, 224, 504, 10080, 2688, 1056).
- m = 9: a_9 = -68826240 = -2^7 3^3 5 7 569 (the report says 2^8; the exponent of 2 is 7). b_9 + c_9 + d_9 = 524316996 = -3 mod 569, as stated.

**Not reproduced:** the m = 10 row; the e_r-descent identity (1), the degree filter (2), the rim-hook formula (3)-(4), the hook-sum formula (5) for a_m, the Kostka/Euler-moment reduction (6)-(7). These are plausible symmetric-function manipulations; none was tested numerically here.

**Status.** Clean reformulation: (10) is p not dividing gcd(a_m, b_m + c_m [+ d_m]). The proposed mechanisms (unimodular 2x2 recurrence, discrete Wronskian, modular elimination) are not yet supported by any found recurrence. Open.

## 54. Short-jet substitution, mixed-marker reciprocity, Casoratian obstruction (report of 2026-11-28)

Script: `experiments/linear_alternation/recip_check.py`.

**Reproduced (exact):**
- Individual-coefficient gcds gcd(a_m, b_m, c_m[, d_m]) = 2, 10, 56, 252 for m = 6, 7, 8, 9 (from the §52 rows), as in the report's table.
- Casoratian obstruction: primitive witness pairs v_4 = (2, 1), v_8 = (-90, 3397) (from a_8 = 15120, b_8 + c_8 = -570696, content 168); det = -6884 = -2^2 * 1721 with 1721 prime > 9. A unit 4-step Casoratian of the two witnesses is false.
- Mixed-marker reciprocity (4): c_{B,A} prod_{a in A} a! = c_{A,B} prod_{b in B} b!, where Alt_t V_B(Lt) = sum_A c_{B,A} V_A(t), L = prefix-sum matrix: verified exactly for r = 3 on all 257 pairs with B subset [0,6].

**Not reproduced:** the short-jet identity (1) and the moment formulas J_0..J_3 (not tested numerically here); the scalar formulas for a_m, b_m, c_m, d_m in terms of h_{q,b}; the rank-16 values kappa_{16,15}, kappa_{16,13} and their gcd 768768 (my kappa data stop at m = 14; the m = 15..19 run is still going); the step "c_{A,B} != 0 is a universal rearrangement certificate" (it relies on the earlier Lagrange-interpolation framework, not re-checked in this round).

**Status.** If the reciprocity-to-certificate step is accepted, Graham at size m follows from p not dividing gcd(a_m, b_m, c_m[, d_m]), a weaker target than (10). Still unproved for all m.

## 55. Restricted-jet obstruction and genuine cofactor determinants (report of 2026-11-28)

Script: `experiments/linear_alternation/jet_obstruction.py`.

**Reproduced (exact, s = 6..9):**
- P = e_s^2 (e_{s-2} e_s - e_{s-1}^2) under e_i -> E_i(t) = 1 + ... + t^i equals -t^{s-1}(1 - t^{s+1})^2/(1-t)^2.
- J_{n-1}(delta g_2) = -[t^{s+1}] (1+t)^3 (1 - t^{s+1})^2/(1-t) = -6 and J_{n-2}(delta g_3) = -[t^s] (1+t)^2 (1-t^{s+1})^2/(1-t) = -4, independent of s, so the perturbation changes a_m by 2 (a unit for p > 2). P vanishes whenever e_{s-2} = e_{s-1} = e_s, so the restricted generating polynomial (distinguished e_1, e_2, e_3, all others equal) is unchanged. The generic bounded-jet closure proposed in §54 is therefore impossible without using the determinantal origin of the cofactors.

**Not reproduced:** the two-step descent formula (4), the middle-coefficient formulas (6)-(7), the cofactor factorisation (8), and the reduced-diagonal formula (9)-(10) (not tested numerically here).

**Status.** Generic symmetric-function closure is ruled out; the remaining target is a recurrence or elimination identity specific to the genuine prefix-determinant cofactors. Open. (Background: gcd(kappa_{15,1}, kappa_{15,2}) = 2^5, confirming rank 15 independently; m = 16 running.)

## 56. Two-rank sparse transfer via finite-versus-stable specialization (report of 2026-11-28)

**Checked against my kappa data (exact):**
- Theorem 2 table: kappa_{n,1} = -1, 1, 4, -28, 966 (n = 3..7) and kappa_{n+2,n+1} = 0, 0, 280, -15120, 0 match `kappa_cache.pkl`; the reported Q_n(0) = 1, -1, -284, -15092, -966 make kappa_{n+2,n+1} = (-1)^n (kappa_{n,1} + Q_n(0)) hold in every row. In the parity-forced zero rows Q_n(0) = -kappa_{n,1} exactly.
- Rank 9 split of Theorem 3: boundary + first hook + second hook = -57376 - 51616484 - 17152380 = -68826240 = kappa_{9,7} and 818084 - 132765152 + 656264064 = 524316996 = kappa_{9,5}; residues mod 569 are (93, 351, 125) -> 0 and (431, 187, 517) -> 566, as stated.

**Not reproduced:** Theorem 1 (finite-versus-stable specialization with the two single-hook and one double-hook corrections), the central-window telescoping (3), the double-hook vanishing argument, the boundary formula (7), and the Q_n(0) values themselves (only their consistency with the kappa data was checked).

**Status.** Exact transfer kappa_{m,m-q} = S + L + M with S a boundary of the preceding two-hole packet and L, M single long-hook corrections; the conservation law linking the hook corrections of the two witnesses is missing. Open.

## 57. Research-route memo: boundary/hook matrix tests (2026-11-28)

**Checked (exact, rank 9):**
- The boundary/first-hook/second-hook matrix D_9 has row sums (0, -68826240, -240891840, 524316996) = (kappa_{9,8}, kappa_{9,7}, kappa_{9,6}, kappa_{9,5}).
- gcd of its four maximal minors = 417312 = 2^5 3^4 7 23, so the rank-3 criterion fails at p = 23; there u_9 = (0, 18, 17, 3) mod 23, so the certificate survives.
- For the two witnesses (kappa_{9,7}, kappa_{9,5}): s = (-57376, 818084), h = L + M = (-68768864, 523498912), det(s, h) = 2^7 3^5 7 * 120436663. At p = 120436663 both coordinate ratios give alpha = h/s = 48632623, not -1, so v_9 = (1 + alpha) s survives. (The memo's prime was lost in the paste; it is 120436663, not 569. At 569, s and h are not proportional: the coordinate ratios are -1 and 333.)
- Not checked: the rank-10 numbers (minor gcd 5376, alpha = 141) and the shift identities (1)-(4) of Route 1.

**Comment.** The "boundary-hook exclusion principle" (when det(s,h) = 0, alpha != -1) is not weaker than the target: if s != 0 mod p it is literally equivalent to v_m != 0 mod p. Its value is only as a framing; it needs an independent reason why alpha = -1 is impossible. Same for the modular-elimination route: C_m being a unit mod A_m is exactly the two-witness statement restricted to primes dividing A_m.

**Status.** No new theorem; routes ranked. Open.

## 58. Adjacent-exponent transport via mixed Pieri (memo of 2026-11-28)

Script: `experiments/linear_alternation/defect_test.py`.

**Comment on (7).** The mixed Pieri transport identity sum_{I+} c_{I+,J} - sum_{J-} c_{I,J-} = D_{I,J} is immediate from the definitions: e_1(Lx) = e_1(x) + W(x) with W = sum_{i<r} (r-i) x_i, alternant Pieri on both sides, and Alt(e_1 f) = e_1 Alt f. It is correct, but all the content sits in the positional defect D_{I,J} = [V_J] Alt(W V_I(Lx)).

**Test of the cheapest proposed reduction (prefix reversal).** For r = 3, Alt(W_0 V_I(Lx)) with W_0 = W - ((r-1)/2) e_1 is nonzero for all 20 exponent sets I in [1,6] (including consecutive I = (1,2,3)). Reversal sends prefix sums to suffix sums (S - s_{r-i}), not to prefix sums, so there is no term-by-term reflection parity; any cancellation of the centered defect would have to come from the cofactor aggregate. (r = 4 run left in background.)

**Not reproduced:** the complementary-hole hook formula (4) (checked by the memo on 24,638 configurations), the hook pairing (5), the Pascal split (9).

**Status.** The transport identity relocates the difficulty to D_{I,J}; no interior transport theorem yet. Open.

**Addendum to §58.** r = 4: Alt(W_0 V_I(Lx)) vanishes for 1 of 35 exponent sets in [1,7] (nonzero e.g. for (1,2,3,5), (1,2,3,6)). Term-by-term reversal parity still fails generically.

## 59. Complete adjacent-hook transport, overflow cancellation, surviving positional defect (report of 2026-11-28)

Script: `experiments/linear_alternation/commutator_check.py`.

**Reproduced (exact):**
- Commutator (1): [T_k, R] = e_1 wedge iota_k as derivations on the exterior algebra of exponent vectors, on 387 monomials (k = 2, 3, 4; sizes 1-3). Hence (2) for T(t) = T_{n+1} + t T_{n+2}.
- Positional-weight decomposition (11): W_0 = e_1(V - S/2) - (X + Y - S) for V = (0, s_1, ..., s_r, X, Y) (symbolic, r = 4); (12) is then the Pieri rule e_1 e_q = e_{q+1} + s_{(2,1^{q-1})}.
- Consistent with §58: the memo finds the centered defect also survives in the genuine cofactor aggregate (e.g. 2 d_{9,2} = 178, 2 d_{9,4} = 295 mod 569 while kappa_{9,7} = 0 mod 569).

**Not reproduced:** the transport theorem (8) with the Schur-overflow correction (7), the overflow cancellation (9), and the defect values for ranks 7-9 (they need the memo's verifier, which is not in the repo).

**Status.** Interior Pieri moves are absorbed exactly; the residual is the positional defect, which introduces the single extra shape (2,1^{q-1}). Proposed next step: work in the 11-shape marked-Schur certificate space (degree <= 4) and look for a unit-ideal identity there (sufficient for Graham via reciprocity, §54). Open.

## 60. Residual cycle polynomial in the coinvariant ring (report of 2026-11-28)

Script: `experiments/linear_alternation/coinv_content.py` (integral triangular reduction x_k^k -> -sum_{j<k} x_k^j h_{k-j}(x_{k+1},...,x_m), no denominators).

**Context.** The residual-cycle statement (RC), f_m != 0 in Z[x]/(e_1..e_m) tensor F_p, is the programme's original base statement (§1-§5: the class of Q_m in R_m; `qcontent_m8.txt` already gave content 2 at m = 8). The linear boundary markers alpha_{n,j} are the LAC/boundary vector of §19 (alpha_{n,1} = +-kappa_{n,1}; linear contents 1, 1, 2, 4, 6, 12, 6 for n = 3..9 equal §19's), and the linear+quadratic joint content parallels the §5 content recurrence d_{m+1} = gcd(g_m, b_m). The perfect-pairing step is the standard Artin-basis duality.

**Reproduced (exact):**
- Normal forms of f_m: number of nonzero coefficients 1, 4, 18, 88, 355, 1412 and content gamma_m = 1, 1, 1, 2, 2, 2 for m = 3..8, exactly as reported.
- Rank-9 Bézout pair: gcd(alpha_{9,1}, beta_{9,2,4}) = gcd(-359616276, 604555685) = 1, and 249688799 alpha + 148525865 beta = 1.
- gamma_9, gamma_10 by direct normal form: running (`coinv_content_out.txt`); this independently tests the claim gamma_10 = 1 that the report derives from b_9 = 1 through the edge-splitting chain.

**Not reproduced:** the edge-splitting factorisation (8), the divided-difference restriction (11), the quadratic markers beta beyond the quoted values, the identity (16), and the dimension table in §12 of the report.

**Status.** RC is weaker than the contraction statement and is exactly what Graham needs (gamma_m | gcd_d kappa_{m,d}). Its all-rank content bound is open.

**§60 update.** Direct normal form at m = 9: 5543 nonzero coefficients, content gamma_9 = 1 (67 s). This is sharper than the edge-splitting bound gamma_9 | b_8 = 6. m = 10 running.

## 61. Accelerated boundary arithmetic and two-position binary certificates (report of 2026-11-28)

Script: `experiments/linear_alternation/binary_cert.py` (partial alternation over the m-2 unmarked edges evaluated at the roots y of sum_j h_j(u,v) x^{m-2-j}, 80-digit mpmath, interpolation in v; all coefficients came out integral to < 1e-75).

**Checked (exact):**
- alpha_{n,1} = +-kappa_{n,1} for n = 10, 11, 12.
- Bézout identities: 138432337921 alpha_{10,1} - 57429917837 alpha_{10,4} = 1 (so the rank-11 residual class is primitive, given the edge-splitting chain of §60); -22025712036228168324 alpha_{12,1} - 24171106358449868599 beta_{12,2,4} = 24; gcds of the quoted pairs: 2 (rank 10), 4 (rank 11), 24 (rank 12).
- Two-position theorem: degree count deg G = C(m,2) - m - C(m-2,2) = m - 3 < m - 1, and the substitution e_j(y) = (-1)^j h_j(u,v) is a ring map on y-symmetric polynomials, so P_{m;a,b} != 0 mod p implies f_m != 0 in C_m (x) F_p. Argument checked; sound.
- Joint content of all binary certificates P_{m;a,b} (all pairs a < b): 1, 1, 2, 2, 6 for m = 4..8. Equal to gamma_m for m <= 7; at m = 8 it is 6 versus gamma_8 = 2 (binary family loses a factor 3, harmless since 3 <= m+1, but strictly weaker than the full class). m = 9 running.

**Not reproduced:** the full linear/quadratic contents for lower ranks 10-11 and the rank-12 bound gamma_13 | 24 beyond the quoted Bézout pair; the differential/permanent representation (5)-(8) (the m = 5 cancelling canonical matching was not recomputed).

**Status.** New exact data and a sound two-variable certificate family; uniform noncancellation open.

## 62. Divided-difference rank descent for the residual cycle class (report of 2026-11-28)

Script: `experiments/linear_alternation/dd_descent.py` (sympy; comparison in C_4 by integral normal form).

**Reproduced (exact):** f_4 = -rho_5 (d_1 d_2 d_1 + d_2 d_3 d_2 + d_4 d_3 d_2) f_5 in C_4 (= Z[y]/(e_1..e_4)), with d_i the divided difference in (x_i, x_{i+1}), words applied right-to-left, and rho_5 setting x_1 = 0 and relabelling x_2..x_5 -> y_1..y_4. (Other readings, x_5 = 0 or left-to-right composition, do not give the identity.) So rank propagation 4 -> 5 is an explicit integral operator identity valid in every characteristic.

**Not reproduced:** the Hermite-normal-form descent lattices for upper ranks 6, 7 (multipliers 2, 2; Hermite entries in {2,4,12}), the rank-8 modular ranks, the exhaustive "no single word works" search, and the adjointness formulas (self-adjointness of d_i under the top-degree pairing is standard).

**Status (agreed with the memo).** What would close the problem along this line is a uniform construction U_m f_{m-1} = sum_w c_{m,w} rho_m d_w f_m with U_m an admissible unit. Low-rank identities exist; no uniform construction is known. No further reformulation is being added.

**Background results (addenda to §60, §61).** The direct normal-form computation of gamma_10 was killed (out of memory); gamma_10 remains established only through the report's edge-splitting chain. Binary certificates at m = 9: joint content 2 (versus gamma_9 = 1), so the binary family loses a factor 2 at m = 9 and 3 at m = 8; harmless, but it never beats the full class.

## 63. Schubert coordinates for the residual cycle class (report of 2026-11-28)

Script: `experiments/linear_alternation/schubert_coeffs.py` (integral coinvariant reduction with top monomial x^delta; a_{m,sigma} = top coefficient of F_m * S_sigma by Schubert duality; S_sigma = d_{sigma^{-1} w0} x^delta).

**Reproduced (exact):**
- Number of nonzero Schubert coefficients a_{m,sigma} (l(sigma) = m), smallest |a|, and number that are admissible units: m=4: 4, 1, 4; m=5: 14, 1, 14; m=6: 88, 2, 88; m=7: 337, 2, 165. All as reported.
- Rank-8 single-coefficient witness: a_{8,(3,2,4,6,5,7,1,8)} = 48 = 2^4 * 3. So F_8 != 0 in C_8 (x) F_p for every p > 3, from one Schubert coefficient.
- Factorization (1): F_m = F_{m-1} G_m with G_m = E_{m-2} prod_{i=2}^{m-2}(x_i + ... + x_{m-1}) = (-1)^{m-3} E_{m-2} prod_{i=1}^{m-3}(E_i + x_m) mod e_1 (by inspection of the interval sets).
- Annihilator counterexample: for even m, (x_1 + x_m) P_m = h_{m-1}(x_1, x_m) = 0 in C_m while P_m|_{x_m=0} = x_1^{m-2} != 0 in C_{m-1}; since x_1 + x_m = E_1 + x_m divides G_m, G_m P_m = 0. Generic multiplication-injectivity is false (argument checked).

**Not reproduced:** the m = 8 totals (1352 nonzero, 58 admissible units), the insertion-chain search and its six coefficients (the permutations were lost in the paste), the last-variable filtration theorem (2) (plausible from Monk's rule; not tested), the descent-matrix formula (4).

**Status.** Concrete combinatorial target: a sign-reversing involution on signed Bruhat chains for the rank extension G_m, with the negative Monk moves concentrated at position m. Not constructed. Open.

## 64. Local Bruhat cancellation, cyclic character, constrained induction (report of 2026-11-28)

Script: `experiments/linear_alternation/cyclic_and_paths.py`.

**Reproduced (exact):**
- Cyclic character (1): tau_n F_n = (-1)^{n-1} F_n in C_n (tau: x_i -> x_{i+1} cyclically), n = 4..7, by integral normal form.
- Rank-5 example, factor order (L_1, L_2, E_3): exactly two nonzero Monk paths 13425 -> 23415 -> 24315 -> 25314 (+1) and 13425 -> 13524 -> 15324 -> 25314 (-1), differing at both intermediate permutations, as stated.

**Correction.** The "three-step obstruction" depends on the chosen order of the commuting factors. In the orders (L_2, L_1, E_3) and (L_2, E_3, L_1) the same coefficient is produced by two paths 13425 -> 14325 -> {24315 | 15324} -> 25314 that share the first intermediate and cancel as a single two-step diamond; in (L_1, E_3, L_2) and (E_3, L_1, L_2) they share the second intermediate (23514). So this example does not show that local diamond moves are insufficient; it shows that a pairing must be allowed to choose the factor order (or work order-independently). The memo's rank-6, 7 obstructions were not re-tested for order dependence.

**Not reproduced:** the two-step cancellation classification, the symmetry-constrained kernel dimensions (3, 4, 330 -> 0, 0, 30 -> 19) and the rank-8 mod-101 result that adjacent-pair divisibility kills the remaining 19-dimensional obstruction (code not in the repo).

**Status.** Constrained induction (3) (cyclic character + reflection + divisibility by adjacent pair sums) survives one rank-8 modular test as reported; unproved.

## 65. Two-component presentation of the rank extension (memo of 2026-11-28)

Script: `experiments/linear_alternation/two_component.py` (integral reduction in R_m = Z[x_1..x_r]/(h_3..h_m), r = m-2, triangular Gröbner basis h_{i+2}(x_i..x_r) with leading x_i^{i+2}; recurrence (3) for A_m + B_m v = prod_{i<r} (E_i + v) mod v^2 + S v + T).

**Reproduced (exact):** for m = 4..8 the pair (S A_m F_{m-1}, S B_m F_{m-1}) in R_m has 2+2, 10+8, 41+47, 153+202, 583+829 nonzero coefficients (totals 4, 18, 88, 355, 1412 = sizes of the full normal forms of F_m, §60) and joint content 1, 1, 2, 2, 2 = gamma_m. So C_m = R_m[v]/(v^2 + S v + T) is an integral free rank-2 presentation and the vanishing criterion (4) (F_m = 0 iff S A_m F_{m-1} = S B_m F_{m-1} = 0 in R_m) holds over Z, hence in every characteristic. It is also a much cheaper way to compute gamma_m (R_m has rank m!/2); m = 9..11 running (`two_component_out.txt`), which should settle gamma_10 directly.

**Comment.** As stated, product persistence (P) for the genuine H = F_{m-1} is the induction step itself; a proof needs a class of inputs containing F_{m-1} (e.g. the constrained class of §64) on which (P) holds. Open.

**§65 update.** m = 9 via the two-component presentation: 2219 + 3324 = 5543 nonzero coefficients, content 1, matching the direct gamma_9 = 1 of §60. m = 10 running.

## 66. Principal annihilator theorem for pair sums sharing a variable (report of 2026-11-28)

Script: `experiments/linear_alternation/ann_check.py` (mod-p linear algebra in C_m, degree by degree; since (Q_B) resp. (v Q_B) is always inside Ann(P_B), equality is checked by comparing dimensions).

**Odd case: proof checked by hand.** In C~_m = k[x]/(e_1..e_{m-1}), prod_{i<m}(X - x_i) = X^{m-1} + v X^{m-2} + ... + v^{m-1}, so P_B Q_B = (-1)^{m-1} q(-v) = v^{m-1} for odd m; C~_m is free over k[v] (splitting algebra), so P_B Z = v^m W gives v^{m-1} Z = v^m Q_B W, hence Z = v Q_B W. Complete and correct.

**Numerically verified (both parities):** Ann(P_B) = (Q_B) (m even) / (v Q_B) (m odd) in every homogeneous degree for m = 4, 5, 6 and B = {1}, {1,2}, {2,3}, modulo 101, and also modulo 7 (m = 5) and 11 (m = 6), the smallest admissible primes. The even-case freeness/saturation argument was not checked line by line, but the data agree with it.

**Also verified:** the Gr(5,10) Pieri matrix of multiplication by e_1 from degree 12 to 13 (20 x 20) has determinant -143 = -11 * 13, so multiplication by a longer subset sum can lose rank at the admissible primes 11 and 13 (for m = 10). Generic integral-pivot arguments for longer factors are impossible.

**Not reproduced:** the rank-7 three-edge counterexample K (stated analytically via Pieri); the filtration description (8)-(9).

**Consequences (accepted):** F_m = 0 iff Z_m in (v Q_m) (odd m) / (Q_m) (even m), Z_m = F_{m-1} prod_{i=2}^{m-3}(E_i + v); at odd m, F_m = 0 implies F_{m-1} prod_{i=2}^{m-3} E_i = 0 in C_{m-1}. The remaining longer-interval factors are open.

## 67. Dual certificate propagation plan (memo of 2026-11-28)

Script: `experiments/linear_alternation/monomial_ann.py`.

**Verified:** Ann(prod_{i in I} x_i) = (prod_{i not in I} x_i) in C_m in every degree, m = 4, 5, 6, I = {1}, {1,2}, {2,3}, {1,m}, mod 101. Hence (as the memo says) at even upper rank the pair-annihilator restriction is equivalent to x_1 x_n D_n = 0, i.e. the old linear boundary condition F_n Q'(0) = 0: the pair theorem adds information only at odd upper rank.

**Comment on Route A.** A chain of single markers with admissible ratios already exists through rank 8 in Schubert coordinates (§63, reported insertion chain with coefficients 1, 1, -1, -2, 30, -168; ratios 1, -1, 2, 15, -28/5, all units in Z[1/(m+1)!]). The open problem is a uniform rule generating the chain and a proof of the ratio, i.e. the identity (9) or an equivalent. Not attempted computationally here (the lifting element eta = h_r(u,v), the identities (2)-(10) were not tested).

**Status.** Plan only; no new theorem. Open.

## 68. Block elimination theorem; single-Schubert-coefficient chains die at rank 9 (report of 2026-11-28)

Script: `experiments/linear_alternation/block_elim.py`.

**Reproduced (exact):**
- Block constant: sum_{|I|=b} prod_{i in I, j not in I} (a_i + a_j)/(a_i - a_j) = c_{m,b} = 0 if m even and b odd, else C(floor(m/2), floor(b/2)), for all 2 <= m <= 10 and all b (random rational points).
- Direct coinvariant normal forms: P_{U,V} = prod_{i in U, j in V}(x_i + x_j) reduces to exactly c_{m,b} * prod_{i in U} x_i^{m-b} (a single basis term) for m = 4, 5, 6 and all b, with constants 0,2,0 / 1,2,2,1 / 0,3,0,3,0.
- Degree obstruction (elementary): after removing the at most 2b crossing adjacent-pair factors, the restriction is nonzero only if b(m - b - 2) <= m, which fails for 2 <= b <= m-2 once m >= 9 or so; block elimination alone cannot carry the induction.
- Rank-10 two-coefficient certificate: 609640 * (-1396199) + 485409 * 1753529 = 1 (arithmetic only; the coefficients a_{10,sigma}, a_{10,tau} were not recomputed here).

**Not reproduced:** the Schubert statistics for m = 9, 10 (5524 / 21670 nonzero, 2 / 0 admissible units, no surviving insertion chain at rank 9). If correct, the single-coefficient chain of §63/§67 stops at rank 8 and any marker must combine several Schubert classes.

**Status.** Two shortcuts closed (multi-block pair elimination, single-coefficient chains). Uniform multi-coefficient conservation law still missing.

## 69. Local linear-product markers and complementary-variable transfer (report of 2026-11-28)

Script: `experiments/linear_alternation/local_markers.py` (brute-force alternation over S_m at integer points, t interpolated; P_{m,1}(t) = (1/m) Alt(f_m W_{m,1}) / Delta).

**Reproduced (exact, m = 3..8):** P_{m,1}(t) = -t + t^2; t - t^3; t - 3t^2 - 3t^3 + t^4; 4t - 7t^2 - 30t^3 - 7t^4 + 4t^5; 28(t, 11t^2, ...) i.e. (0, 28, 308, 340, -340, -308, -28); (0, -966, -16032, -39756, 0, 39756, 16032, 966). Contents 1, 1, 1, 1, 4, 6 (matching the report's k = 1 column), the reflection symmetry (8), and [t]P_{m,1} = +-kappa_{m-1,1} (the one-run identity (7)) in every case.
- Rank-10 Bézout from the quoted coefficients: 252735822 * (-359616276) - 32887651 * (-2763587923) = 1 ([t]P_{10,1} = kappa_{9,1}).
- Identity (1) prod_{i not in A} x_i = (-1)^{m-r} h_{m-r}(x_A) follows from prod_i (1 + x_i z) = 1 in C_m (checked by hand).

**Not reproduced:** the m = 9..11 polynomials and the other cyclic offsets k; the transfer formula (3)/(5) as a computation.

**Status.** The one-run part of the rank transfer is exact; the multi-run correction R_{m,j} is the open term. Open.

## 70. Orbitwise conservation: obstruction and refined run patterns (report of 2026-11-28)

Script: `experiments/linear_alternation/v8_check.py` (uses `local_markers.py`).

**Reproduced (exact):** P_{8,2}(t) = (0, -1662, -432, 30366, 0, -30366, 432, 1662) (so [t]P_{8,2} = -1662 = alpha_{7,2}, the §19 boundary entry, consistent with the one-run identity). The lower combination V_8 = -4[t]P_{8,1} - 22[t^2]P_{8,1} - 7[t^3]P_{8,1} - 35[t]P_{8,2} + 13[t^2]P_{8,2} - 14[t^3]P_{8,2} equals 262290 = 2 3 5 7 1249, which is 1 mod 73 as stated. Over Z it contains the prime 1249 > 9, so it is a mod-73 witness only, not an integral one (as the report itself cautions).
- The boundary-moving identity x_j M_{S u {j}} = x_{j+1} M_S is immediate from the definition of M_S.

**Not reproduced:** the orbit-matrix span/intersection dimensions (2,2,2 / 2,2,2 / 9,9,5 / 15,9,0 at p = 31, 43, 113, 73), the run-pattern recovery dimensions (0, 0, 0, 4, 5 of 9), and the 26-term upper certificate.

**Status.** Aggregated cyclic markers cannot give an orbitwise conservation law at 8 -> 9 (as reported); three-run patterns recover part of the lower witness space modulo 73. No integral or uniform identity. Open.

**§65 update.** The two-component computation at m = 10 was killed (out of memory, ~15 GB limit); m = 11 was stopped. gamma_10 = 1 therefore rests on the reported edge-splitting chain (§60/§61), not on a direct computation here.

## 71. Integer-lifting proposition; mixed-offset orbit saturation at 9 -> 10 (report of 2026-11-28)

Script: `experiments/linear_alternation/lift_prop.py`.

**Proposition (lifting).** If rank_Q Z_A = rank_{F_p} Z_A for the zero-sum incidence matrix Z_A of A, then A has a valid ordering. Proof checked: with Z_A = U D V (Smith form), equal ranks means no nonzero invariant factor is divisible by p, so (V a)_i = 0 mod p on the nonzero-factor coordinates; lifting those to 0 gives b in Z^k with Z_A b = 0 and b = a mod p; b has distinct nonzero entries; an ordering of b with distinct partial sums (integer case) transfers to A, because any block summing to 0 mod p is a row of Z_A and hence sums to 0 exactly in b. Sound, with one external dependency: rearrangeability of finite sets of distinct nonzero integers ("integer rearrangement theorem"), which must be cited; it is not proved in this repo. This is the Smith-normal-form (torsion-correct) version of the row-span certificate discussed in the 2026-11-26 audit (Contract C).
- Example A = F_11^x: 92 zero-sum proper subsets; rank over Q = 10 (rational kernel 0), rank over F_11 = 9; yet 1, 2, 4, ..., 2^9 has distinct partial sums. So the rank condition is sufficient, not necessary; torsion cases (notably full or near-full sets) are exactly the ones it misses.

**Mixed-offset saturation (reported, not reproduced).** 407 lower orbits at rank 9 -> 10, 875 balanced-exponent markers with at most 4 missing variables, upper rank 297 = number of active orbit rows; three maximal minors with gcd 2^26 3^319, row contents with primes 3 and one exceptional factor checked separately mod that prime; conclusion: every lower marker column lies in the upper orbit span over Z[1/6]. Not reproduced (the archive is not in the repo). Checked only: [t]P_{9,1} = 366468 = -kappa_{8,1}, and 186239 * 366468 + 15655 * (-4359670) = 2.

**Status.** Finite-range test available via the proposition (plus the integer theorem); orbitwise conservation at 9 -> 10 reported repaired with mixed offsets; no uniform statement. Open.

## 72. Common-sum pair sets: a direct construction (report of 2026-11-28)

Script: `experiments/linear_alternation/common_sum_pairs.py`.

**Theorem (reported).** If A in F_p^x is a disjoint union of pairs {a_i, b_i} with a_i + b_i = s != 0, then A has an ordering whose partial sums including the initial 0 are distinct; with one extra unpaired element (prepended) the nonempty partial sums are distinct. Construction after scaling to s = 1: pairs {-d, 1+d}, 1 <= d <= h-1 (p = 2h+1); odd-indexed parameters increasing, oriented (-d, 1+d); even-indexed parameters decreasing, oriented (1+d, -d).

**Verified exhaustively (exact):**
- Every parameter set d in {1..h-1} for every prime 5 <= p <= 37 (157100 sets): the construction gives distinct partial sums including the initial 0 in all cases.
- Every such set plus every possible unpaired element x, primes 5 <= p <= 23 (16254 cases): nonempty partial sums distinct in all cases.
- The proof (boundaries 0..r; left midpoints j - d_{2j+1} < 0 strictly decreasing; right midpoints r - j + d_{2j+2} > r strictly increasing; total spread d_r + d_{r-1} + 2 <= p - 2) was checked by hand and agrees with the data.
- F_23 example d = (1,2,3,5,7,8,10): partial sums 0,22,1,21,2,18,3,16,4,13,5,11,6,9,7 as stated; zero-sum incidence matrix (712 rows) has rank 14 over Q and 13 over F_23, so the §71 lifting proposition does not apply but the construction does.

**Corollary (restatement).** Every A in F_p^x with A = s - A for some s != 0 (the map x -> s - x has at most the one fixed point s/2) is covered. Sets with A = -A (s = 0) are not covered; these are the symmetric case singled out in the 2026-11-26 audit.

**Status.** A genuine, elementary all-p theorem for a structured class, independent of the Vandermonde machinery. Novelty relative to the literature not checked.

## 73. Rank-11 mixed-offset transition; elementary-relation independence; attempt on A = -A (2026-11-28)

Scripts: `experiments/linear_alternation/elem_relations.py`, `symmetric_zigzag.py` (+ `symmetric_zigzag_29_31.txt`), `zigzag_rules.py`.

**Reproduced (exact):**
- Counts at m = 11: central trinomial T_11 = 25653, so 2332 non-constant balanced cyclic patterns; 50 reflection-fixed; effective (2332 - 50)/2 = 1141. Binary necklaces of length 11: 188, of which 64 reflection-fixed, antisymmetric dimension 62. Hence rank H_11 <= 1141 - 62 = 1079 (given the independence theorem), matching the report.
- Identity (1): R_A = e_{|A|} prod_{i not in A} x_i = sum_{Z subset A, B subset A^c, |Z|=|B|} M_{Z,B}, checked symbolically for every A, m = 4..7.
- Antisymmetric independence theorem (2): the reflection-antisymmetric combinations R_A - R_{JA} are linearly independent as polynomials, m = 4..7 (ranks 6/6, 12/12, 28/28, 56/56).
- Not reproduced: the mod-31/41 ranks (1078, 412, 1141, intersection 349) and the unit witnesses (archive not in the repo). The rational obstruction "complete recovery impossible at 10 -> 11" follows from the bound above together with the reported modular joint rank 1141.

**Attempt on the symmetric case A = -A (own work, not a proof).** §72 covers A = s - A with s != 0; A = -A is the remaining symmetric case. Zig-zag ordering: choose representatives d_i of the pairs {d, -d} and an order, play d_1, d_2, -d_1, d_3, -d_2, ..., d_r, -d_{r-1}, -d_r; partial sums are d_1, d_1+d_2, d_2, ..., d_{r-1}+d_r, d_r, 0. Validity: the adjacent sums d_i + d_{i+1} are pairwise distinct and avoid every d_j (nonzero automatically).
- Exhaustive search: a valid choice exists for every symmetric set A = -A in F_p^x for every prime 5 <= p <= 31 (52067 sets, including A = F_p^x), no failures.
- Simple deterministic rules (increasing/decreasing positive representatives, alternating signs, high-low interleaving, odd-increasing/even-decreasing) fail on 71-90% of sets, so existence currently relies on search; no explicit rule and no proof.

**Status.** Conjecture not closed. New: elementary-relation independence verified; zig-zag conjecture for A = -A (a concrete combinatorial statement: a Hamiltonian-path-type choice of signs and order with distinct adjacent sums avoiding the representatives) holds for all p <= 31.

## 74. Lifting a prescribed pairing: exact orientation criterion (report of 2026-11-28)

Script: `experiments/linear_alternation/pairing_example.py`.

**Criterion (checked by hand).** For a zero-sum set split into pairs in a fixed cyclic order with distinct boundary vertices B, the pairs can be oriented into a valid ordering iff every component C of the midpoint multigraph satisfies |E(C)| <= |V(C) \ B|. Proof sound: |E| >= |V| - 1 for connected C forces a tree with at most one boundary vertex or a unicyclic component with none, and the stated rooting/orientation assigns distinct non-boundary midpoints.

**Example (verified exhaustively).** In F_11 the pairs {1,2}, {6,10}, {3,5}, {8,9} admit no valid ordering with pairs kept together (0 of the 4! * 2^4 = 384 block orderings), while 1, 2, 3, 10, 5, 8, 6, 9 is valid (partial sums 1, 3, 6, 5, 10, 7, 2, 0).

**Comment.** Any valid ordering of an even zero-sum set, cut into consecutive pairs, gives a pairing with distinct boundaries that satisfies the criterion. So "every even zero-sum set admits a pairing and cyclic order meeting the criterion" is equivalent to the conjecture for even zero-sum sets; the criterion removes only the 2^r orientation choices, not the core difficulty. Useful as a search-space reduction, not as a weaker target.

## 75. Rank-12 obstruction for balanced markers; weighted insertion differential (report of 2026-11-28)

Scripts: `experiments/linear_alternation/insertion_checks.py`, `char_counts.py`.

**Reproduced (exact):**
- Full kernel theorem: the kernel of (c_A) -> sum_A c_A R_A is exactly {c_A = d_{|A|}, d_j = -d_{m-j}} (dimensions 2, 3, 3, 4 for m = 4..7, spans equal to the predicted family).
- Weighted insertion differential: D_n D_{n+1} W = 0 for random functions W of the edge tuple, n = 4..7 (exact rational arithmetic; the two insertion orders cancel through Q'(v_i)Q'(v_j)(v_j - v_i) antisymmetry).
- Dimension counts with rotation character +1, reflection character -1: balanced patterns 1141 (m = 11), 2987 (m = 12); binary relations 62, 128; so rank H <= 1079 and 2859, matching the report. Caveat: at even m the residual class has rotation character (-1)^{m-1} = -1; with that character the counts would be 3107 - 190 = 2917. The reported observed rank 2859 matches the +1 choice, so the orbit normalisation presumably absorbs the sign; this should be stated explicitly in the certificate.

**Not reproduced:** the mod-67 ranks (2859, 1079, joint 3938), the minor with det = 7 mod 67, the pre-Galois-averaging intersections, and the exactness/contracting-homotopy statement for the augmented-simplex complex (plausible; not run).

**Status (agreed).** Balanced mixed-offset orbitwise conservation is ruled out as a uniform induction at 11 -> 12 (given the reported ranks). Insertion is exactly solvable rationally, but the solutions carry cycle-dependent denominators (1/Q'(v_i)) and are not degree-m polynomial markers. Open: a different certificate or conservation across distinct orbits.

## 76. Pairing equivalence; transposition descent fails (report of 2026-11-28)

Script: `experiments/linear_alternation/swap_descent.py`.

- The report's two-direction proof that pairing existence (with the §74 midpoint criterion) is equivalent to the conjecture for even zero-sum sets agrees with the remark in §74.
- **Verified:** in F_11 the cyclic order (8,3,5,10,6,2,1,7,9,4) sums to 0, has vertices 0,8,0,5,4,10,1,2,9,7 (only 0 repeated, defect 1), and all 45 transpositions give defects {1: 11, 2: 18, 3: 13, 4: 3}; none reaches 0. Strict descent by single transpositions can stall even on F_p^x, where valid orderings exist.

Merger conservation / determinant checks for the previous report (§77) are running (`merger_checks.py`).

## 77. Merger conservation and the determinant cycle-cover certificate (report of 2026-11-28)

Script: `experiments/linear_alternation/merger_checks.py`.

**Reproduced (exact enumeration):**
- Merger conservation (1): m G(A) + 2 B_1(A) = 2 sum_{a<b} G(A_ab) (A_ab labelled multiset) on 40 zero-sum sets (p = 7, 11, 13; m = 4, 5, 6; all sizes for which zero-sum sets of distinct nonzero elements exist). Double-counting proof sound.
- Determinant coefficient formula (5): [X_A] det(I - M) = sum over zero-sum set partitions of prod (-p) (|S|-1)!, against a direct signed count of cycle covers: p=7 {1,6,2,5}: 7; {1,2,4}: -14; {3,4}: -7; p=11 {1,10,2,9}: 55; {1,2,8}: -22. All match. Consequence (6): [X_A] D = -p(m-1)! mod p^2, nonzero for m < p, so every zero-sum A in F_p^x (m < p) is the displacement set of a permutation (a vertex-disjoint cycle cover). Sound.
- A = {1,-1,2,-2}, p = 11: G = 2, and coefficient 55 = -66 + 121 gives sum_k (-1)^k C_k = 5 = -G + C_2 with C_2 = p - 4 = 7. As stated.
- p = 11, A = {1,2,3,4,5,7}: G(A) = 44 = 0 mod 11, so unsigned cycle counts can vanish mod p.
- Minimal-merger theorem: greedy proof checked by hand (at most one bad edge while two or more remain; final partial sum -(a+b) != -b). Sound.

**Not reproduced:** the signed three-merger exterior identity (3) and the A = -A, m = 0 mod 4 vanishing of Omega.

**Status.** Genuine all-rank results: a cross-orbit counting conservation law, the existence of cycle covers, and Graham for sets with a minimal-zero-sum merger. Missing step: consolidating a cycle cover into a single cycle (equivalently, the switch-graph dynamics cannot be trapped in failed expansions). Open.

## 78. Exact collision term B_1 via lower cycles (report of 2026-11-28)

Scripts: `experiments/linear_alternation/collision_decomp.py`, `full_f11.py`.

**Reproduced (exact enumeration):**
- Decomposition B_1(A) = sum over unordered zero-sum splits {S,T} and valid cycles C on S, D on T of u(V(C), V(D)) (number of translations with exactly one common vertex): holds on all 19 tested sets (p = 11, 13; sizes 5-7, including {1,2,3,4,5,7}). Cutting/gluing proof sound.
- {1,2,3,4,5,7} in F_11: G = 44, B_1 = 68, M = 200 = 3*44 + 68 (the report's table entry "54" is a typo; its text says 68).
- F_11^x: G = 838, B_1 = 21930, M = 26120 = 5*838 + 21930.
- Side observation: in these tests G and B_1 depend only on |A| for sizes 5 and 7 (G = 12 / 120; B_1 = 12 / 360) but not for size 6 (G = 32 or 44).

**Not reproduced:** the size-only upper bound on u (Pollard truncation and the multiplicity-k counting bound) and the bound values 84 and 53316.

**Status.** Existence reduces to the strict inequality M(A) > B_1(A), with B_1 expressed exactly through lower cycles; size-only bounds on u are too weak already for F_11^x. Open.

## 79. Moment bounds for the collision term; F_17^x instance (report of 2026-11-29)

Script: `experiments/linear_alternation/moment_construction.py`.

**Checked:**
- Arithmetic for F_17^x: with the reported M = 1072984064 and B_1 = 946808544, G = 2(M - B_1)/16 = 15771940, consistent with M = (n/2) G + B_1. The values M, B_1, U_3, U_4 themselves were not recomputed (15! cyclic orders; out of reach for brute force here).
- Moment-indistinguishability construction (by hand and numerically): with Y a Sidon-type k-set and X built from separately translated copies of the nonempty even-size (resp. odd-size) subsets of Y with disjoint difference sets, both constructions have equal size and equal F_1..F_d (d = k - 1) while the odd one has exactly k more singleton translations. Built in F_100003: k = 3: even (6, F = [18, 3], singletons 12), odd (6, [18, 3], 15); k = 4: even (16, [64, 12, 4], 48), odd (16, [64, 12, 4], 52). F_j matches C(k,j) 2^{k-j-1}.
- The extension to genuine cycles (fresh interpolating vertices, distinct zero-sum labels) was not tested; the argument is plausible.

**Status.** No fixed number of overlap moments determines the pairwise collision count, so a moment-based proof of M > B_1 can only work through an aggregate overestimate; U_4 < M at p = 17 shows this can succeed in instances. No uniform control. Open.

## 80. Explicit constructions: all centrally symmetric sets, and two-coset unions (report of 2026-11-29)

Script: `experiments/linear_alternation/symmetric_construction.py`.

**Symmetric sets A = -A (all primes; proof checked by hand).** Scale a chosen pair to {+-h}, p = 2h+1; take the other representatives h > d_1 > ... > d_m > 0; path P: 0, d_1, d_1 - d_2, ... (steps d_1, -d_2, d_3, ...) stays in [0, d_1] with distinct vertices; the cycle P, +h, (h+P) reversed, -h is simple because the two vertex sets lie in the disjoint intervals [0, d_1] and [h, h + d_1]. This gives an explicit valid ordering for EVERY A = -A in F_p^x. It supersedes the §73 zig-zag search (which only had computational evidence through p = 31). The chord-crossing argument gives G(A) >= n for n >= 6, hence M - B_1 = nG/2 >= n^2/2.
- Verified exhaustively for all 52067 symmetric sets, primes 5..31: every connecting pair gives a valid cycle; every set with n >= 6 has at least n distinct directed cycles from the construction.

**Two-coset unions A = H u cH, cH != +-H (proof checked numerically).** The order 1, b, lambda, lambda b, ..., lambda^{q-1}, lambda^{q-1} b (lambda a generator of H, b in cH) is simple for some b, by the degree count on (X + lambda)^q - (X + 1)^q; distinct generators give distinct cycles, so G >= phi(q).
- Verified for all 332 such unions, primes 5..31: a simple cycle always exists, and at least phi(q) of them.

**Combined with §72:** every set symmetric about a point (A = s - A for some s, including s = 0), plus one extra element when s != 0, is rearrangeable for every prime. Novelty relative to the literature not checked; symmetric-set results may be known.

**Status.** Two structured classes closed for all p by explicit constructions; the general (asymmetric, non-coset) zero-sum case remains open.

## 81. Noncircular lower bound for M(A) from size n-1 sets; conditional anticoncentration gap (report of 2026-11-29)

Script: `experiments/linear_alternation/lower_count.py`.

**Reproduced (exact enumeration):**
- 2M(A) = sum_{a in A} W(A \ {a}) (W = linear orderings with distinct nonempty partial sums) on 18 zero-sum sets (p = 11, 13; sizes 5-7), and for F_11^x: sum_a W = 52240 = 2 * 26120. The bijection (first edge b, closing with the distinguished merged edge a+b) is sound.
- F_11^x, a = 1, B = {2..10}: W(B) = 5224, of which 4386 valid orderings hit 0 and 838 avoid it (838 = G(F_11^x), §78); B has exactly 4 zero-sum pairs, so Pr(s_2 = 0) = 4/36 = 1/9 > Pr(E) = 5224/9! ~ 0.0144.

**Consequence.** At a minimal zero-sum counterexample, M(A) >= n/2 from lower-rank existence alone. G(A)/(n-1)! = Pr(E) - sum_j Pr(E and s_j = 0) exactly, but unconditioned subset-sum anticoncentration bounds already exceed Pr(E) at p = 11, so the missing input is anticoncentration of prefix sums conditioned on distinctness, which Pham-Sauermann does not supply directly. Open.

## 82. Avoidance bound when deleting two elements leaves a zero-sum-free set (report of 2026-11-29)

Script: `experiments/linear_alternation/zsf_bound.py`.

**Proposition.** If A is zero-sum, |A| = n >= 3, and R = A \ {a, b} is zero-sum-free for some distinct a, b in A, then G(A) >= (n-2)!/3. Proof checked by hand: adjacent swap at the unique hit position moves only s_j and by x_{j+1} - x_j != 0; zero-sum-freeness forbids nested T_j strictly inside T_k with equal sums, so each avoiding permutation has at most two preimages; appending b, a closes a simple cycle through the fresh vertex z = -a.

**Verified:** 297 zero-sum sets satisfying the hypothesis (p = 11, 13, 17; n = 4..7): G(A) >= (n-2)!/3 in every case, and at least 1/3 of the permutations of R avoid z (observed minimum fraction 0.500, so the constant 1/3 may not be sharp).

**Status.** Unconditional positive margin for this class (sets with a zero-sum-free (n-2)-subset); the obstruction for general R (equal-sum nested sets, new collisions created by the swap) is as stated. Open in general.

## 83. Certification approach; torsion audit of rational row-span tests (memo of 2026-11-29)

**Verified (exact):** A = {1,2,3,4,5,6,7,11} in F_13 is zero-sum; the seven subsets {3,4,6}, {2,5,6}, {2,4,7}, {6,7}, {2,11}, {4,5,6,11}, {3,5,7,11} all sum to 0 mod 13; their 7x7 incidence matrix on coordinates (2,3,4,5,6,7,11) has determinant exactly 13. So rational row-span reasoning (which would "prove" every coordinate is 0) fails at p = 13 > |A| on a genuine zero-sum instance. This is the torsion issue flagged in the 2026-11-26 audit (Contract C); a verifier must certify p does not divide the clearing denominator at every leaf.

**Procedure (checked for soundness).** Fixed-n branch-and-bound over F_p: maintain the span L of recorded zero-sum interval rows (with a_0 eliminated); prune if no admissible tuple lies in L-perp; otherwise find a cyclic order with no interval forced to vanish and branch on its intervals (rank increases, depth <= n-1). Above the Hadamard cutoff floor(n^{n/2}/2^{n-1}) (32, 1458, 131072, 19531250, 278624678 for n = 8, 12, 16, 20, 22) every recorded minor is a unit mod p and the Smith-form lift of §71 applies. As in §71 this uses the integer rearrangement theorem (citation needed).

**Not done:** the CDFV (Costa-Della Fiore-Fontana-Vena) preprint itself was not available here; its proof trees have not been audited. Recommendation recorded: re-run their leaves with exact arithmetic, keep the exceptional primes (divisors of actual certificate determinants), and close each leaf in its claimed characteristics.

## 84. Unconditional torsion-correct certification for small zero-sum sizes (own work, 2026-11-29)

Script: `experiments/certify/tree.py` (exact Fractions/sympy; logs `tree_7_8.txt`).

**Method.** Coordinates a_1..a_{n-1}, a_0 = -sum. Rows = 0/1 vectors of zero-sum cyclic intervals (complement if the interval contains a_0). A node closes when some forbidden relation (a_i = 0, a_i = a_j, a_0 = 0, a_0 = a_i) lies in span_Q of its rows; the leaf can fail only at primes dividing the denominators of every closing certificate (intersection over certificates). Otherwise choose a cyclic order with no interval in span_Q(rows) and branch on its intervals. Branching is valid at every prime (a counterexample has no valid cyclic order, so one interval of any order sums to 0), and leaf closure is valid at every prime coprime to its certificate denominators. No use of the integer rearrangement theorem or the Hadamard cutoff.

**Results.** n = 4: 6 nodes, 3 leaves; n = 5: 27 nodes, 21 leaves; n = 6: 403 nodes, 331 leaves; no stuck nodes and no exceptional primes. So every zero-sum set of distinct nonzero elements of size <= 6 in any F_p has a valid ordering, unconditionally. n = 7, 8 running (log above / addendum).

**§84 addendum (n = 7).** 11223 nodes, 9530 leaves, no stuck nodes; the only exceptional prime is 2 (118 leaves), where no 7-element subset of F_2^x exists. Hence every zero-sum set of size 7 in every F_p has a valid ordering, unconditionally. n = 8 running.

## 85. Audit of the released CDFV search trees (report of 2026-11-29)

Script: `experiments/certify/cdfv_root_gap.py`.

**Reported (not rerun here; the release and replay archive are not in the repo):** exact integer replay of the released Costa-Della Fiore-Fontana-Vena trees for 3 <= n <= 22; the only prime ever excluded by a leaf certificate is 2 (n = 22: 1656 of 11,586,312 zero-sum leaves, 2595 of 18,152,422 default leaves; no odd prime anywhere). So the torsion concern of §83 does not bite on the released leaves.

**Coverage gap at the root (verified arithmetic).** In F_1009, P = (3, 7, 20, 21, ..., 36, -473) has length 20 and sum 13; (P, -13) has distinct nonempty partial sums. Splitting the last edge: (P, -10, -3) repeats the partial sum 3 (positions 1, 21), with unique proper nonwrapping zero interval positions 2..21 (length 20); (P, -3, -10) repeats 10 (positions 2, 21), unique interval 3..21 (length 19). The short complementary blocks wrap around the end, so a root that only generates nonwrapping intervals of length <= 12 (as reported for the release: 176 intervals) misses both collisions. The claim that the release's generate_children produces exactly those 176 intervals was not checked here.

**Repair.** Fix one edge last and branch on every interval of lengths 2..n-2 in the first n-1 positions (exactly one of a zero-sum block and its complement avoids the last edge). This is what `experiments/certify/tree.py` (§84) already does (complement rows for intervals containing a_0), so §84's results are not affected.

**Citation (closes the dependency noted in §71, §83).** N. Kravitz, "Rearranging small sets for distinct partial sums", Integers 24 (2024), A113, Theorem 2: every finite set of nonzero integers has an ordering with pairwise distinct nonempty partial sums. (Citation as provided in the report; not independently checked against the paper here.)

**Status.** The released CDFV range (n <= 22) is not a verified finite range until its trees are replayed with complete branching and the new leaves certified. Independent certification here: all primes for zero-sum sizes <= 7 (§84), n = 8 running.

## 86. Repaired fixed-size procedure; n = 8 exceptional primes (report of 2026-11-29)

Script: `experiments/certify/n8_primes.py`.

**Procedure (checked for soundness).** At a node with rational relation span R (total-sum row included): close if e_i or e_i - e_j lies in R (record exceptional primes); otherwise take an integer x in R-perp with distinct nonzero coordinates (exists: finitely many proper hyperplanes), order it by Kravitz's integer theorem (total 0, so no proper zero-sum interval), and branch on all intervals of lengths 2..n-2 in the first n-1 positions. Coverage: exactly one of a zero-sum cyclic block and its complement avoids the last position. Termination: each child row has nonzero dot product with x, so rank increases. This matches §84's tree (which picks the order by search instead of via x).

**Verified (exact):** zero-sum 8-sets in F_p containing 1 (scaling normalisation): 4 (p = 11), 26 (p = 13), 379 (p = 17); every one has a valid cyclic ordering. So the report's n = 8 tree (141,304 leaves, exceptional primes > 8 only 11, 13, 17) is closed at its exceptional primes. The leaf count and exceptional-prime list come from the report's run; §84's own n = 8 run is still in progress (its n <= 7 runs had no admissible exceptional primes, so exceptional primes depend on the branching choices).

**Remaining for the finite route:** a certified numerical n_0 for the large-set theorem (Kuang-Wang) and a complete certified replay through n_0 - 1. Neither exists yet.

## 87. Quantitative obstruction to the asymptotic-cutoff route; CDFV certificate method (memo of 2026-11-29)

Papers fetched locally (`papers/README.md`, `papers/fetch.sh`; PDFs not committed). Checked against the extracted text:
- Kuang-Wang: gamma = 2^-20, delta = gamma/10 (and alpha = delta/100) in the main proof; Lemma 8.8 requires min{...} >= 8 N^{-1/9500}. Recomputed: D > 6/alpha = 6,291,456,000 and k = ceil(n^alpha) >= 200 D^2 give log10 n > 2.296e10; the absorption condition with mu = 2^-60 p^{-2 gamma} gives log10 p >= 1.835e5.
- Nguyen-Tran-Vu: proof of Theorem 1.5 fixes eps = 10^-5, D = 400000; 2^{40D+3} n^{-eps} < 1 gives log10 n > 4.816e11.
These are barriers in the stated sufficient inequalities with the published parameters, not lower bounds on the true threshold; they show that constant extraction alone cannot reach the computable range (~20).
- Costa et al.: terminal certificates are rational row-span membership tests computed with numpy.linalg.matrix_rank (floating point); "clearing denominators" is not followed by a check that the denominator is coprime to the group exponent. Their claims (|A| <= 20; zero-sum <= 22; zero-sum without inverse pairs <= 23) therefore need exact replay with characteristic tracking plus the root-coverage repair of §85 before they count as verified.

**Comment on the proposed "compression lifting conjecture".** As stated (if A' = (A \ {a,b}) u {a+b} has a valid cyclic ordering then A does), it is not weaker than the conjecture: under a minimal-counterexample induction A' always has one, so the statement is exactly Graham for every zero-sum A admitting an admissible merge. The stronger "every valid ordering of A' lifts" is false (failed expansions, B_1 > 0, §77-§78). A genuinely weaker useful target would quantify lifting (some positive fraction of valid A'-orderings lift, cf. §81-§82).

## 88. Compression escape: local rigidity test (memo of 2026-11-29; own computation)

Scripts: `experiments/certify/escape_rigidity.py`, `escape_dense.py`.

**Checked by hand:** admissible merges exist for 5 <= n <= p-2 (Dias da Silva-Hamidoune |A +^ A| >= min{p, 2n-3} > n+1; zero-sum sets of size p-2 do not exist), with |E(A)| >= min{p-n-1, n-4}; the adjacent-swap identity (one vertex moves to u+v-w) and block-reversal reflection W' = u+v-W are correct. The "compression escape conjecture" is, like compression lifting (§87), equivalent to rearrangeability of A rather than weaker; its value is as a structural target.

**Exhaustive tests** (all admissible pairs; all valid compressed cyclic orders with the merged edge fixed; "blocked" = both a, b occupied; one-step escape = some block reversal of length >= 2 among the other edges gives a valid cycle missing a or b):

| p | n | sets | valid compressed cycles | blocked | blocked with no one-reversal escape |
|---|---|---|---|---|---|
| 11 | 5 | 15 | 366 | 0 | 0 |
| 11 | 6 | 15 | 1296 | 76 | 0 |
| 13 | 6 | 10 | 1056 | 76 | 0 |
| 13 | 7 | 6 | 2610 | 400 | 0 |
| 17 | 7 | 4 | 2834 | 308 | 0 |
| 11 | 8 | all 4 normalized | 2880 | 864 | 0 |
| 13 | 9 | all 12 normalized | 58788 | 18720 | **126** |
| 13 | 10 | 4 of 5 normalized | 55936 | 24016 | **720** |

- **Local rigidity (one reversal) is false:** rigid blocked compressed cycles exist at p = 13, n = 9 (e.g. A = {1,2,3,4,5,6,8,11,12}) and n = 10 (e.g. {1,2,3,4,5,8,9,10,11,12}).
- **But in every tested case, every admissible pair (not just one) has some compressed cycle that is directly liftable** (a or b unoccupied): 24/24, 117/117, 32/32 pairs in the dense cases. So the empirical pattern is the strong form "every admissible merge has an escaping compressed cycle", while repair from an arbitrary blocked cycle can need more than one reversal.

**Status.** Escape across the space of compressed cycles holds in all data; repair from a given cycle by one reversal does not. Open.

## 89. Private-witness boundary identities; bounded obstruction conjecture: first data (memo of 2026-11-29; SAT experiment own)

Script: `experiments/certify/bounded_obstruction.py` (pysat/Glucose; variables = splits, covering clause per circular order up to reflection, exclusion clause per minimal subfamily (size <= K) whose incidence rows plus the all-ones row force e_i or e_i - e_j over Q).

**Checked by hand:** after the boundary transposition, any new zero-sum interval contains exactly one of the two swapped elements, and only the boundary vertex moves (0 -> y - x), giving condition (2). Large-characteristic criterion: for p > C(n+1, 2) the C(n+1, 2) forbidden hyperplanes cannot cover ker M, so for such p counterexamples correspond exactly to covering families forcing no forbidden relation. The bounded obstruction conjecture is genuinely stronger than Graham.

**Minimal witness size K_n (over Q):** K_5 = 2 (45 pairwise witnesses), K_6 = 2 (165), K_7 = 3 (490 pairwise witnesses leave the system SAT; adding 1785 triple witnesses makes it UNSAT). n = 8 running (`bounded_obstruction_8.txt`).

**Status.** K_n grows from 2 to 3 between n = 6 and 7; whether it stays bounded is the open question the experiment probes. (Over Q only; per-prime forcing not yet included.)

## 90. Uniform torsion transfer for bounded certificates; R(n) data (memo of 2026-11-29)

**Checked:**
- Torsion transfer: if w in rowspan_Q(M) with M = (all-ones; r split rows), then det(B) w = u^T N with B a k x k binary minor, k <= r+1, so w in rowspan_Fp(M) for p > (k+1)^{(k+1)/2}/2^k. Bounds for r = 2, 3, 4, 5, 6, 8, 10, 12 recomputed: 2, 3, 6, 14, 32, 195, 1458, 12867 (independent of n). Proof sound.
- Signature characterisation: the row span consists of functions affine in the membership signatures v_i, so equal signatures force equal coordinates; e_i in the span iff v_i is outside the affine span of the others; the e_i - e_j criterion is as stated. Sound.
- The extremal quantity R(n) is exactly the K_n of §89. Values: R(5) = 2, R(6) = 2, R(7) = 3, R(8) = 2 (n = 8: 1316 pairwise witnesses already give UNSAT, 21 s). Not monotone so far.

**Consequence (over Q, then transferred):** for n <= 8 every covering family contains a forcing subfamily of at most 3 splits, so by the transfer bound (r = 3 gives 3) the obstruction holds at every prime p > 3. This reproves Graham's conjecture for zero-sum sets of size <= 8 at all p >= 5 by a route independent of §84/§86 (and p <= 3 is vacuous for these sizes). If sup R(n) = r_0 < infinity, Graham would follow for all p above the r_0 bound plus a finite check, uniformly in n. Boundedness is unproved; n = 9 is the next test.

**Not checked:** the sparse-cover cardinality bound in the memo's Section 7.

## 91. Greedy extension and the missing rotation-extension theorem (memo of 2026-11-29)

- The memo retracts its opening claim of a construction refuting the bounded-obstruction conjecture: the construction does not establish the covering property. Bounded obstruction (sup R(n) < infinity) remains open; data R(5..8) = 2, 2, 3, 2 (§89-§90).
- Checked (elementary, correct): with codegree Delta_{k-1}(H) <= 1 a greedy linear ordering avoids forbidden k-intervals except possibly at the end; with K-1 interval lengths at most K-1 candidates are forbidden at each step, and for a valid prefix the forbidden candidates -(a_{m-j+1} + ... + a_m) are distinct; the number of valid one-step extensions is |R| - |(s_m + R) cap V|, so a maximal partial ordering has s_m + R inside V.
- Gap, as stated: a Posa-type rotation-extension theorem controlling occupied partial-sum vertices under reorderings of the used labels (reorderings change V, unlike in graph Hamiltonicity). Same gap as §77-§88 from another angle. Open.

**§84 note.** The n = 8 run of `tree.py` was stopped unfinished (the Python implementation with sympy certificate extraction is too slow at n = 8). Size 8 is covered independently by §86 (complete tree, exceptional primes 11, 13, 17 checked directly) and §90 (R(8) = 2 plus torsion transfer).

## 92. Strategy memo: Fourier anticoncentration specialised to F_p; conditional anticoncentration as the target (2026-11-29)

**Checked (hand):** N_k(t) = (1/p) sum_r w^{-rt} [z^k] prod_a (1 + z w^{ra}); for r != 0 the phases 2 pi r a/p (a in A) are n distinct points of the p-grid, so sum_a sin^2((theta + 2 pi r a/p)/2) >= sum_{|j| <= n/2} sin^2(pi j/p) ~ pi^2 n^3/(12 p^2) (n <= p); with |1 + z w| = 2|cos| and |cos x| <= exp(-sin^2 x/2) this gives |N_k(0) - C(n,k)/p| <= 2^n exp(-c n^3/p^2), useful for central k once n >> p^{2/3} (log p)^{1/3}. Correct, and standard in spirit (subset-sum equidistribution for dense sets in F_p).
- The memo's point that equidistribution alone cannot work is right: E X ~ C(n,2)/p, which is of order n for dense sets, so a union bound fails; joint/conditional control is needed. This is exactly the conditional-anticoncentration gap of §81 (F_11^x: a single unconditioned probability already exceeds Pr(no collision)).

**Plan recorded:** (i) conditional Fourier anticoncentration under structured permutation conditioning; (ii) bounded obstruction: compute R(9) before further reformulation (launched: `experiments/certify/bounded_obstruction_9.txt`); (iii) Vandermonde noncancellation kept as the algebraic track.

## 93. Explicit conditional anticoncentration in F_p (report of 2026-11-29)

Script: `experiments/certify/cond_anticonc.py`.

**Theorem (1).** For B in F_p with |B| = m distinct elements and S a uniform k-subset: |Pr(sum S = t) - 1/p| <= (m+1) exp(-k(m-k)(m-1)(2m-1)/(3 m p^2)), uniformly in t.
- Proof checked by hand: |1 + rho e^{i phi}|^2 = (1+rho)^2 - 4 rho sin^2(phi/2) with rho/(1+rho)^2 = q(1-q); the r-dilated phases are m distinct points of a rotated p-gon, so the j-th smallest distance is >= (j-1)/2 grid units and sin^2(pi d/p) >= 4d^2/p^2; the mode bound C(m,k) rho^k/(1+rho)^m >= 1/(m+1). Sound.
- Verified against exact subset-sum counts: 737 (B, k) families, p in {31, 37, 41, 53, 61}, random B with p/4 <= m < p: no violation; where the bound is < 1 the true deviation is at most 1.5e-8 times the bound (very conservative).
- Adaptive exposure (2) (exchangeability of unexposed labels) and the elementary short-interval bound min{1/(m-k+1), 1/(k+1)} (3) are correct.

**Gap (as stated by the memo).** Conditioning on exposed labels preserves the uniform reservoir; conditioning on non-collision of unexposed intervals does not. What is missing is a combinatorial repair/exposure scheme that keeps a reservoir of size >= eta p with both interval parts of size >= eps m for each event to be controlled. This is the absorption/local-repair component of the asymptotic proofs, now with an explicit F_p anticoncentration input.

## 94. Independent-switch reservoir (report of 2026-11-29)

Script: `experiments/certify/switch_bound.py`.

**Checked by hand:** each switch contributes |cos(pi t d/p)| to the Fourier coefficient; Hölder plus the frequency permutation t -> t d_j reduces to (2/p) sum_{t <= (p-1)/2} cos^r(pi t/p) <= sqrt(2/(pi r)) (cos x <= e^{-x^2/2} on [0, pi/2], integral comparison). Pairing lemma: after j pairs a fixed unused x has at most 2j bad partners, so a new pair exists while 4j < n-1 (bound floor((n+1)/4) holds, sometimes with room). Boolean-cube criterion: P is nonzero somewhere on {0,1}^m iff its multilinear reduction is nonzero over F_p.

**Verified numerically:** Pr(c + sum xi_j d_j = 0) <= 1/p + sqrt(2/(pi r)) on 720 random cases (p in {31, 61, 101}, r <= 12): no violation, max ratio 0.61.

**Limitations (as the memo says):** the bound is Littlewood-Offord scale (r^{-1/2}), much weaker than the permutation bound of §93; short intervals cross few pairs; long intervals share variables, so the symmetric local lemma needs about e n^2/p < 1, failing for dense sets. No repair or coefficient theorem; the Boolean multilinear noncancellation is another form of the open problem.

## 95. Exact repair criterion for adjacent switches; F_17 obstruction (report of 2026-11-29)

Script: `experiments/certify/switch_f17.py`.

**Criterion.** With fixed block boundaries B (distinct), each switch i has legal interior candidates U_i = {q_i + a_i, q_i + b_i} \ B; build the multigraph with one edge (or loop) per switch. An orientation avoiding all collisions exists iff every component has at most one cycle (the pseudoforest criterion of §74). A set of switches can stay independently free iff each lies in a distinct tree component. Proofs checked; sound. Consequence: at most p - n free switches.

**Verified (exhaustive over the 32 orientations):** blocks (11,12), (6,8), (9,15), (1,4), (16,3) in F_17: ten distinct elements, sum 0, differences +-{1, 2, 3, 4, 6} distinct, boundaries 0, 6, 3, 10, 15, yet 0 of 32 orientations are valid (five switches on the four candidates {1, 11, 12, 14}). Reordered blocks (11,12), (8,6), (15,9), (16,3), (1,4): boundaries 0, 6, 3, 10, 12 and 3 valid orientations, including both orientations of the last switch with the rest fixed (final interior vertex 13 or 16).

**Pairing lemma strengthened (checked):** a maximal family of disjoint pairs with distinct differences up to sign has >= ceil((n-1)/3) pairs (unused U has |U - U| <= 2j+1; Cauchy-Davenport gives 2|U| - 1 <= 2j + 1).

**Gap:** a block-order argument guaranteeing distinct boundaries and pseudoforest candidate graphs (with designated free switches in separate trees) for every zero-sum set. Open.

## 96. Counterexamples to universal block-order repair (report of 2026-11-29)

Script: `experiments/certify/blockorder_counter.py`. (§95 recorded the block-order statement as the open gap, not as a theorem; these examples show it is false as formulated.)

**Verified (exhaustive over all block orders and orientations):**
- Dense family: k = (p-7)/2 blocks, k-1 pairs of sum 1 from the orbits of x -> 1 - x plus E = {-1, -(k-2)}; distinct elements, sum 0, differences distinct up to sign. For p = 17, 19, 23 (5, 6, 8 blocks) no block order and orientation is valid. Proof (checked): with E last, the boundaries are 0..k-1 and both candidates k-2, 1 of E are boundaries.
- Eight-element example (-2,5), (1,-3), (4,-7), (6,-4) (block sums +-2, +-3, differences 7, 4, 11, 10): no valid block order/orientation at every prime 23 <= p <= 101, while the set has the valid ordering -2, 5, 1, 4, -3, -4, -7, 6 (partial sums -2, 3, 4, 8, 5, 1, -6, 0).
- {a, -a, b, -b} (p = 101): every valid cyclic order is isolated under adjacent swaps, so no free switch can be guaranteed even with a freely chosen pairing.

**Conclusion.** Universal repair fails both with prescribed pairings (dense regime included) and with free pairings when one free switch is required; with free pairing and order and no free switch it is equivalent to the conjecture (§74). The switch/repair route cannot close Erdős #475 in this form.

## 97. Track A/B report: sharper transfer, signature classification, NTV barriers (2026-11-29)

Script: `experiments/certify/bo_fast.py` (exact rank mod 2^61-1, exact here since all relevant minors are binary determinants of size <= 4; signature-singleton shortcut; hash-based minimality).

**Checked by hand:**
- Theorem 1 (sharper transfer): subtracting the first column and expanding along the all-ones row reduces the certificate determinant to a (t-1) x (t-1) binary determinant, so |d| <= Delta_r with Delta = 1, 1, 2, 3, 5, 9 for r = 1..6. Size <= 2 certificates transfer to every prime, size 3 to every odd prime. Sound (improves §90).
- Theorem 2 (multiplicity truncation) and Theorem 3 (pairs force iff 3 classes occupied with a singleton, or 4 classes with two diagonally opposite singleton classes, i.e. a one-element exchange between equal-sum splits): sound.
- Track B: q >= (n-1)/p, so NTV Prop. 4.1's sufficient inequality needs p > C_1(D)(n-1), C_1(6) = 181 + 2^243; F >= C(n-1,D)/p^D; the Fourier bound cannot certify relative error < 1 for m <= 30; the robust rainbow-path lemma forces p >= 8^9500. Correct; these refute direct substitution, not exposure-based repair in general.

**Reproduced:** 490 pair / 1785 triple witnesses at n = 7 (R(7) = 3), 1316 pairs at n = 8 (R(8) = 2) with the fast solver. With Theorem 1, the n <= 8 certificates (size <= 3) transfer to all odd primes.

**Pending:** R(9) (fast run in `bo_fast_9.txt`; compare with the report's 3339 pairs, 69930 triples). The 11 / 112 labelled configurations and the n = 10, 11 counts are not yet independently reproduced.

## 98. R(9) instance; packing constraints on pair-free covers (report of 2026-11-29)

**Checked by hand:** in a pair-free family two splits cannot share a (k-1)-subset of their k-sides (difference would be e_i - e_j), so |H_k| <= floor(C(n,k-1)/k); a fixed k-set is a cyclic arc with probability n/C(n,k), so covering forces sum_k n|H_k|/C(n,k) >= 1 (halved for k = n/2). For n = 9: |H_2| <= 4, |H_3| <= 12, |H_4| <= 21 and 7 h_2 + 3 h_3 + 2 h_4 >= 28 (maximum possible left side 106, so no contradiction from counting alone). Two-element-split covers always contain a forcing pair (matching + the a_1..a_m, b_1..b_m arrangement): correct. Also X strictly inside Y needs |Y \ X| >= 2 in a pair-free family (else e_i forced).

**Report's instance data:** n = 9: 246 split variables, 20160 circular orders, 3339 pair exclusions, 69930 minimal triple exclusions (counts agree with its multiplicity formula); Z3 returned "unknown" on the pair-only instance (time limit). CNF files are in the report's archive (not in this repo).

**Own run:** `experiments/certify/bo_fast.py 9 3` (Glucose) in progress; result pending.

## 99. Lower-shadow packing; balanced-split covers (report of 2026-11-29)

**Checked by hand:**
- Theorem 9: in a pair-free family the lower shadows B^-(X) = {X} u {X \ {i}} of oriented sides are pairwise disjoint (an intersection gives 1_X - 1_Y = e_i or e_i - e_j; complementary sides of one split are disjoint nonempty-shadow sets). Corollary h_k + (k+1) h_{k+1} <= C(n,k). Correct, denominator 1.
- Theorem 10: for n = 2k, a cover by balanced (k, k) splits always contains a forcing pair: swapping a_k and b_1 changes exactly the two complementary length-k arcs, replacing X by Y = X - a_k + b_1 with 1_X - 1_Y = e_{a_k} - e_{b_1}, so in a pair-free family the swap strictly lowers the number of realised splits. Correct for all n; denominator 1.
- With the §98 matching theorem, forcing pairs are now proved at both extreme interval lengths (2 and n/2); the difficulty is intermediate lengths and cross-length interactions.

**R(9):** the report's Z3 runs (pairs-only and triples, with the {1,2} / {1,2,3} / {1,2,3,4} symmetry clause) timed out at 12 s; own Glucose run (`bo_fast.py 9 3`) still solving K = 2. Undetermined.

## 100. Near-partition restrictions; R(n) <= n-1 (report of 2026-11-29)

**Checked:** near-partition restrictions (sum of disjoint/covering oriented sides minus the all-ones row equal to -e_a, e_a or e_a - e_b) are forcing certificates with denominator 1; correct. R(n) <= n-1 for every n: if a covering family did not force over Q, its kernel would contain a vector with distinct nonzero coordinates (finite union of proper subspaces), which by Kravitz's integer theorem has a valid cyclic ordering, contradicting covering; a forcing certificate needs at most rank - 1 <= n - 1 split rows. Correct. This gives finiteness at each n but no uniform bound.

**R(9) rerun:** pairs-only instance with lower-shadow packing (Theorem 9, implied by the pair exclusions, so sound) as at-most-one constraints, solved with CaDiCaL 1.9.5 and Kissat 4.0.4 in parallel (`experiments/certify/r9_k2.py`); results appended when available. Independent count of forcing pairs at n = 9: 3339 (matches the report).

## 101. Determinant transfer to finite abelian groups; falsification search (report of 2026-11-29 + own computation)

Script: `experiments/certify/group_search.py`.

**Checked:** if R(n) <= r for all n, then every zero-sum set of distinct nonzero elements in any finite abelian group whose exponent is coprime to 1..Delta_r is rearrangeable (certificate identity d w = c_0 1 + sum c_Z 1_Z with 0 < |d| <= Delta_r; multiplication by d is injective). Unimodular covering families force in every abelian group. Both correct.

**Falsification test (own):** a non-rearrangeable zero-sum set in Z_3^k (odd exponent; Delta_3 = 2) would give R >= 4 somewhere; one in Z_5^k or Z_7^k (exponent coprime to 6; Delta_4 = 3) would give R >= 5. Search results: Z_3^2 exhaustive (27 zero-sum sets), Z_3^3 (26908 random zero-sum sets, sizes 3-11), Z_3^4 (24245, sizes 4-12), Z_5^2 (22350, sizes 3-13), Z_7^2 (15400, sizes 3-11): every set has a valid cyclic ordering. No counterexample; consistent with (not evidence for) bounded obstruction, and with the known conjectures for odd-order abelian groups.

**R(9) at K = 2:** CaDiCaL / Kissat runs still in progress.

## 102. Single-order saturation, bounded-switch torsion, large minimal certificates (report of 2026-11-29)

Script: `experiments/certify/thm13_check.py`.

**Checked by hand:**
- Theorem 11: intervals realised in one circular ordering are differences of formal prefix vectors b_j - b_i; imposing them identifies vertices along a graph, so L / <1_Z> is free (rank = #components - 1). Certificates from a single ordering have clearing denominator 1. Correct.
- Theorem 12: each adjacent transposition adds one four-term exchange relation b_i' + b_i - b_{i-1} - b_{i+1} = 0; after graph identification its entries are at most 2 in absolute value (norm <= sqrt 8), so Hadamard gives |d| <= 8^{s/2} with s <= t relations, independent of how many splits are used. Transfer to every p > 8^{t/2} (t = 1: odd primes). Correct.

**Verified exactly (Theorem 13):** one distinguished element plus two copies of every weight-k signature in {0,1}^r, with splits Z_j = {coordinate j = 1}: for (r,k) = (4,2), (5,2), (5,3), (6,3) (n = 13, 21, 21, 41) the family forces e_*, is inclusion-minimal, has certificate denominators {1, k}, and the explicit order (a_1..a_M, b_1..b_M, x_*) realises no split. So minimal forcing certificates of unbounded size and arbitrary prime denominators exist among non-covering families: covering must do the work.

**Note on Route I.** The target "a forcing certificate with no denominator prime above P_0" closes the conjecture given an exhaustive check of all primes <= P_0. The repo ledger records exhaustive verification of all subsets for every p <= 43, so P_0 = 43 suffices (better than relying on the CDFV size-22 range, which is unverified, §85, §87).

**R(9) K = 2:** CaDiCaL/Kissat still running.

## 103. Exponential absorption and the full-rank theorem for minimal counterexamples (report of 2026-11-29)

**Theorem 17 (full rank; checked by hand).** If A is a zero-sum counterexample of minimum size n at p, every covering subfamily H of its zero-sum splits has rank_Q M_H = n (so |H| >= n-1, and every full-rank minor is divisible by p). Proof checked: a nonzero x in ker_Q M_H has positive and negative entries (all-ones row); lift a_i to (a_i, x_i) in F_p x Q (distinct, nonzero, zero-sum, H-splits still zero-sum); B = {x_i = 0} has |B| <= n-2 and is rearrangeable by minimality (standard reduction: a smaller non-zero-sum counterexample would give a zero-sum one of size < n); a Graham ordering c_1..c_b of B gives the two simple lists (c_1), (c_2..c_b) (including the case sum B = 0); Lemma 16 then yields a valid cyclic order of the lifted labels, which avoids every H-split, contradicting covering. The descending-sweep invariant (every departed vertex has height >= the current maximum, so new vertices can only collide with the opposite endpoint) was traced and holds; absorption happens only just before departure, which handles ties. This uses no small-set sequencing input; it does not depend on CDFV.

**Theorems 14-15 (exponential absorption, logarithmic rank deficiency).** The argument is sound, but the constant uses s = 20 from Costa et al. Theorem 1.4 (small-set sequenceability in arbitrary abelian groups), which is NOT verified here (root-coverage gap, floating-point ranks; §85, §87), and here it is needed in infinite groups Z^d + T. With the trivially true s = 2 (two nonzero elements with nonzero sum are always sequenceable) the statements become b <= 2^h + 2 and n >= 2^d + d + 4: still logarithmic rank deficiency, smaller constants. The numeric tables (43, 82, ..., 19470) should be read as conditional on CDFV.

**Theorem 18 (modular projection obstruction):** same lifting argument in F_p^2; plausible, not re-derived in full. The F_p example span{(a), (a^2)} correctly shows kernel dimension alone does not supply a good vector.

**Theorem 19 (unbounded torsion from commuting switches; reported SNF table Z^{k+1} + Z/(2^k - 1) for k = 3..19):** not reproduced here; it shows exchange-matrix determinant bounds cannot work in general (non-covering families).

**Status.** Theorem 17 is the strongest structural restriction on a minimal counterexample so far: every covering subfamily must force everything over Q. Open: the rank-deficient cover conjecture (some covering subfamily has rank <= n-1), which would rule out minimal counterexamples. R(9) K = 2 still running (CaDiCaL/Kissat).

## 104. The rank-deficient cover conjecture cannot be purely combinatorial (own computation, 2026-11-29)

Script: `experiments/certify/minimal_cover_rank.py` (CaDiCaL enumeration of covering families, greedy shrink to inclusion-minimal, block, repeat; exact rank with the all-ones row).

- n = 5: all 45 minimal covers have rank 4 (deficient).
- n = 6 (3000 sampled minimal covers): rank 5: 448, rank 6 (full): 2552. Example of a full-rank minimal cover: {0123, 0124, 015, 025, 034}.
- n = 7 (3000 sampled): rank 5: 2, rank 6: 134, rank 7 (full): 2864.

An inclusion-minimal covering family has no proper covering subfamily, so a full-rank one has no rank-deficient covering subfamily. Hence "every covering family contains a rank-deficient covering subfamily" is false as a statement about abstract split families. The conjecture can only hold through arithmetic: for a minimal counterexample at p, Theorem 17 forces every covering subfamily H to have full rank with p dividing every maximal minor of M_H, so a proof must show that no covering family whose maximal minors share a prime factor p admits a mod-p realisation by distinct nonzero labels. That is equivalent to Graham's conjecture itself (minimal-counterexample form), not a weakening.

**Status.** The full-rank theorem (§103) stands as a strong necessary condition; "closing" the rank-deficient cover conjecture is the whole problem.

## 105. R(9) = 2 (own computation, 2026-11-30)

Script: `experiments/certify/r9_k2.py` (n = 9: 246 split variables, 20160 covering clauses, 3339 forcing-pair exclusions, lower-shadow packing as at-most-one constraints, which are implied by the pair exclusions and so sound). Kissat 4.0.4: UNSAT in 2071 s (CaDiCaL run stopped once Kissat finished).

Hence every covering family of splits of a 9-element set contains a forcing pair, so R(9) = 2. Sequence so far: R(5..9) = 2, 2, 3, 2, 2. By the sharpened transfer theorem (§97, Theorem 1: pair certificates have clearing denominator 1), every zero-sum set of size 9 in every F_p (indeed in every abelian group) has a valid cyclic ordering; this is an independent certificate for n = 9. Caveat: the UNSAT result is a solver verdict without a stored DRAT proof; a proof-logging rerun would make it independently checkable.

## 106. Modular projection repair beyond distinct coordinates (report of 2026-11-30)

**Checked by hand:**
- Theorem 20 (unequal-total two-block decomposition, p odd): correct after one wording fix. If sum U = sum W = u = c_1, the endpoint d moved from W to U must be chosen with d != -u (not "d != u": u is not in W at all, since elements are distinct and c_1 = u is in U). The two endpoints of W are distinct, so at most one of them is -u, and such a d exists. Then U' = (u, d) has prefix sums 0, u, u+d (distinct), W' is a contiguous piece of a simple list, and the totals differ by 2d != 0.
- Theorem 21 (one projected collision repaired by placing the two blocks on opposite arcs and choosing the assignment with nonzero displacement) and Theorem 22 (no kernel vector with a zero coordinate whose nonzero coordinates are distinct except for one value appearing twice): arguments sound.
- Corollary 26.1 (a kernel code of dimension r contains a vector of support <= n - r + 1, so support >= 11 forces dim V <= n - 10): standard; correct given Theorem 26.

**Verified exactly:** Theorem 27 example on 6 elements (splits {1,2,3}, {1,2,4}, {2,5}, {1,3,4,5}, {2,3,4,5}): det of the augmented matrix = -4, covers all 60 circular orders, and every split has a private ordering (inclusion-minimal), so it has no rank-deficient covering subfamily. (Same phenomenon as §104.) Since det = +-4, it cannot have a nonzero kernel over any odd F_p, so it does not bear on the arithmetic version.

**Not reproduced:** Theorem 23 (greedy multiple-collision repair; the 4(L-1) count of equations per slot was not re-derived line by line), Theorem 24, Theorem 25 (multiplicity-sensitive cutoff, max 2^4 Delta_5 = 80 at support 10), and the computer-assisted Theorem 26 (233,400,383 normalised assignments, supports <= 9 and support 10 with >= 6 zeros all excluded). The C++ enumeration and outputs are in the report's archive, not in this repo; they would need an independent rerun.

**Status.** Strong new necessary conditions on the modular kernel of a minimal counterexample (if Theorem 26 holds: minimum distance >= 11, dim <= n - 10). The one-dimensional kernel case V = <a> (every kernel vector full-support with distinct coordinates, no reservoir) is untouched and is where any proof must now act. Open.

## 107. One-winding rectification (report of 2026-11-30)

Script: `experiments/certify/one_winding_checks.py` (exact arithmetic).

**Verified by computation.**
- *Theorem 31 (canonical balanced lift).* The closed formula — sort residues, j = (Σr)/p, μ = sum of the smallest n−j residues — agrees with brute-force minimisation over lifts z_i = r_i − p t_i, t_i ∈ {−1,0,1}, on 600 random zero-sum vectors (p = 7, 11, 13, n = 3..7): 0 mismatches.
- *F_17 example.* A = {3,4,6,9,10,11,12,14,16}, ΣA ≡ 0; min over dilations of μ is 17 = p, attained at λ = 6, 11; the stated ordering (11,4,9,6,12,14,16,10,3) has 9 distinct vertices.
- *Theorem 32.* For A = F_p^× with p = 11, 13, the proper zero-sum interval family has full rank n over Q and rank n−1 over F_p (one-dimensional kernel), and min_λ μ = (p²−1)/8 (15, 21). So μ > p, Q-full rank and a 1-dimensional F_p kernel together do not characterise covering systems: Theorem 28 alone cannot settle the 1-dimensional kernel case.
- *Simplex packing table.* n = 16, p = 17 gives r ≤ 7, as stated.

**Checked by hand.** T < p case: any zero-sum interval of the lift has |sum| ≤ T < p, so it vanishes exactly, putting z in the rational kernel — excluded by Theorem 17. Applying Theorem 28 to x = λa gives a direct rearrangement criterion. The simplex packing logic is sound.

**Not reproduced.** The T = p one-switch boundary construction (Sections 3–4) in full detail; the reported 656,434 + 1,116 construction checks; Theorem 29 beyond its logical outline.

**Status.** The one-dimensional kernel case remains open. Concrete next target: T = p + k with boundary-region repair.

## 108. Two-ended boundary compression (report of 2026-11-30)

Scripts: `experiments/certify/boundary_compression_checks.py` (independent implementation of the one-switch and two-switch sweeps, Theorem 33/38 criteria; exact integers; every output ordering re-checked mod p over all cyclic vertices), `thm34_and_p23.py`; logs `boundary_compression_checks.log`, `p23_audit.log`.

**24-element example (p = 151): reproduced exactly.** U, W both sum to 182; A = U ∪ (−W) is 24 distinct nonzero residues with zero sum; the canonical lift at λ = 1 is (U, W); min canonical mass over all 150 dilations is 182 = p + 31; no dilation has T < p; no dilation passes the Theorem 33 test. Anchors (29, 26, 7, 6) satisfy every Theorem 38 condition. The stated ordering uses the right multiset, has distinct integer vertices in [−29, 121] (width 150) and is valid mod 151; my own two-switch construction from those anchors is also valid.

**Exhaustive canonical audit (every zero-sum subset of F_p^×, canonical lift, p ≤ T < 2p).** Counts match the report: 11, 92, 2,435, 10,444, 155,531 lifts (p = 11, 13, 17, 19, 23) and 3, 18, 312, 953, 6,420 Theorem 37 band cases (total 168,513 / 7,706). Results:
- every case with a Theorem 33 pair: one-switch construction valid mod p (0 failures; 62,954 cases);
- Theorems 35, 36, 37: whenever the hypothesis holds a Theorem 33 pair exists (n = 6 exempt for 35) — 0 violations;
- cases with no Theorem 33 pair but Theorem 38 anchors (searched only for n ≤ 16): 3, 7, 202, 838, 12,748; two-switch construction valid in all (0 failures).

**Lemma 34.1 (weak form)** brute force over all pairs of 4-sets with sums ≤ T, T ≤ 34: 0 violations. **Theorem 34** on 10,549 random multiset instances (p ≤ 61): a Theorem 33 pair always exists.

**Checked by hand.** Theorem 33 proof (lower-arm sweep: departed vertices lie below the advancing height; the two-remaining case is exactly the T−a−b condition; width bound in both cases q ≤ T, q > T). Canonical inequality (1): max U + max W = p + r_{i} − r_{i+1} < p. Theorem 37 case analysis (Case I via 35/36 gives |U⁺|+|W⁺| ≤ 6; Case II |U| ≤ max U ≤ S−k−1, |W| ≤ k+1). Band table entries (p+6 … p+44 for n = 23 … 1000) match the hypothesis of Theorem 37. Theorem 38 obstacle count (≤ 4 forbidden heights; with ≤ 4 internal edges left, hitting G, q, r forces a ≤ 3-term subset sum).

**Caveats.**
- *Corollary 37.1 is conditional* on the Costa et al. n ≤ 22 result, unverified here (§85, §87). Unconditionally (repo certificate n ≤ 9, §105, SAT without stored DRAT) Theorem 37 gives: mass ≤ p + 1 ⇒ rearrangeable (k = 1 needs n > 8; k = 2 needs n > 10).
- The 34,097-signed-lift table and the 943-set seeded comparison were not reproduced (enumeration definitions not specified precisely enough).
- Theorem 33 as stated for kernel vectors of minimal counterexamples inherits the Theorem 17 framework (zero-projection labels absorbed by minimality); the direct canonical-lift theorems (35–37) need no induction except the n = 6 exception.

**Status.** Theorems 33–38 are consistent with all exact checks. The forbidden canonical-mass band now grows like √(2n), but μ_* can be of order p² (F_p^×, §107), so two boundary switches cannot close the one-dimensional kernel case. Open: structural guarantee of Theorem 38 anchors; multi-arm rectification with bounded reservation sets.

## 109. Alternating block ladder; sets with at most four unmatched elements (report of 2026-11-30)

Scripts: `experiments/certify/ladder_checks.py` (independent implementation of the Theorem 39 ladder and the |C(A)| ≤ 4 construction), `bw_twopath.py` (exhaustive two-path and bounded-width searches); logs `ladder_checks.log`, `main_p29_31.log`, `twopath.log`, `bw.log`.

**Main theorem (|A \ (−A)| ≤ 4 ⇒ rearrangeable, every odd prime): proof checked by hand, construction verified exhaustively.**
- Theorem 39 traced: after an ascending block each path's first edge (its block maximum ≥ L_i > M_{i−1} ≥ old width) clears the old range, so each path stays simple and ends at its own extreme with width P_i or N_i; final block: x + c = y + d from the global zero sum; translated Y lies in [x+c−w_Y, x+c] with c ≥ max u > M_{s−1} ≥ w_Y, so the bands are disjoint and the connector (largest u last) stays in the gap; width c + w_X ≤ M_s + M_{s−1}.
- Case 3: after dilation by a^{−1} the centered pair sum is exactly −1 (the alternative p−1 forces x = y = m), giving {1, t, −(t+1)}; t, t+1 are not pair magnitudes; dominance holds. Case 4: dilation by (a+b)^{−1}, pair sums exactly ±1, blocks {u+1, −u}, {v, −(v+1)}; the four magnitudes are distinct (equalities give a repeated element or an inverse pair inside C), so the magnitude intervals are disjoint and Theorem 40 applies; width ≤ 2m = p−1.
- Exhaustive structural enumeration (every core C of size 0, 3, 4 with zero sum and no inverse pair, times every set of inverse pairs on the remaining magnitudes), every output re-checked mod p as a cyclic sequence on the right multiset: p = 5…31, 0 failures (p = 23: 52,735 instances; p = 29: 876,543; p = 31: 2,162,687).
- Random Theorem 39 instances (unbalanced blocks, dominance, singleton final side): 2,566 tests, 0 failures, width ≤ M_{s−1} + M_s.

**Consequence (unconditional).** Every zero-sum counterexample at any prime has |A \ (−A)| ≥ 5, and ≥ 6 when |A| is even (parity checked). Corollary 40.2 (complements F_p^× \ H with |H \ (−H)| ≤ 4) follows since F_p^× is symmetric.

**Theorem 41 example (r = 29, p = 1009): reproduced.** 87 distinct integers, no inverse pair, sum 0; ladder output integer-simple, width 958, valid mod 1009; minimum canonical mass over all 1,008 dilations 5,800.

**Two-path representability (start 0, both paths in [0, m]).** Counts and failures match the report: m = 1…9 sets 1, 2, 5, 13, 38, 118, 380, 1,261, 4,278; failures 0 through m = 7, 1 at m = 8 ({8, 7, −4, −5, −6}), 4 at m = 9 (including the peel D ∪ {±9}). Theorem 44: D fails at width 8 even with any common start in [0, 8]. Theorem 45 peel D ∪ {±9..±k} fails at width k for k = 9, 10, 11. Theorem 43 (core magnitudes ≤ 7) follows; its integer-sum step needs p > 28, smaller primes being covered by the repo's exhaustive p ≤ 43 verification. Reversal makes the common endpoint the common minimum because both paths start at 0 = min of [0, m] — this is what the subsequent ladder needs.

**Bounded-width conjecture (BW): every balanced set of distinct nonzero integers has a simple cyclic ordering of width ≤ max A − min A − 1.** The reduction to Graham via the canonical lift is correct (P + N = p + r_{n−j} − r_{n−j+1} ≤ p − 1, so width ≤ p − 2). Exhaustive search (all sets with max |x| = m attained by +m): 0 counterexamples for m = 2…14 (m = 12: 182,274 sets, matching the report; m = 13: 650,410; m = 14: 2,339,736 — beyond the report). Sharpness for {±1..±m} is clear.

**Not reproduced.** The 598,637-instance audit count (normalisation differs; my own enumeration above supersedes it); the n = 99, 100 examples at p = 151 (sets not specified).

**Status.** Proved here (checked): Graham's conjecture for every zero-sum set with at most four unmatched elements; hence any counterexample has ≥ 5 elements whose negatives are absent. Open: five unmatched elements; BW in general (finite evidence only). BW is the cleanest single statement found so far whose proof would settle the conjecture.

**BW sanity check in Z_n.** BW implies that every zero-sum subset of Z_n \ {0} (any n, not only primes) has a cyclic ordering with distinct partial sums. Exhaustive check (`experiments/certify/zn_sanity.py`): true for every n ≤ 20 (26,215 sets at n = 20), so BW is not refuted by its composite-modulus consequence.

## 110. Bounded-width cycle merging (report of 2026-11-30)

Script: `experiments/certify/merging_checks.py`; log `merging_checks.log`.

**Theorem 48 (separable merging): proof checked by hand, verified exhaustively.** Rotating both cycles to start at their minimum and switching at one junction gives b_1..b_{s−1}, c_1, b_s, c_2..c_t; the only new vertex is −b_s + c_1 (or −c_t + b_1), at most P + N, with equality at both junctions impossible since +P lies in only one part. A zero-sum cyclic interval Z has Z∩B, Z∩C zero-sum by separability; each is a cyclic interval of the original B (resp. C) order, hence ∅ or everything; and neither part is contiguous (four colour runs). Exhaustive: all 644 separable zero-sum partitions of balanced sets with max |x| ≤ 8 (count matches the report) merge into a valid BW cycle.

**Theorem 49 (atom-component reduction) and Corollaries 49.1–49.3: checked by hand.** Any zero-sum Z splits into atoms, each inside one component, so every grouping of components is separable; atoms are sequenced by the sign-balancing walk (a repeated vertex would be a proper zero-sum subset).

**Theorem 47 (BW with two positive elements).** Independent implementation of Case I (P, Q first, descending avoiding height P), Case II (balancing walk) and Case III (Lemma 47.1 anchored descending merger, both transfer subcases tried). Exhaustive over all sets {P > Q, −B} with max |x| ≤ 22: 44,055 sets, every output a valid BW cycle. My implementation tries both transfer subcases and checks the output; it supports, but does not separately audit, the proof's specific case selection. Example {232, 233, −1..−30}: width 234, simple mod 269 — reproduced.

**Theorem 50 (single-arc insertion fails).** The cycle (3, 9, 4, 8, 2, 7) in F_11 (vertices {0..5}): all 336 insertions of +1 and −1 (every rotation and pair of positions) give a repeated vertex. The 8-element set is still rearrangeable, e.g. (3, 9, 4, 8, 7, 10, 2, 1).

**BW search total** through m = 14: 3,244,832 sets, 0 counterexamples (matches §109).

**Consequence.** A minimal BW counterexample has ≥ 3 labels of each sign, a connected atom graph with overlapping atoms, and no separable split. Open: merging overlapping atoms (the multi-transfer merger).

## 111. Which merger statements are true? (exhaustive tests, 2026-11-30)

Scripts `experiments/certify/merger_variants.py`, `merger_robust.py`, `merger_invariant.py`, `merger_robust2.py`; logs alongside. "Switch merge": rotate cycles of B and C (zero-sum split A = B ⊔ C), concatenate, swap the two edges at one junction (either order). Width bound is W = max A − min A − 1 throughout.

| statement | result (all balanced sets with a proper zero-sum split, max abs value m) |
|---|---|
| V1: some split and SOME cycles of B, C (width ≤ W) switch-merge to a BW cycle of A | **true for every set, m ≤ 8** (1,227 sets at m = 8) |
| V2: every (atom, rest) split merges for some cycles | false (first: {±1, ±2, ±3}; {±a, ±b, ±(a+b)} families) |
| V3: every split merges for some cycles | false (same sets) |
| V1′: some split such that EVERY pair of cycles (width ≤ W) merges | false from m = 4 ({±1..±4}); 35 failures of 363 at m = 7 |
| same with invariant H1 (min vertex followed by max A) or H2 (max A or min A adjacent to min vertex) | false (8 / 47 failures at m = 6 / 7) |
| H3 (both extremes adjacent to extreme vertices) | H3-cycles do not always exist (269 sets at m = 7) |
| robust merge with up to two adjacent swaps anywhere, BW cycles of parts at their own widths | false only on near-full symmetric sets ({±1..±5}, {±1..±6}, three at m = 7) |

**Reading.** (i) Every splittable BW instance through m = 8 has a witness that is a one-switch merge of cycles of the two parts — the merger exists. (ii) It cannot be proved as a statement about arbitrary part cycles, even with two swaps or with natural boundary invariants: the part cycles have to be chosen (or built jointly, as in Lemma 47.1). (iii) The robust-merge failures with two swaps are dense symmetric sets, which satisfy BW by the ladder (Theorem 39, width r_{s−1} + r_s = P + N − 1); local merging and the global ladder fail in complementary places.

## 112. Multi-path merging, sign-group interleaving, inverse-free sign balancing (report of 2026-11-30)

Scripts `experiments/certify/signbal_checks.py`, `invfree_signbal.py`, plus the option-1/option-2 tests `joint_sweep*.py`, `richness*.py`; logs alongside.

**Reproduced exactly.** Theorem 54: the only proper zero-sum blocks of {−5,−4,−1,2,3,5} containing −5 are {−5,5}, {−5,2,3}; (2,−1,3,5,−4,−5) is a BW cycle (vertices 0,2,1,4,9,5). Theorem 57 example: group sums 1000, spectrum intersection {0,1000,2000}, all equalities by whole groups, stated ordering BW-valid, width 742 ≤ W = 900. Five-group obstruction: 0 of 7,776 orderings give disjoint descending paths. Theorem 53: my own implementation of the Theorem 51 sweep on the k = 3, 4 constructions gives simple cycles of widths 6,442,667 and 80,697,725 (as reported), inverse-free, n = 159, 384; moduli prime.

**Checked by hand.** Theorem 51 (highest-first sweep; at most f forbidden heights; endgame blocked only if the other paths' endpoints give a saturating matching). Theorem 55 (balancing walk preserves both circular sign orders, so a zero-sum cyclic interval is compatible with both). Theorem 56 (a proper zero-sum Z has proper nonempty positive projection; doubled representative pattern has ≥ 4 transitions; insertion never decreases transitions).

**Inverse-free sign-balancing conjecture** (every balanced inverse-free integer set has a simple cycle obeying h < 0 → positive, h ≥ 0 → negative; width ≤ P+N−1 automatically; would give Graham for all inverse-free zero-sum subsets of every Z_n, since canonical lifts of inverse-free sets are inverse-free). Independent exhaustive search: counts match the report (708 for m ≤ 10; 1,159; 3,088; 8,301; 22,534; 61,550; 168,900; 465,774; 1,290,544 for m = 11…18), 0 failures through m = 18.

**Own tests (option 1/2).** P⁺ (each positive label can leave the minimum vertex of some BW cycle) holds through m = 13 but is not closed under 1-switch merges (41 failures at m = 7). The joint k-run greedy sweep (searched order and run assignment, greedy within runs) succeeds on every set with k = 2, 3 positive labels through m = 12, and on every balanced set (any k, fewer-label side taken as positives) through m = 10 (14,752 sets at m = 10; the m = 11 run hit the background time limit).

Extension: inverse-free sign balancing also holds for m = 19 (3,590,021 sets, 0 failures). Deterministic greedy versions (no backtracking; choose largest / smallest / closest-to-0 admissible label) fail often (m = 14: 11,048 / 7,110 / 8,030 of 22,534; `greedy_signbal.py`): any proof must be an existence (exchange) argument, not analysis of a fixed greedy rule.

## 113. Attempt on Theorem S (inverse-free sign balancing), 2026-11-30

**Status: not proved.** Findings that constrain any proof:

1. *Exact reformulation.* A = U ⊔ (−V), U ∩ V = ∅, ΣU = ΣV = T. For orders with prefix sums U_i, V_j the sign-balancing walk is the merge of the two prefix-sum lists (step in i iff U_i < V_j); visited states (i, j) have height U_i − V_j, and a collision is an interval of the U-order and an interval of the V-order with equal sums, both endpoints visited. S: some pair of orders has injective merge differences.
2. *Evidence.* 0 failures through m = 21 (43,604,892 inverse-free balanced sets in total; 28,067,944 at m = 21; `invfree_signbal.py`, log `invfree_signbal_ext.log`).
3. *Refuted proof routes.* Fixed greedy rules fail (§112). Local descent has bad local minima for every tested move set and potential (`signbal_landscape.py`): adjacent swaps / all transpositions × collision count / first-collision position — e.g. m = 9, 2,181 / 3,181 / 299 / 435 locally minimal non-solution states. So no "no bad local minima" exchange proof with these potentials.
4. *Stronger statement found (S′).* Sort the sign class with fewer elements (V on ties); some order of the larger class then works, with the smaller class sorted ascending or descending: 0 failures through m = 17 (`signbal_smaller.py`). Descending alone fails only 6 times at m = 17 (465,774 sets), all with |U| = |V| = 4, e.g. {−10, −5, −4, −3, 1, 2, 7, 12}; ascending alone fails 78 times. Sorting the larger class, or the class containing max |x|, fails (`signbal_rule.py`).

S′ reduces S to a one-sided problem: the smaller class's prefix sums are a fixed, monotone-gap point set, and only the larger class's order is chosen. This is the form to attack next (for example, by induction on the larger class, inserting its largest element).

## 114. Movable-phase rectification (report of 2026-11-30)

Script `experiments/certify/phase_checks.py` (independent phase-sweep simulator, exact; half-integer phases in doubled units); log `phase_checks.log`.

**Theorems 58–59: verified exactly.** For every balanced set with max |x| ≤ 7 (inverse pairs allowed), three random circular order pairs each, every half-integer phase (24,222 phase walks): width ≤ P+N−1 always; the per-phase collision count equals the number of compatible splits Z whose arc I_Z = (d − min(u_i,u_i′), d + min(v_j,v_j′)) mod T contains θ (d = U_i − V_j) — 0 mismatches; Σ_θ C(θ) = Σ_Z w(Z) for every order pair.

**Examples reproduced.** (1, 5, −2, 8, −3, −4, −5): vertices 0, 1, 6, 4, 12, 9, 5, width 12 = W. Exact E[collisions] over all orders and phases: 27/28 for U = {1,5,8}, V = {2,3,4,5} (as stated); 16/21 for the inverse-free U = {3,4,7}, V = {1,2,5,6}. Theorem 64: orders (8,3,7), (4,6,2,5,1) have no collision-free phase; with (4,6,2,1,5), doubled phases 1 and 35 work; the stated ordering is simple (width 10 ≤ 13).

**Checked by hand.** Theorem 60 (uniform circular orders: contiguity probabilities r/C(r,a), s/C(s,b); conditional expected weight via m_U, m_V); Corollary 60.1; Theorem 61 (interleaving leaves only singleton-block intervals or their complements; orientation via S_U + S_V < T; the ending-boundary state needs overlapping incoming cells, impossible for disjoint blocks); Theorem 63 (distinct subset sums + no X+Y = T force identical singleton intervals; phase with min(θ, T−θ) > max E prevents self-overlap). Constructions 62 and 6.1 not re-run.

**Relation to §113.** A phase walk, shifted by 1/2, is exactly an integer cycle obeying h < 0 → positive, h ≥ 0 → negative, with no requirement that it visit 0. The S search of §113 found such cycles visiting 0, so the uncovered-phase conjecture (Section 10 of the report) holds for all inverse-free sets with max |x| ≤ 21; it is implied by S and slightly weaker. Theorem 59 gives a fast exact test per order pair (union of O(|U|²|V|²) arcs).

## 115. Relaxed sign rule covers inverse pairs (2026-11-30)

Rule R0: h < 0 → take a positive label, h > 0 → take a negative label, h = 0 → either; cycle simple and width ≤ P+N−1 (checked explicitly). Exhaustive over all balanced sets (`experiments/certify/relaxed_rule.py`, `relaxed_sym.py`; logs alongside):

| m | sets | R0 failures | non-symmetric failures |
|---|---|---|---|
| 2–9 | 6,095 | 20 | 0 |
| 10 | 14,752 | 5 | 0 |

Every failure is a symmetric set A = −A ({±1,±2,±3}, {±a,±b,±(a+b)}, {±1..±m}, {±2,±4,±6,±8}, …), and symmetric sets satisfy BW by the ladder (Theorem 39, width r_{s−1}+r_s ≤ P+N−1). Conjecture S*: every balanced set with A ≠ −A has an R0-cycle. S* together with the ladder implies BW, hence Graham's conjecture; On inverse-free sets S* is implied by S (R0 only adds freedom at h = 0).

Extension (`relaxed_nonsym.py`, symmetric sets skipped since the ladder covers them): m = 11, 12, 13 — 50,541 / 180,226 / 646,314 non-symmetric balanced sets, 0 R0 failures. S* therefore holds for every non-symmetric balanced set with max |x| ≤ 13.

## 116. Independent mass-block resampling (report of 2026-11-30)

Script `experiments/certify/block_resampling_checks.py`; log alongside.

**Reproduced.** Repaired Theorem 64 example: (3, −5, 8, −1, −4, −6, 7, −2) uses the right multiset, vertices 0, 3, −2, 6, 5, 1, −5, 2 distinct, width 11 ≤ 13. Independent brute force over the pair block {8, 3} (both orientations) with V = (4,6,2,5,1) fixed and all phases: solutions at θ = 6.5 and 7.5, both with U order (3, 8, 7).

**Checked by hand.** Theorem 71 (with V and θ fixed, each overlay cell lies in one positive cell; heights depend only on the containing block's permutation; width as Theorem 58). Theorem 72 (conflicts are pairwise between blocks, so the exact condition is a 2-SAT instance). Theorem 73 (event order changes only at integer phases u − v mod T). Theorem 74: Pr(h ∈ X_i | G_i) ≤ ρ_i(h)/(1−κ_i); union bound gives β_ij; LLL with x = (9/4)β, neighbourhood product ≥ (2/3)² = 4/9; Moser–Tardos Σ x/(1−x) ≤ (3/2)Σx ≤ (27/8)·(k/2)·(4/27) = k/4. Formulas (4)–(5) (probability the first |S| labels are S is 1/C(m,|S|); last label uniform in S).

**Caveats.** Theorem 76 rests on "Theorem 66" (q_B(t) ≤ 27/m), from a report not received here. Sanity check only: over 600+ random blocks and {1..m}, m ≤ 12, max m·max_t q_B(t) = 2.37, consistent with (far below) 27. The pair-repair audit (708 sets, seeded orders) and the Theorem 77 family (k = 20, 40, huge integers) were not re-run. Theorem 74 is conditional on small local energies; no universal decomposition is known, and phase constructions cannot cover symmetric sets like {±1,±2,±3}. Note §115: with the h = 0 relaxation, symmetric sets are the only failures through m = 13 and are covered by the ladder.

## 117. Deterministic absorption + probabilistic repair (report of 2026-11-30)

Script `experiments/certify/hybrid_checks.py`; log alongside.

**Verified by exhaustive comparison.** Theorem 78 (forced literals S extend a satisfiable 2-SAT formula iff no ℓ ⇝ ¬m for ℓ, m ∈ S): 2,880 random tests, 0 mismatches against brute force. Theorem 79 (hybrid projection: chosen random-block profiles extend iff each is admissible and every pair is compatible, compatibility including indirect implication-path conflicts): 4,725 external-profile checks on random abstract systems, 0 mismatches against enumeration of all binary assignments; 235 of the failures are caused only by indirect pairwise conflicts (no direct overlap), confirming that the projected constraints are genuinely new but never more than pairwise.

**Checked by hand.** Theorem 78 proof (forward closure + contrapositive). Theorem 80 (deletion induction: Z(S∖i) − Z(S) ≤ Σ_j p_ij Z(S∖{i,j}) by independence of E_ij from the other blocks, then Z(S∖{i,j}) ≤ Z(S∖i)/a_j); Corollary 80.1 with a_i = 1/2 gives the 1/4 budget (existence only; the k/4 repair bound still needs the 4/27 condition). Theorem 81 (union bound with the reachability-expanded kernel). Chain gadget: q binary blocks on q+1 heights, pigeonhole failure exactly when both endpoints are occupied (probability 1/16).

**Not re-run.** The arithmetic realization (Theorem 82) and the 40/388/768-element families. As the report notes, universal existence of a Theorem 83 decomposition with singleton blocks allowed is equivalent to the existence of a successful phase-balanced ordering, so the open step is a constructive selection theorem; and threshold constructions still cannot reach symmetric sets (§115 handles those via the ladder).

## 118. Check of Theorem 66 (renewal bound q_B(t) ≤ 27/m)

Statement checked (as used by Theorems 75–76; the report stating Theorem 66 was not received): for m distinct positive integers B with total M and 0 < t < M, q_B(t) = Pr(a uniform random ordering of B has a prefix of sum t) ≤ min(1, 27/m). Exact formula q_B(t) = Σ_{S ⊆ B, ΣS = t} 1/C(m, |S|) (distinct equal-sum subsets cannot both be prefixes). Script `experiments/certify/theorem66_check.py`; log alongside.

- Exhaustive over all subsets of {1..n}, n ≤ 16: max m·q = 2.498 (B = {1..12, 15}, t = 78).
- Adversarial local search (m ≤ 30, labels < 4m): max m·q = 2.306.
- B = {1..m}: the maximum is at t = m (or M − m); exact rationals q = 143/630, 9583/77520, 151621/1781325 for m = 10, 20, 30; m·q = 2.70, 2.713, 2.7165, 2.7178 for m = 300, 1,000, 3,000, 10,000 — tending to e. Heuristic: k-part distinct partitions of m number ≈ m^{k−1}/(k!(k−1)!), each hit with probability ≈ k!/m^k, giving Σ_k 1/(m(k−1)!) = e/m.

**Verdict.** No violation; the bound holds in every test with constant ≤ e·(1+o(1)) observed, an order of magnitude below 27, and the extremal constant appears to be at least e (approached by {1..m}). Not a proof of Theorem 66; its proof (not seen here) still needs checking.

## 119. Common-mass theorem and renewal bound (report containing Theorems 65–70, now received)

Script `experiments/certify/common_mass_checks.py`; log alongside. This is the report cited as "Theorem 66" in §116–§118.

**Theorem 66 (q_E(t) ≤ 653/(25(n+12)) ≤ 27/n): proof checked line by line; correct.** Forward overshoot injection (swap X_k with a larger unused c; inverse via first crossing and a = t − Σ_{<k}), backward version, G(S) = L/k + R/(n−k), Markov for G ≥ n/6; for G < n/6 and k ≤ n/2: k < n/6 and the identity τ − x/2 − (τ−x)(1−x)/(1−2x) = x(1/2 − τ)/(1−2x) give average normalized rank ≥ 5/6; deletion + unique completion gives the factor 1/(n−k+1); Hoeffding without replacement; 2(k−1)δ_k² = 2(k−2)/9 + 1/(18(k−1)); Σ e^{−2j/9} ≤ 101/20; total 353/(25n) + 12(1−q)/n. Exact computation over all subsets with max element ≤ 13 (309,902 targets): inequality (3) J ≤ 2(1−q) never violated; rank restriction (7) never violated (for k > n/2 the complement, in original ranks, is the small bad set); max n·q = 73/30, at the report's example. With §118 (max ≈ e for {1..m}), the constant 27 is loose by a factor ~10.

**Theorems 65, 67: checked.** Compatibility probability rs/(C(r,a)C(s,b)) times conditional weight (m_U + m_V)/T ≤ (r+s)/(rs) gives a per-split contribution ≤ (r+s)/(C(r,a)C(s,b)); grouping by common mass gives E[C] ≤ ((r+s)/2) Σ_{t∈M} q_U(t)q_V(t) ≤ 729(r+s)M/(2rs).

**Family A_m.** gcd(X, Y) = 6 for m = 12, 24, 36, 48, 60, 3660; at m = 3660: gcd(a, b) = 1, bound 197721/198616 ≈ 0.9955, P+N−1 = 8,183,599,874, modulus 8,183,599,891 prime. Independent reproduction: random circular orders and a random half-integer phase gave a collision-free phase walk on the first attempt (width 8,129,768,634 ≤ P+N−1; my random seed, so width differs from the report's 8,065,877,566).

**First-moment obstruction reproduced exactly.** U = {41,44,45,48,49,52}, V = {42,43,46,47,50,51}: E[C] over all circular orders and phases = 131/100; the stated ordering is simple, width 97 ≤ 102.

**Checked by hand.** Theorem 68 (quotient reduction via minimality and canonical lifts mod d; zero-residue blocks separated by a phase when Z_U + Z_V < T). Theorem 69 (half-mass): Case I reduces U mod d to a two-negative set (Theorem 47; width ≤ d − 2); Case II has exactly two compatible splits, each forbidding ≤ u + v phases with u, v < d/2. Theorem 70 collects necessary conditions correctly.

**Correction to §116/§118.** Theorem 66 is now received and its proof verified; Theorem 76's dependence on it is sound.

## 120. Congruence-separated expansion and single-resource cores (report of 2026-11-30)

Script `experiments/certify/congruence_checks.py`; log alongside.

**Checked by hand.** Theorem 84 (scaling a BW cycle of C/d by d leaves d − 1 units of slack; expanded internal vertices lie in [h + min(0,c), h + max(0,c) + d − 1] with nonzero, block-disjoint residues, so the width stays ≤ max C − min C − 1 ≤ P+N−1). Theorem 85 (the two paths occupy [h, h+d−1] and [h+c, h+c+d−1], disjoint since |c| ≥ d; non-start vertices in [1, d−1] have nonzero residues). Corollary 85.1 (decreasing alternating path r_1, −r_2, r_3, … is simple in [0, r_1]). Corollary 85.2 (cut a min-rooted BW cycle of D at any vertex). Theorem 86 (pseudoforest orientation: trees spare one vertex, unicyclic components none). Theorem 87: feasible cores are the independent sets of the bicircular matroid, so greedy is optimal. Theorems 88, 89, 91 (averaging; disjoint pair intervals vs s negative boundaries; union bound + disjoint resources + Theorem 86).

**Verified by computation.** Corollary 85.1 on 1,500 random instances (C/d balanced with max |x| ≤ 6, d ≤ 9, random pair sets {±r}, r < d; BW cycle of C/d by DFS, expansion by Theorem 85): all valid BW cycles. The 64-element example (d = 17, 17·{233, 232, −1..−30} ∪ {±1..±16}, p = 4481): my construction (Theorem 47 core + alternating path) gives a valid integer BW cycle of width 3,978 (as reported), simple mod 4481, labels distinct mod p, p prime. Theorems 86–87 on 3,000 random multigraphs with loops, parallel edges and occupied vertices: 0 mismatches against brute force. Theorem 92: with V = (1,2,3,4,6) fixed no phase works; with (1,2,3,6,4) seven phases work; the stated ordering is simple.

**Not re-run.** Theorem 90 arithmetic tree family (92 and 476 labels).

**Consequence for the induction.** A minimum BW counterexample admits no split A = C ⊔ D with C ⊆ dℤ nonempty and max D − min D ≤ d (Corollary 85.2, using minimality for both C/d and D), and in particular no split into multiples of d plus inverse pairs of magnitude < d.

## 121. Median compression with at most one repair (report of 2026-11-30)

Scripts `experiments/certify/median_compression.py` (independent implementation of the strict-cut case of Theorem 93: median split, Theorem 94 two-colour sweep, final-pair reversal; doubled units), logs `median_compression.log`, `median_example120.log`.

**Checked by hand.** Theorem 93, strict cut: |U_H| = |V_L|, |V_H| = |U_L| and both paths have displacement D; bases lie in [0, D] and peaks in [H, D + w_m] with H > D, so cross-type collisions are impossible; the sweep (advance the lower path) leaves only forced final type-one peaks, and two distinct collisions would contradict monotonicity; reversing the final pair moves its peak to D − H < 0; widths D + w_m and H + w_m are both < max U + max V (each sign class has a high magnitude). Theorem 96 / Corollary 96.1 (translation leaves D unchanged and raises w_{m+1}). Theorem 97 (two-valued kernel vector: arm X has injective projections 0, c, …, rc; each greedy step of arm Y has ≤ 1 forbidden endpoint; zero-projection labels absorbed by minimality as in Theorem 17). Lemma 95 (median tie) read but not implemented.

**Verified by computation.** Every pair of equal-size equal-sum subsets U, V ⊆ {1..14} (up to swapping) with a strict median cut, translated by the Theorem 96 amount when D ≥ w_{m+1}: 352,146 instances (2,193 untranslated), construction always succeeds, never stuck; 107,632 needed the final-pair reversal. 119,610 tie instances skipped. 120-element example (p = 5101): balanced, inverse-free, D = 1800 < w_{m+1} = 1861, construction valid with no repair, min canonical mass over all dilations 19,971, P+N−1 = 3,838 < p.

**Scope.** Equal sign-class sizes and D < w_{m+1} (or translated sets). This gives BW for the concentrated comparable-magnitude regime; it does not cover unequal cardinalities or large dispersion (multi-median compression is open).

**Reach without translation (`median_reach.py`).** All strict-cut equal-size sets from {1..14}: when D < w_{m+1} the construction succeeds 2,193/2,193; when D ≥ w_{m+1} (the typical case, 349,953 sets) it succeeds only 51,056 times (14.6%). First failures: U = {1,2,5}, V = {1,3,4} (D = 4 ≥ w_{m+1} = 3). The dispersion hypothesis is therefore essential to the mechanism, not a proof artefact; the unconditional regime is a small fraction of balanced sets.

**Status of the programme (2026-11-30).** Graham's conjecture (Erdős #475) is not proved here. Proved, checked classes: zero-sum sizes ≤ 9 at all primes (§105, SAT, no DRAT); |A \ (−A)| ≤ 4 (§109); two-positive sets (Theorem 47); half-mass systems (Theorem 69); sparse common-mass spectra (Theorem 65); localized/aligned absorption families (Theorems 61, 63); congruence-separated absorption (Theorems 84–85); concentrated equal-size sets (Theorem 93). Single sufficient statement: S* (§115), verified for all non-symmetric balanced sets with max |x| ≤ 13; no proof.

## 122. Attempt on the three open steps (2026-11-30)

**Inductive strengthenings of S\*** (`experiments/certify/sstar_invariants.py`, `sstar_I1prime.py`; non-symmetric balanced sets only; "first edge" = edge leaving vertex 0):

| candidate | result |
|---|---|
| I1: every unmatched label can be the first edge | false from m = 4 ({4,1,2,−3,−4}, x = −3); 99 / 14,240 failures at m = 10 |
| I2: every label can be the first edge | false (121 at m = 10) |
| I3: every unmatched label can be the last edge | false (6,218 at m = 10) |
| I1′: some unmatched label can be the first edge | true through m = 9; false at m = 10 (2 near-symmetric sets, e.g. {10,1,2,4..9,−3..−10}) |

None of the natural anchor-on-an-unmatched-label invariants survives, so S* does not reduce to an induction of this form.

**Median compression with unequal sign sizes.** Pure (+H, −L) pairing needs |U_H| = |V_L| and |V_H| = |U_L|, whose sum forces |U| = |V|; an extension needs blocks with uneven sign counts (new construction, not attempted).

**Multi-median compression.** Not achieved; §121 shows the single-median mechanism succeeds on only 14.6% of high-dispersion sets.

None of the three steps is completed; the conjecture remains open.

## 123. Multi-band compression (report of 2026-11-30)

Script `experiments/certify/multiband_checks.py`; log alongside.

**Checked by hand.** Theorem 98 (bases x + s_i above the old path; troughs strictly increasing with gaps d_i + L_i − L_{i+1} > 0, top trough x + D − H_k < x − w; width D + L_1). Theorem 99 (inverse-pair bands jump below the whole path, then exchange + negate restores the invariant; an untouched path keeps width < J ≤ R; closure identity x − y + u − v = 0, intervals separated by u > w_Y, width u + w_X < u + v). Theorem 100 (uncrossing). Theorems 101–103 (monotone DP; unmatched tails add S). Theorem 105 (connector case analysis: u ∈ {6, 7} forces width ≥ 13; u = 1 forces Y empty but a negative label stays unmatched; reflection likewise).

**Verified by computation.** Theorem 98 on 3,936 random admissible instances: simple, disjoint from the old path, ends at the maximum, width exactly D + L_1. Theorem 104 family, k = 20 (n = 122): my implementation of the Theorem 99 construction with the stated matchings gives a simple integer cycle of width 561 (as reported, W = 581), simple mod the prime 587, labels distinct mod p; min canonical mass over all 586 dilations 7,276 and no dilation passes the global median test (both as reported). Theorem 105 ordering (1,6,−2,−3,7,−5,−4): simple, width 9. The F_23 ordering: correct set, sum 0, vertices distinct mod 23.

**Not re-run.** The 63,332- and 4,533-instance audits and the sampled modular audit (algorithms' candidate-matching families not reimplemented).

**Status.** Multi-band compression removes both restrictions of §121 under explicit clearance inequalities; Theorem 105 shows that single-pair interval-separated closure cannot be universal. The open step is closure with overlapping intervals (condition 𝒱_X ∩ (v + 𝒱_Y) = ∅), which is again equivalent in strength to the remaining conjecture unless made constructive.

## 124. Exact two-path closure (report of 2026-11-30)

Script `experiments/certify/twopath_closure_checks.py`; log alongside.

**Theorem 107 (exact criterion: disjoint monotone paths exist unless F = {a−c, b−c} with c < a < b < d): verified exhaustively.** All disjoint increment sets E, F ⊆ {1..8} with |E|, |F| ≤ 4 and every relative offset with four distinct endpoints: 103,402 configurations, 72 predicted exceptions, 0 mismatches against brute force over all orderings. Theorem 106's proof checked by hand: the only dangerous endgame is Δ = d − b among the last two increments of X; the one-step reservation h + Δ is created safely (Cases A, B); if both of Y's last two choices were blocked, v = b − h = e ∈ E ∩ F, contradiction.

**Theorem 109 / Corollary 109.1 / Theorem 110: checked by hand.** The cycle in Theorem 109 is (in the consistent reading) 0 →R→ S →+Q→ Q+S →(X backward)→ x →+P→ x+P →(Y backward)→ N →−N→ 0, width x + P < P + N. Theorem 110: Case II uses P > Q ≥ N; Case III's reserved height 1 + b cannot trap since T − q ≥ P + 1; the symmetric exception ordering is valid. Statement check: every set {1, Q, P} ∪ (−V), V ⊆ {1..12}, |V| ≤ 8 (62,289 sets) has a BW cycle (by search; the report's specific construction was not reimplemented).

**Examples.** (1, 6, −3, −2, 7, −4, −5): vertices 0, 1, 7, 4, 2, 9, 5, width 9 — resolves the Theorem 105 obstruction. Three-path example (E_i = {3,5}, {1,6}, {2,4}, starts 0, 3, 5): no disjoint construction (confirmed).

**Status.** Two-path closure is exact; three-path fixed-endpoint closure fails. The open step remains a structural reduction of arbitrary balanced sets to two interacting monotone paths.

## 125. Dense cores with at most ten holes (report of 2026-11-30)

Script `experiments/certify/densecore_checks.py`; logs `densecore_checks.log`, `densecore_R10_12.log`.

**Theorem 117 (every balanced D ⊆ [−R, R]∖{0} with |D| ≥ 2R − 10 has an R-representation, R ≤ 12): reproduced independently.** Exact memoized two-path search (both paths from 0, simple, in [0, R], common endpoint, labels / negated labels partitioning D), normalized by +R ∈ D: counts 177 (R ≤ 6), 376, 1,189, 3,589, 10,109, 26,389, 63,988 for R = 7…12 (total 105,817, matching the report), 0 failures.

**Example p = 1009, H = {−12, −9, 4, 7, 10}: reproduced.** The stated paths X, Y partition the core, are simple, lie in [0, 12] and end at 9; my implementation of the dense-core extension gives a 1,003-element integer cycle of width 1,007, simple mod 1009; the minimum hole radius over all 1,008 dilations is 12.

**Checked by hand.** Dense-core extension (ladder, Theorems 39/43). Theorem 118 (failed insertion with shift a at edge x→y means x or y ∈ S_a, so S_a is a vertex cover; Σ_a |S_a| = n(n−1)). Theorem 119 (Theorem 45 peeling of {−6,−5,−4,7,8}, verified at widths 8–11 in §109).

**Caveat.** Corollary 117.1 uses |Σ H| ≤ 75 < p to make Σ H = 0 over ℤ; for 25 ≤ p ≤ 73 this needs a separate check (the repo's exhaustive verification covers p ≤ 43, leaving 47 ≤ p ≤ 73).

## 126. Coverage audit, S_asym and the connected-cluster identity (report of 2026-11-30)

Scripts `experiments/certify/cluster_checks.py`, `atom_pair_check.py`; logs alongside.

**S_asym (strict sign rule h < 0 → positive, h ≥ 0 → negative, any starting vertex, for every non-symmetric balanced set).** Phase walks are exactly these cycles (they need not visit 0, unlike the §113 search). Independent exhaustive search: 0 failures through m = 9 (1, 5, 22, 86, 316, 1,133, 4,022 non-symmetric sets for m = 3…9); the report states 250,592 sets through m = 12. The stated 21-element ordering uses the right multiset and obeys the rule with distinct vertices from a suitable start (`hardest_example.log`). S_asym is stronger than S* (§115) and, with the ladder, implies BW.

**Theorem 120 (W = T(r−1)!(s−1)! embedded closed walks) and Theorem 121 (W = S + Σ connected-cluster weights κ(G) = (−1)^{k−1}[q]χ_G(q) ≥ 0): verified exactly** on all 19 balanced sets with max |x| ≤ 4 and ≤ 7 labels (brute-force walk count, cycle enumeration, partitions into zero-sum blocks, intersection graphs, chromatic linear coefficients): 0 failures. Saturated symmetric sets: {±1,±2,±3} (24 = 0 + 24) and {±1,±3,±4} (32 = 0 + 32). Proof checked by hand (Mayer/polymer expansion of log det(I−M) in the squarefree algebra; trace formula).

**Theorem 123 (an inverse pair can be absorbed into any zero-sum atom): proof checked by hand** (atom orderings are simple; endgame candidates −v, −u ≠ a since −a ∉ B; inserted vertices nonzero). Random tests in Z_n (n ≤ 23): 178 atoms + pair, all sequenceable with ≥ m(m−3)! circular orders.

**Not re-run.** The 254,687-instance portfolio audit (portfolio not reimplemented), Theorem 122 / formula (10) numerically.

**Status.** Two equivalent single targets now: S_asym, i.e. 𝔇(A) < T(r−1)!(s−1)! for non-symmetric A (Target A), or modular connected-cluster non-saturation (Target B). Both are exact, positive, cancellation-free inequalities; neither is proved.

## 127. Literature scan: approaches from other fields (2026-11-30, web search; secondary summaries, primary papers not re-read here)

- **Polynomial method / Combinatorial Nullstellensatz** (Hicks–Ollis–Schmitt, arXiv 1809.02684; follow-up in Arch. Math. 2020): Graham's conjecture for prime p holds for |A| ≤ 12 (and Alspach-type results for k ≥ n − 3). This exceeds this repo's own zero-sum certification (sizes ≤ 9, §105).
- **Rectification + dissociated-set structure** (Bedert–Kravitz, arXiv 2409.07403): |A| ≤ e^{(log p)^{1/4}}.
- **Absorption + Freiman–Ruzsa** (Bedert–Bucić–Kravitz–Montgomery–Müyesser, arXiv 2508.18254): large sets |A| ≥ p^{1−c}; F_2^n essentially resolved.
- **Rainbow subgraphs** (Bucić–Frederickson–Müyesser–Pokrovskiy–Yepremyan, arXiv 2503.01825): asymptotic version in every group (all but o(|A|) partial products distinct).
- **Fourier anticoncentration on Boolean slices** (Pham–Sauermann, arXiv 2602.15797): with the above, Graham's conjecture holds for all sufficiently large primes; no explicit threshold in the summaries (a news piece's "10^100" is unverified). Follow-ups: arXiv 2608.10015 (Kneserized anticoncentration, reverse absorption), 2610.34424 (finite abelian groups), 2610.40712.
- **Discrepancy / Steinitz** (arXiv 2608.00140, 2604.13355): BW is a one-dimensional Steinitz statement (prefix sums in a window of width P+N−1) with the extra requirement of distinct prefix sums; constructive prefix-discrepancy methods are a candidate source of techniques.

**Consequence for this programme.** The open part of Graham's conjecture is the finite range of primes below an ineffective threshold, for medium-size sets. Two routes: (i) make the large-p proofs effective and close the gap by computation; (ii) an elementary universal proof (BW / S_asym), which would also give the cyclic-group statement and is not implied by the large-p results.

## 128. Characteristic obstruction and sparse relation criterion (report of 2026-11-30)

Script `experiments/certify/torsion_rank_checks.py`; log alongside.

**Context.** The report's certification concern about Costa–Della Fiore–Fontana–Vena (arXiv 2603.20961, March 2026; rational row-span membership via numerical ranks) is the same issue recorded here in §85 and §87; its effectivization conclusion (explicit but astronomically large thresholds in Pham–Sauermann §5 and Nguyen–Tran–Vu §6) matches §87.

**Theorem A (if rank_ℚ B_A = rank_{F_p} B_A then A is rearrangeable; otherwise p^{r−s} ≤ (r+1)^{(r+1)/2}/2^r and p ≤ (s+2)^{(s+2)/2}/2^{s+1}): proof checked by hand.** A forbidden form f in the ℚ-row span keeps the ℚ-rank of [B; f] equal to r; since the F_p-rank is at most the ℚ-rank and equals s = r, f lies in the F_p-row span, contradicting f(a) ≠ 0. A generic integer kernel vector is then distinct, nonzero and zero-sum, and Kravitz's integer theorem orders it; the same permutation works for A. Smith normal form plus the 0/1 Hadamard bound give the inequalities. This complements Theorem 17 (§103).

**Correction.** The stated consequence p ≤ n^{n/2}/2^{n−1} assumes s ≤ n − 2, but s = n − 1 occurs (e.g. p = 11, A = {9,4,7,5,3,8,6,2}: r = s = 7 = n − 1; also p = 13, n = 9: r = 9, s = 8). From s ≤ n − 1 one gets p ≤ (n+1)^{(n+1)/2}/2^n.

**Theorem B (sparse relation criterion): checked.** Interval probability n/C(n,k), the union bound and the three-term Bonferroni lower bound are valid; the bound with a maximum inverse-pair matching is ≥ 1/4 for all n = 6…20 (exact closed form (2n²−11n+18)/(6(n−1)(n−3)) for even n confirmed) and agrees with exact enumeration for n ≤ 9 (0.267, 0.333, 0.295, 0.343). Corollary (binary vectors in an s-dimensional subspace ≤ 2^s, hence rearrangeable if 24(2^s − 1) < (n−1)(n−2)) correct.

**Status.** Every zero-sum counterexample needs a rank drop r > s and at least (n−1)(n−2)/24 + 1 zero-sum bipartitions (≥ 2^s ≥ that bound), with p bounded explicitly in terms of r − s and s. The residual "torsion-rich interval-covering relation systems" is equivalent to the conjecture; not resolved.

## 129. Two-atom non-saturation: minimum-atom absorption (report of 2026-11-30)

Script `experiments/certify/two_atom_checks.py`; log alongside.

**Main claim (Corollary 124.1).** Every zero-sum A ⊆ F_p^× with no partition into three nonempty zero-sum parts is rearrangeable. Consequence (Theorem 132): a counterexample has a ≥ 3-part zero-sum partition, every minimum atom has a non-atomic complement, and |A| ≥ 3k (k = minimum zero-sum subset size).

**Checked by hand.** Lemma 125 (insertion vertices distinct, avoid 0 and d, by minimality of k). Lemma 126 (a forbidden candidate gives a zero-sum set of size ℓ−1+j ≥ k, so only F_ℓ, |F_ℓ| = ℓ, matters; F_ℓ = F_{ℓ−1} ∪ {w_{k−ℓ+1}}). Lemma 127 (direct dead end ⇒ R − s = F_ℓ; summing gives s, so R is unique). Lemma 128 (a non-direct trap has exactly one admissible move e with F_{ℓ−1} − e ⊆ F_{ℓ−1} ∪ {q}; a set losing exactly one element under translation is a single run of the cycle generated by e, i.e. an AP). Size 3 needs a blocked size-2 child (none); size k+1 would force F − e = F (impossible); sizes > k+1 have ≥ 2 admissible moves into unblocked children. Theorem 130 (backward choice; the last genuine choice is c_2 among two labels, which fixes w_1). The balanced sizes m ∈ {k, k+1} and k = 2 are handled by direct counting (Steps 5–6); k = 2 recovers Theorem 123.

**Verified by computation.**
- Explicit instance: p = 1,000,003 (inferred from the stated vertices; prime), C and B zero-sum, stated D_3 ⊆ B, final ordering has 10 distinct vertices mod p.
- Lemma 129: 2,947 random non-AP sets (p ≤ 53, t = 4..9): never more than one AP completion.
- Construction (my implementation of Theorem 130 + exact blocked-state search): 4,476 random instances with p ∈ [101, 149], k = 3..6, m = k..9, C a genuine minimum zero-sum subset of A, B arbitrary (not necessarily an atom): the nonprogression C-order always exists, and a B-order starting at d avoiding F always exists — the stronger insertion statement held in every case.

**Not re-run.** The report's exhaustive p ≤ 19 audit (4,938 partitions) and targeted higher-cardinality audit.

**Status.** The two-atom regime is resolved analytically; Theorem 123 is the k = 2 case. Open: simultaneous internal simplicity of a non-atomic complement B and avoidance of F (𝒮(B) ∩ ℱ(B, C, d) ≠ ∅).

## 130. Correction withdrawn; full-rank theorems (report of 2026-11-30)

Script `experiments/certify/rootdeleted_check.py`; log alongside.

**§128 correction withdrawn.** Theorem A's matrix B_A is root-deleted (n − 1 columns, rows = zero-sum subsets avoiding a_n), so (a_1, …, a_{n−1}) ∈ ker_{F_p} B_A and s ≤ n − 2. Every example in §128 drops by one under this convention, e.g. p = 11, A = {9,4,7,5,3,8,6,2}: full (r, s) = (7, 7), root-deleted (6, 6); p = 13, n = 9: (9, 8) → (8, 7). In all five examples the root-deleted s equals n − 2. The original bound p ≤ n^{n/2}/2^{n−1} stands; the §128 "correction" mixed conventions.

**Theorems C and D (full rational rank of the relation matrix / of every covering family for a minimal counterexample).** These are Theorem 17 of §103 (rank_ℚ M_H = n in the full-column convention, i.e. n − 1 root-deleted). The lifting lemma is the same G × ℤ two-ascending-arms construction, and the reduction for the non-zero-sum set Z is the one recorded there. Rechecked by hand: if no z ∈ Z can be replaced by z − S, then Z = {S, 2S, …, kS} and (k−1)(k+2) ≡ 0, so k ∈ {1, p − 2}; the rotation argument shifts all nonempty partial sums by S.

**New quantitative consequence: checked.** Full rank plus the determinantal bound give p^{n−1−s} ≤ n^{n/2}/2^{n−1}, hence (p ≥ n + 1) s > n/2 − 1 + (n−1)·log 2/log(n+1): for example s > 6.6, 13.3, 26.3, 51.5 at n = 10, 20, 40, 80. The modular rank of a minimal counterexample must be linear in n.

**Example.** A = {1,2,3,4,5,6,7,11} ⊆ F_13: root-deleted ranks (7, 6) (full rank, one modular drop), yet (1,2,3,4,5,7,11,6) is valid (vertices 0,1,3,6,10,2,9,7). Full rank with a modular drop is necessary but not sufficient for a counterexample.

## 131. Multi-atom absorption: split-breaking prefixes (report of 2026-11-30)

Script `experiments/certify/multiatom_checks.py`; log alongside.

**Checked by hand.** Lemma 133 (a zero-sum interval avoiding G_0 would contain the alternating pattern d, g_i, e, g_i′, i.e. four membership transitions). Lemma 134 (two deficient translates of H inside a non-AP F force H, hence F, to be an AP). Theorem 135 (Condition I via Cauchy–Davenport |E_0 + G| ≥ k + 2; Condition II via the translate argument). Theorem 136 (greedy middle portion with ≥ k + 1 candidates, Theorem 135 for the last two groups avoiding the unique dangerous anchor height, completion by the §129 endgame since more than k labels remain). Theorem 137 Case I (atoms of B are disjoint, so every zero-sum subset of B is a union of atoms; a zero-sum AP of length < p is centred at 0, so no size-k atom is an AP). Theorems 139–141 (constructions and reductions) read.

**Verified by computation.**
- Lemma 133: 3,000 random interleaved completions; no proper union of groups is a cyclic interval.
- Lemma 134: 3,994 random instances, never more than one deficient translate.
- Theorem 135: 5,880 random instances meeting Condition I or II; a valid two-step choice always exists.
- Section 10 array: rows and columns sum to 0, nine distinct magnitudes, all nine membership classes singletons.
- End-to-end (my implementation of the Theorem 136 construction: nonprogression C-order, interleaving prefix avoiding F, exact completion avoiding F, insertion): 195 random instances (p ≈ 211–233, k = 3, two or three disjoint atoms of size 3–4 forming all zero-sum relations of B); every output is a simple cyclic ordering of A.

**Source note.** The nine-element boundary case cites the CDFV size-22 result (uncertified, §85). It is covered instead by §105 (zero-sum sizes ≤ 9, all primes) or Hicks–Ollis–Schmitt (|A| ≤ 12).

**Status.** Proved: minimum-atom absorption into any complement whose zero-sum atoms are pairwise disjoint (any number of atoms), and into grouped complements with large membership classes. A counterexample needs persistent overlap with small membership classes after deleting every minimum atom (Theorem 140). The array family shows that this regime is nonempty; the open step is a universal split-breaking prefix for the zero-sum hypergraph.

## 132. Local absorption experiments (2026-11-30)

Scripts `experiments/certify/local_absorb.py`, `local_repair.py`; logs alongside. Definitions: A = B ⊔ C, C a minimum zero-sum subset. "Exact local absorption" for a simple cyclic ordering V of B: some edge y → z, ordering of C and cut j with y + w_i ∉ V (i ≤ j) and z + w_i ∉ V (j ≤ i ≤ k−1). "Cone-style": every proper prefix avoids both y + V-collisions and z + V-collisions (the certificate form of the cone escape theorem).

| p | (A, minimum atom) pairs, n ≤ 9 | some V absorbs (exact) | some V absorbs (cone-style) | fixed simple V failing |
|---|---|---|---|---|
| 7 | 3 | all | all | 0 / 6 |
| 11 | 100 | all | all | 30 / 860 |
| 13 | 428 | all | all | 612 / 13,480 (4.5%) |

Every failing fixed V at p = 11, 13 (642 orders) is repaired by a single swap that keeps the ordering simple: 618 by one cyclic-adjacent transposition, 24 by one arbitrary transposition, none needing more.

Extension (n ≤ 10, `local_absorb_ext.log`): p = 17: 6,456 pairs, exact and cone-style local absorption always exist; fixed simple V fail 23,200 / 1,855,952 (1.25%). p = 19: 20,118 pairs, always exist; fixed V fail 53,190 / 9,204,222 (0.58%). The failing fraction decreases with p. (One-swap repair not yet run at p ≥ 17.)

## 133. Verification of the near-rectification report (subagent audit)

Scripts `experiments/certify/near_rect_verify.py`, `near_rect_claim4_min.py`; log `near_rect_verify.log`. Exact arithmetic mod p.

- **Difference exclusion: PASS.** Exhaustive at p = 11 (120 (A, C) pairs) and p = 13 (458): no proper subset of a minimum atom sums into B ∪ −B.
- **Local cone escape: PASS.** 19,103 (instance, edge) pairs with p ∈ {13,17,19} (plus 23, 29, 31); 15,632 had an integer certificate h ∈ {−2..2}^k; all 344,640 + 167,979 constructed cycles simple. Proof re-read: the cut j = |C₊| + |C₀| ∈ [1, k−1]; prefixes up to j have positive h-weight, as do prefixes beyond j.
- **Aggregate criterion: PASS (weak test).** Whenever the inequality held (3,631 + 1,449 instances) absorption succeeded; at these sizes the inequality almost always holds.
- **Low-energy theorem: FAIL as stated.** E(X, V) < km does not suffice. Counterexamples all have k = 2, e.g. the report's own p = 13 example (C = {1,12}, B-order (2,3,9,5,7): E = 6 < km = 10, no insertion), p = 17, A = {13,3,16,7,10,11,8}, C = {7,10}; exhaustive k = 2 search: 30 at p = 11, 612 at p = 13. Cause: each v with v + c ∈ V kills two edges, so the double count loses a factor 2. With threshold **E < km/2**, 0 failures in 5,654 + 2,352 qualifying pairs (k ≤ 3, plus 20 with k = 4; coverage for k ≥ 4 thin).
- **Inverse-pair example: PASS.** All 20 cut choices and every placement of 1, 12 into (2,3,9,5,7) fail; (1,3,12,9,7,5,2) is valid.
- **Necessary conditions |D| ≥ k and ordered-pair separation: PASS** (positive spanning of a (k−1)-space needs ≥ k vectors; h = e_a − e_b is an escape otherwise).

## 134. Reconfiguration counterexamples; blocking number (2026-11-30)

Report: one-swap local absorption is false. p = 11, C = {5,6}, B-order (10,7,9,4,1,3,2,8) needs two swaps; p = 17, C = {8,9} needs three. Decisively, p = 13, C = {6,7}, B-order (9,8,12,11,1,3,2,4,10,5) is simple and non-absorbable, and no transposition keeps it simple (an isolated vertex of the transposition graph). Block reversal repairs that one but fails at p = 17. Corrected low-energy theorem (E(X,V) < km/2) proved for all k. Independent verification delegated (`swap_counterex_verify.py`, pending).

**Blocking number** (`experiments/certify/blocking_number.py`; log alongside). β(B, d) = minimum |F| (0, d ∉ F) such that every simple ordering of B starting with d meets F. Exhaustive over zero-sum B ⊆ F_p^×, 3 ≤ |B| ≤ 7, p = 11, 13: min β = 2, 1, 3, 2, 3 for m = 3…7 (both primes). Arbitrary forbidden sets of size 1–2 can already block, so a forbidden-vertex induction must use the arithmetic structure of atom-insertion sets (as §129's Lemma 126 does), not just |F|.

**§134 verification (subagent; `experiments/certify/swap_counterex_verify.py`, log alongside): all claims PASS.** p = 11: 6 of 28 transpositions keep the ordering simple, none absorbable; BFS distance exactly 2; inserted ordering valid. p = 17 (C = {8,9}): BFS distance exactly 3; stated final ordering valid. p = 13 isolated ordering: simple, not absorbable (all 90 cut pairs fail), no simplicity-preserving transposition; block reversal of positions 5..8 repairs it. p = 17 block-reversal obstruction: missing pair {8,9}; exactly one simplicity-preserving transposition, (1,4) (1-indexed), not absorbable; no proper block reversal of length 2..12 keeps it simple; BFS distance 3. Corrected low-energy theorem (E < km/2 ⇒ local absorption): 0 counterexamples (k = 2: 6,761; k = 3: 3,980; k = 4: 86 instances), proof identities checked; untested for k ≥ 5 (no instances found at p ≤ 31).

## 135. Array prefix packing and Theorem 148 (report of 2026-11-30; subagent verification)

Script `experiments/certify/array_prefix_verify.py`; log alongside. All claims PASS.
- Lemma 142: 32,304 (prefix, zero-sum Z) pairs, formula equals the exhaustive minimum over completions in every case.
- Numerical array: split-breaking prefixes of length 1..5 number 0, 0, 0, 0, 936; prefix (1,2,6,7,3) gives minima (4,4,4;4,4,4).
- Mod-211 example: valid (12 distinct vertices as stated); the array's proper zero-sum subsets mod 211 are exactly rows, columns and complements. Caveat: C = {40,50,−90} is a minimum zero-sum subset but ties with the rows and columns (also size 3).
- Theorem 143: over (a,b,c,d), 936 generic split-breaking length-5 prefixes; 18 unordered 4-packings, each with 146 plain subset-sum and 4 doubled cross differences (as claimed); none with all plain. Example packing (cells): (1,2,6,7,3), (2,8,6,1,5), (7,1,6,8,4), (8,7,6,2,9).
- Theorem 148: 4,320 random instances; the criterion matches exhaustive enumeration always.
- Multi-array (2–4 copies, scales 101^i mod 10007): rearrangeable (DFS); the Theorem 146 construction itself was not rebuilt.

## 136. Prefix–remainder census (subagent experiment)

Script `experiments/certify/prefix_remainder_test.py`; logs `prefix_remainder_test.log`, `prefix_remainder_test_ext.log`. All zero-sum A ⊆ F_p^× up to dilation, p ∈ {11,13,17} (6 ≤ n ≤ 10) and p = 19 (all n ≥ 6); every minimum atom C, connector d, C-ordering and prefix by DFS; witnesses rebuilt and checked.

- **Strict lemma (R zero-sum-free, |R| ≥ k+1, Theorem 148 conditions, remainder ordering avoiding F): false for small B.** 170 of 527 (A, C) orbits fail in the requested range, all with m ≤ 6 (one exception: A = F_13^×, m = 10, capacity slack exactly 0). Smallest: p = 11, A = {1,2,3,8,9,10}, C = {1,10} (B = {2,3,8,9} has no zero-sum-free 3-subset); p = 11, A = {1,2,3,4,5,8,10}, C = {1,10} fails although a zero-sum-free 3-set exists with capacity slack 3; smallest k = 3: p = 13, A = {1,2,3,5,6,9}, C = {1,3,9}. At p = 19 failures occur up to n = 9 and none for n ≥ 10. The category "(i)–(iv) hold, (v) fails" never occurs.
- **Relaxed lemma (|R| ≥ 1) = plain absorption** (|R| = 1 makes (ii), (iii) automatic). It holds in every non-degenerate instance through p = 19: there is always a connector d, a C-ordering and a simple ordering of B starting with d avoiding F. Only failures: m = 0 (A itself an atom, trivially rearrangeable).

**Consequence.** The core statement 𝒮(B) ∩ ℱ(B, C, d) ≠ ∅ for some (d, C-order) is verified exhaustively through p = 19 and remains the induction step. The zero-sum-free tail of size k+1 is available only for larger complements (empirically n ≥ 10); a proof via Theorem 148 must treat small m separately (finite range).

## 137. Two-ended greedy and vertex spread (subagent experiment)

Script `experiments/certify/twoended_spread.py`; log alongside.

**ABS holds exhaustively through p = 23.** Every zero-sum A ⊆ F_p^× (p = 13, 17, 19, 23; all sizes; up to dilation, weighted), every minimum atom C, every d and C-ordering: exact search shows some valid F-avoiding simple ordering of B starting with d exists in 100% of (A, C, d, C-order) instances (10,633,040 at p = 23), and every (A, C) has a working choice (70, 589, 1,978, 24,183 pairs).

**Randomized greedy with restarts** (≤ 200): succeeds for all but 3 (two-ended) / 2 (one-ended) of 10.6M instances at p = 23, all in A = F_23^× and all feasible (single-run success ≈ 2–3%). First-try success ≈ 0.66–0.80; average restarts grow with density (≈ 1.0 at |A| = 4, 1.3–1.5 at |A| = 12, 7–9 at |A| = 20, 33–42 at A = F_23^×). Two-ended uniform greedy is slightly worse than one-ended. The p = 29 and p = 43 dead-end instances of the previous report are easy for randomized greedy (single-run success ≈ 78–89%; all (d, C-order) pairs feasible).

**Vertex spread.** Over all simple orderings of random B′ (|B′| = 5..9, p up to 101): vertices in B′, −B′ (cycle) / σ − B′ (path), and d + B′ (first label fixed) are visited with probability ≈ 1/|B′|; generic vertices with ≈ c·max(1/|B′|, |B′|/p), c ≈ 2–3. A union bound over an adversarial forbidden set of size 3 fails for p ≤ 23.

**Reading.** Hardness of ABS comes from density (m close to p), not from F; the dense end is exactly where the §109/§125 dense theorems apply. A probabilistic proof of ABS must handle low-depth forbidden vertices (F ∩ (B′ ∪ −B′ ∪ (d + B′))) by the free choice of d and C-ordering, and use spread for the rest.

## 138. Window counterexamples and tail lemmas (subagent verification)

Script `experiments/certify/window_counterex_verify.py`; log alongside. All PASS.
- Theorem 150 (endpoint inequality) re-derived; no violation in 628 window-admissible prefixes.
- p = 17, A = {1,2,3,4,5,11,12,13}: minimum atoms exactly {4,13}, {5,12}; both endpoint sequences match (minimum 17, so the window lemma fails for every dilation); exact-spectrum certificate valid, final ordering (4,2,13,5,3,1,11,12) simple.
- p = 23, A = {1,2,3,7,8,10,11,14,17,19}: inverse-free, minimum atoms exactly the five triples; deleting any one leaves two intersecting minimum atoms; endpoint minima 24, 24, 26, 26, 24 (window lemma fails); certificate valid (C-order (3,1,19), d = 10), final ordering simple.
- p = 101 Theorem 153 example: C = {13, 88} the unique minimum atom; the window trap and exact-spectrum set {84,89,90,92,93,98} confirmed; no window-valid prefix from 2 exists; prefix (2,1,−5,−11,−7) satisfies Theorem 148; final ordering simple.
- Theorem 154 (extendible endpoints): 24,340 split-breaking prefixes, 0 violations; proof checked. Theorem 149 (tail shortening): proof checked; 14,084 extensions, 0 failures.

## 139. Dead-end counterexamples (subagent verification)

Script `experiments/certify/deadend_counterex_verify.py`; log alongside. All PASS.
- p = 29: C = {14,18,26} is a minimum zero-sum subset (k = 3) but not unique (12 zero-sum triples in A); B non-atomic (34 proper zero-sum subsets); F = {15,23,26} non-AP; both dead-end remaining sets confirmed (purely internal); the six-ordering table (5,4,5,3,2,2) reproduced.
- p = 43: C = {7,39,40} a minimum zero-sum subset (21 zero-sum triples in A); F = {3,26,39} from the unique C-order (39,7,40) with d = 23; children 21 and 31 are purely internal dead ends, children 6, 16, 26 are not. A is rearrangeable, and ABS still succeeds at d = 23 for all six C-orderings, e.g. (23,6,9,10,11,14,19,13,16,21,31,26,25,42,35) avoids F.
- p = 11: F = {6,8} from C-order (8,3), d = 9; both legal children of prefix (9,1,4,10) are purely internal dead ends.
- Depth bounds: (a) ≤ max(0, t−k+2) colliding labels — 0 violations, attained at 3,724 nodes; (b) m ≥ 3ℓ + k − 6 (m = |B|) — 0 violations in 17,475 + 2,518 occurrences (only ℓ = 3–4, k = 2–3 arose).

## 140. Big-tail experiment (subagent)

Script `experiments/certify/big_tail_test.py`; log alongside. Exhaustive up to dilation, p = 13, 17, 19, 23, every minimum atom, m ≥ 2.
- A zero-sum-free R ⊆ B with |R| > (m−k+2)/2 exists in 29/70, 412/589, 1,348/1,978, 15,574/24,183 (A, C) pairs; largest zero-sum-free size saturates near 5–6, so the regime only covers m ≤ 11 here.
- Requiring also |E_B(R)| ≥ 2 (Theorem 154) leaves few applicable pairs (2,447 at p = 23). Among applicable: 0 failures at p ≤ 19; 157 failures at p = 23, all k = 2, m = 9 (smallest: A = {1,…,10,14}, C = {9,14}, only admissible R = {1,2,3,4,5}).
- Every failure is external: h + Σ(R) is an interval of length 16 of 23 residues that every F-avoiding prefix meets (condition (iii)); no failure is caused by an internal collision. Without the E ≥ 2 condition, big tails mostly fail (from m ≥ 5) with many purely internal dead ends.
- Prefix stage is easy where an admissible R exists: randomized greedy finds a valid prefix in 100% of successes (no internal stalls).

**Reading.** The big-tail route is limited to small m and is killed by interval-like Σ(R); it is not a universal route to ABS. Control of h + Σ(R) (non-interval spectra) would be required.

## 141. Rotation–window absorption census (subagent experiment)

Script `experiments/certify/rotation_tail_test.py`; log alongside. Exhaustive up to dilation: p = 11, 13 (all |A|), p = 17 (|A| ≤ 14), p = 19 (|A| ≤ 12); every minimum atom C and every simple cyclic ordering σ of B. RTA_t: rotate, freely reorder the t labels before the host label, insert C around the host. Variants: FOL (window after the host; mirror of PRE, same totals), WIN (any t+1 consecutive labels, insertion around any of them). Independent brute force agreed on 1,200 random checks.

- k ≥ 3 (all m ≤ 6 available): every σ succeeds at t = 0.
- k = 2: max t_min grows with m — PRE 2, 3, 3, 4, 5, 6 for m = 5, 6, 7, 8, 10, 11–12; WIN reaches 5 (p = 13, m = 10). Smallest case beyond k+1: p = 11, A = F_11^×, C = {1,10}, σ = (2,3,5,4,9,8,6,7) (PRE 5). Global PRE max 6: p = 13, A = F_13^×, σ = (2,3,4,7,5,11,8,6,10,9). The isolated example needs PRE 4 / WIN 4.
- Hard σ concentrate where A is dense (A = F_p^× or close, C = {±x}): e.g. at p = 13, m = 10, 11,652 of 25,992 σ fail at t = 0.

**Reading.** A window bound depending only on k is false in the dense k = 2 regime, which is the regime already covered by the ladder (§109) and dense-core theorems (§125). Whether t_min stays bounded outside the solved regimes is open.

## 142. Two-ended obstruction report (subagent verification + p = 83 check)

Scripts `experiments/certify/twoended_obstruction_verify.py`, `p83_twoended_check.py`; logs alongside. All claims PASS.
- p = 11 blocked example and the exhaustive table (m = 5: 80/0, 6: 440/0, 7: 0/0, 8: 2,652/22) reproduced.
- p = 43: k = 3, C = {1,2,40} a minimum atom (one of 28 zero-sum triples); F = {2,42,23} only from C-order (2,40,1), d = 24; arms and complete blockage confirmed. A is rearrangeable, and ABS holds for all 102 (C-order, d) pairs and for every one of the 28 minimum atoms — the blocked state is an adversarial partial construction, not an obstruction to absorption.
- p = 83 (report's code, run directly): all assertions pass; both ends blocked (u = 9, v = 43); |W| = 35, |W ∩ (u+v−W)| = 14; A inverse-free with 135 zero-sum triples, C a minimum atom.
- Remainder existence: no violations (p ≤ 17, k = 2 only exercised; exception k = 2, m = 4 genuinely needed; minimum fraction 0.300 ≥ 1/(m−k+2)).
- Candidate separation |L ∩ M| ≤ 1 holds for |R| ≥ 3 (fails trivially for |R| = 2); two-ended depth inequality: 0 violations in 15,270 blocked states.
- Two-forbidden-height closure: 0 failures (16,074 random tests + all 49,328 cases with |R| ∈ {3,4} at p = 17).

## 143. Reports received 2026-11-30 (pending independent verification)

Received, not yet independently audited (verification subagents stopped at the usage limit): roadmap memo; conditional slice spread via the Lu–Székely lopsided local lemma; exact conditioned expected-energy formula and cut-averaged threshold E < (k−1)m (Theorems 164–173); crossing-bipartition local lemma, short-interval elimination for m ≥ 8r³, two-scale absorption; trace-mass absorption L_C ≤ 2 for k ≥ 4, two-level traces, three-direction hole closure, bipartite Fourier intersection, adjacent-cut stability (Theorems 174–180); third-moment simultaneous repair with collision-class anchors (Theorems 1–6 of that report).

Quick check done here (`experiments/certify/p31_quickcheck.log`): Proposition 180's set A = {1,4,6,9,12,13,15,17,20,21,23,24,26,28,29} ⊆ F_31 is zero-sum, inverse-free, has exactly 16 zero-sum triples and no zero-sum pairs; the stated absorption of C = {1,4,26} into (15,6,24,20,17,9,29,28,13,12,23,21) gives a simple ordering (15 distinct vertices, as stated). The 107.5M-cycle energy enumeration was not rerun.

Digests of all seven reports received on 2026-11-30 (window types; roadmap; conditional spread; expected energy; crossing local lemma; trace mass two; third-moment repair) are saved in `research/reports/incoming/2026-11-30_*.md`.

## 144. Report J: anchored repair fails at every linear density; unrestricted repair (local checks)

Digest: `research/reports/incoming/2026-11-30_J_unrestricted_repair.md`. Script `experiments/certify/unrestricted_repair_check.py`, log alongside.

- **Retraction of the §143-memo target.** The subcritical anchor-conflict lemma is false. Double-loop witnesses (v_i = v_h, w_i = v_j, w_h = v_ℓ) number Θ(c⁴p) in expectation at n = cp, which forces two incompatible anchors in one collision class. The report's second-moment proof was not audited here, but the empirical double-loop frequency matches: 4/200 at c ≈ 0.1, 93/200 at 0.2, 200/200 at 0.4 (p = 1009); 30/30 at c = 0.2 (p = 10007).
- **Theorem 2 (unrestricted repair ⇔ 2-SAT): PASS.** It agrees with brute force over all independent swap sets on 1120/1120 instances (p ≤ 19, n ≤ 11).
- **Theorem 5 (rank ≥ 2s − a(I), s < n/2): PASS.** Exhaustive for n ≤ 12 in the translation-free frame; the difference form also holds in the pinned frame. The only failures put the constant root v_n = 0 in I.
- **Theorem 4:** correct up to a typo. To retain the original endpoint v_i, root the tree at w_i.
- **Ensemble (one round of unrestricted repair, uniform orderings):**

  | c | p=1009 | p=5003 | p=10007 |
  |---|---|---|---|
  | 0.1 | 200/200 | — | 30/30 |
  | 0.2 | 194/200 | 39/40 | 30/30 |
  | 0.3 | 157/200 | 17/40 | 8/30 |
  | 0.4 | 10/200 | — | — |
  | 0.5 | 0/200 | — | — |

  Hall allocation (Theorem 3) succeeds in every sample through c = 0.4, and in 171/200 at c = 0.5.
- **Reading.** The success rate at c = 0.3 *decreases* with p, so one-round repair has a sharp threshold c* ∈ (0.2, 0.3). The binding constraint is the adjacency/implication structure (Step B), not allocation. A minimal unsatisfiable 2-CNF needs clauses ≥ variables + 1. With R runs of consecutive positions, the free adjacency clauses give r ≥ R + 1 equation-clauses, which costs O(1/p) per bounded witness. But value classes of size ≥ 3 and rank loss inside runs (Theorem 5) can break this count, which is the expected source of the threshold.
- **Follow-up: greedy start + one round of repair** (`greedy_then_repair.py`, `greedy_structured.py`, logs alongside; runs stopped early at large p, and the logs hold the completed rows).
  - **Random sets.** Greedy start = a random label whose new partial sum is unused. Success on every sample through c = 0.69 and 98/100 at c = 0.79 (p = 1009); 30/30 at c = 0.3, 0.4 and 0.5 (p = 5003). Mean collisions before repair are 0.1–3.
  - **Structured sets.** Symmetric interval {±1..±n/2}, interval plus balancing element, two dilated intervals, and Bohr-type sets (large Fourier coefficient): every sample succeeds through c = 0.7 (p = 1009) and c = 0.3 (p = 5003). Several constructions were skipped because they produced no valid zero-sum set.
  - **Reading.** Starting the one-round repair from a uniform ordering is the wrong design: it starts with Θ(cn) collisions. A greedy start leaves O(1) collisions, concentrated at the end, and the open problem becomes greedy-process analysis plus endgame absorption, which is the nibble-plus-absorber pattern. This is evidence only; nothing here is proved.

## 145. Report K (audit): cyclic-gap and support absorption (local checks)

Digest: `research/reports/incoming/2026-11-30_K_audit_gap_absorption.md`. Script `experiments/certify/gap_absorption_check.py`, log alongside.

- **Theorem A (exact cut count (g⁺ + g⁻ − k − 1)₊): PASS**, 51,962/51,962.
- **Support identity: PASS. Theorem B: PASS**, 5,814/5,814.
- **Theorem C gap inequalities: PASS**, 64/64 on 32 totally failing fixed cycles.
- **Theorem D collision band: PASS**, 28,056/28,056.
- **p = 31 fixed-cycle triple failure: reproduced.** The repaired ordering is simple.
- **Not rerun:** the 107.5M-cycle census, including the mean support ≈ 24.68 > 24 for every atom.
- **Reading.**
  - Theorem B is a strict improvement on the cut-averaged energy criterion E < (k−1)m, since |V−X| ≥ km − E/2.
  - Theorem B is an endgame lemma, valid only for m < 2p/(k+1). Under a Poisson heuristic, |V−X| ≈ p(1 − e^{−km/p}), so the averaged support certificate should cover km/p ≲ 0.87 at k = 3 and km/p ≲ 1.59 as k → ∞.
  - The p = 31 mean (24.68) beats the Poisson prediction (≈ 21.3), which is consistent with Theorem D pushing collisions onto diagonals.
- **Status table:** the ABS census extent is p = 23, not 43.

## 146. Report L: triple Hall absorption and the type potential (local checks)

Digest: `research/reports/incoming/2026-11-30_L_triple_hall.md`. Script `experiments/certify/triple_hall_check.py`, log alongside.

- **64-type potential (Theorem 4): reproduced exactly.** 1,585 bad transitions, 124 zero-slack, 0 negative-slack; one critical SCC; ≤ 3 noncritical types per path.
- **Theorem 2:** 2,803/2,803 edges match brute force.
- **Theorem 1 (n = 2k+1 descent):** 250/250.
- **p = 31 exceptional V:** the failing cycle is the unique simple cycle on V, confirmed.
- **Theorem 5 and Hall deficiency:** hold on all 482 random inverse-free cycles tested.
- **Theorem 6:** the dimension gap is confirmed numerically up to n = 80.
- **Not rerun:** the 2.93M exhaustive Hall census and the 320k comparison.
- **Reading.** Hall and rectangle are certificates on the vertex set V. The exceptional V shows that a proof must construct V, not reorder over a fixed V. Theorem 5 reduces the minimum-triple case at vertex density ≲ 0.478 to a 7-point pattern-frequency lemma for a constructed cycle.

## 147. Report M: greedy sequencing with spectral control (local checks)

Digest: `research/reports/incoming/2026-11-30_M_greedy_spectral_endgame.md`. Script `experiments/certify/greedy_spectral_check.py`, log alongside.

- **K1 (quadratic-residue dead end): PASS** at p = 137, 1009, 10007, 100003. α(s) = 0 against means of about p/8; every Fourier coefficient is ≈ √p. This retracts G1 in its deterministic Fourier form (proposed in §144 / the report-J memo).
- **K2: PASS.** Exact Parseval identity; 12,467/12,467 extension steps.
- **K3–K6:** read, not audited. They cover the dense Fourier-pseudorandom regime only, with an inexplicit p₀.
- **Strategic note.** Exhaustive verification costs about 2^p and stops near p ≈ 45–60, while the martingale constants give a p₀ far beyond that. So K3–K6 can at best reprove asymptotic results already in the literature (Pham–Sauermann; BBKMM). An all-primes proof needs deterministic statements valid for every p, such as ABS / triple Hall (§137, §146). The probabilistic work is useful only as a source of mechanisms.

## 148. Report N: Schubert-basis descent kernel, content conservation, split filtration (local checks)

Digest: `research/reports/incoming/2026-11-30_N_schubert_descent.md`. Script `experiments/linear_alternation/schubert_descent_check.py`, log alongside.

- **Theorem 1 (exact kernel of the ρ_n ∂_w family):** the kernel dimension equals dim (x^{n−1})_d in every degree, n ≤ 5.
- **Single-swap content preservation:** holds for m = 4..8.
- **Split corollaries:** u² q̃, u t q̃ and the monic term u^r t q̃ are nonzero for n ≤ 8.
- **Reading.**
  - The conservation theorems legitimize the §62 descent lattice: the full family ρ_n ∂_w loses no prime-power information.
  - The open step "Q_{n−1} ≠ 0 ⇒ t Q_{n−1} J_n ≠ 0" is equivalent to Q_n ≠ 0 by single-swap preservation. It is the §65 product-persistence statement, not a reduction.
  - The genuinely new handle is the u-adic filtration (3), which makes leading-layer extraction quotient-compatible.

## 149. Report O: dense greedy + exact pair-reserve absorption (asymptotic; partial checks)

Digest: `research/reports/incoming/2026-11-30_O_reserve_exhaustion_dense.md`. Script `experiments/certify/dense_gap_check.py`, log alongside.

- **L1 (dense spectral gap):** PASS numerically; intervals are the worst case.
- **L4 (pair-reserve accounting) and sum-conservation closure:** checked by hand.
- **L2, L3, L5:** read, not audited.
- **Reading.**
  - L5 is a fixed-density asymptotic theorem with p₀ ~ exp(α⁻⁶ ε⁻¹³⁷), in a range already covered by the literature.
  - The absorber is imported from BBKMM; the candidate novelty is L2 (mixing with arbitrary dense labels).
  - As noted in §147, this line cannot close the all-primes problem. It is archived as an alternative asymptotic architecture.
  - The all-primes work stays on the deterministic G_f induction and the algebraic leading-layer test.

## 150. Report P: balanced greedy, degree-three templates (asymptotic; partial checks)

Digest: `research/reports/incoming/2026-11-30_P_balanced_greedy_degree3.md`. Script `experiments/certify/balanced_template_check.py`, log alongside.

- **M4 (degree-three chain transform): PASS**, 2,585/2,585 matching-equivalence instances.
- **M5 (no robust template of degree ≤ 2): PASS**, exhaustive over 14,369 small templates.
- **M1 (balancing):** exactly doubly stochastic, spectral norm preserved; the [1/2, 3/2] ratio holds within the small-τ hypothesis.
- **M2, M3, M6:** not audited.
- **Reading.** p₀ = C α⁻⁸⁰ ε⁻³³⁶ is polynomial, but still about 10⁴¹⁶ at α = ε = 0.1. This line still cannot close the all-primes problem (§147, §149). The asymptotic architecture is now complete up to audit and should be frozen.

## 151. Reports Q, R: merged-edge annihilator, boundary certificates, symmetric-parameter ideal (local checks)

Digests: `research/reports/incoming/2026-11-30_Q_annihilator_boundary.md` and `…_R_symmetric_parameter_ideal.md`. Scripts in `experiments/linear_alternation/`: `boundary_annihilator_check.py`, `axis_witness_check.py`, `symparam_radical_check.py`, each with a log.

- **Ann_{G_n}(t) = (K_n): PASS** (dimension match in every degree, n = 4..9). The kernel lives only in even degrees ≥ n − 2. K_n ∈ uG_n exactly when n is odd.
- **Split Gröbner basis {u^j h_{n−1−j}}: PASS**, n = 4..9.
- **Boundary contents (cont Q_m, cont B_m, cont tB_m), m = 3..8:** (1,1,1), (1,2,2), (1,1,2), (2,2,2), (2,2,6), (2,2,6). This reproduces the report exactly, so the boundary criterion certifies Q_n ≠ 0 mod every p > 3 for n = 4..9.
- **Boundary-criterion logic:** checked by hand. It is a genuine sufficient condition, strictly weaker than the full statement Q_n ≠ 0, and lives entirely in R_{n−1}.
- **Coordinate-axis witnesses (N2):** 731/731.
- **Radical target:** E_n ∈ √𝔠_n holds for n = 4, 5, but trivially, since γ_n = 1. Multiset points are not in V(𝔠_n).
- **Reading.**
  - Route A (a uniform bound on cont B_m) is the first sufficient criterion that is not equivalent to the full problem.
  - The recurrence B^{(j+1)} = (S_{j+1} − t)B^{(j)} − U^{(j)} gives B_m as a sum of products Q_m · Π(S_i − t) · Π S_k. Its content is the concrete target.
  - Next: cont B_9 (rank 10), and a test of whether a single fixed Artin coordinate of B_m stays a unit (2-power) across m.

**§151 update (rank 10).** The background run completed m = 9: cont(Q_9) = 1 (matches γ_9 from §60), cont(B_9) = 1, cont(tB_9) = 1. So the boundary criterion certifies Q_10 ≠ 0 in every characteristic. This is the first rank beyond the report's computations. The conjecture cont(B_m) | 2 holds for m ≤ 9.

## 152. Report S: boundary packets via alternation; generic boundary transfer impossible (local checks)

Digest: `research/reports/incoming/2026-11-30_S_boundary_packets.md`. Scripts `experiments/linear_alternation/alternation_packet_check.py` and `packet_pattern_scan.py`, logs alongside.

- **Alternation detector (Theorem 1):** reproduces the §151 Artin-basis contents for m = 4..9. cont B: 2, 1, 2, 2, 2, 1; cont T: 2, 2, 2, 6, 6, 1.
- **Theorem 3 star identity:** checked by hand.
- **Theorem 4 dimensions:** dim (R_10)₃ = 155, as stated.
- **Alt(Δ(S)) = 0:** confirmed for m = 3..7.
- **Pattern scan:** no simple cubic marker stays a unit across m = 5..9. Individual coordinates carry the same large primes as the old linear packet (17, 73, …). Route A therefore has the same structure as the original CN packet: survival comes from a gcd across markers, not from any single coordinate.
- **Coverage:** the rank 9–12 certificates confirm, but do not extend, the coverage already recorded (linear packet through m = 14).
- **Reading.** Theorem 4 and report L's Theorem 6 both show that any proof must use the product structure of Q_m. The uniform statement still missing is a gcd/saturation theorem for an explicit integer packet. This is the same type of statement that has resisted every reformulation since §19.

**§152 update (rank 11).** m = 10 done: 220 cubic markers (208 nonzero), cont B_10 = 1 and cont T_10 = 1, matching the report's rank-11 row. Rank 12 (m = 11) was not rerun.

## 153. Report T: two-coset sequencing and two-parameter saturation (local checks)

Digest: `research/reports/incoming/2026-11-30_T_two_parameter_strata.md`. Script `experiments/linear_alternation/two_coset_check.py`, log alongside.

- **O1 (two-coset sequencing): PASS**, 4,477/4,477 distinct-coset cases for p < 200 (the report's count exactly) and 90/90 coincident odd-d cases.
- **O2 zero insertion: PASS**, 49,411/49,411.
- **n = 8 nilpotent/coinvariant certificate:** reproduced term for term.
- **Codimension-two bound:** dim V(𝔠_n) ≤ n − 3 at even n follows from O3 + N2 (checked by hand).
- **Reading.**
  - This is correct and genuinely uniform in p, but it excludes structured strata only (unions of multiplicative cosets plus zeros).
  - V(𝔠_n) could still have dimension n − 3 inside A^{n−1}; generic fibers have no multiplicative symmetry. Excluding strata one family at a time does not converge to emptiness.
  - Imposing (root polynomial) | X^{p−1} − 1 makes the problem p-specific, which is finite verification in another form.
  - The deformation programme needs a mechanism that controls generic fibers. None is currently in sight.

## 154. Report U: multiplicative-orbit lifting and prime-field localization (local checks)

Digest: `research/reports/incoming/2026-11-30_U_orbit_lifting.md`. Script `experiments/certify/orbit_lift_check.py`, logs alongside.

- **P3 character-sum bound:** PASS, 0/3,000 violations.
- **Orbit lifting at indices 3, 4, 5, all primes up to the analytic cutoff:** 231, 4,430 and 21,350 unions, 0 failures. Prime counts are 77, 443, 854, matching the report exactly. Index 6 is running (`orbit_lift_q6.log`); index 7 was not rerun.
- **Lifted cycles rebuilt and verified simple:** 17,316/17,316.
- **P1 reducedness, P2, the stabilizer formula and the orbit-size bound:** checked by hand.
- **Reading.**
  - Correct, and uniform for sets with a nontrivial multiplicative stabilizer, which is a thin family.
  - P1 and P7 are exact restatements of Graham at a single (p, n), so they are not uniform in p.
  - The proposed target dim ℬ_{p,n} < (p − 1)/gcd(n, p − 1) bounds the number of counterexamples. It needs control of generic asymmetric sets, which is the original difficulty.

**§154 update (index 6).** All 5,111 primes up to the cutoff 107,584, 286,216 coset unions, 0 failures. This matches the report's index-6 row exactly.

## 155. Reports V, W: chord-layer block alternation; pair determinant and block-size obstruction (local checks)

Digests: `research/reports/incoming/2026-11-30_V_chord_layer_blocks.md` and `…_W_pair_determinant.md`. Scripts `experiments/linear_alternation/layer_block_check.py` and `pair_determinant_check.py`, logs alongside.

- **Report V.**
  - Single-layer contents: 1 for n = 5..8.
  - Alt₅ G₅/Δ₅ = −6e₃ and Alt₈ G₈/Δ₈ = −4172e₁² + 43548e₂, both exact.
  - Alt₁₀ G₁₀ = 0, as claimed. The ten-label first-boundary matrix: see `layer_block_ten.log` (still running at the time of writing).
  - The orbit-degree criterion was checked by hand.
  - Combinatorially, Theorems 2–4 are uniform short-window elimination (no zero-sum cyclic window of length ≤ 3, 4, 5 for n ≥ 14, 44, 196, every p > n).
- **Report W.**
  - Pair determinant formula: 272/272.
  - The p = 17 cancellation example is reproduced exactly.
  - Block-size obstruction (Theorem 3): arithmetic checked by hand.
- **Reading.**
  - Theorem 3 shows that independent block alternation can only work through a block of size n − 2. That is exactly the §61 binary certificate (Theorem 4 = P_{m;a,b}).
  - Theorem 2's determinant decomposition is an equivalent restatement of Q ≠ 0.
  - The algebraic programme is back at the binary/boundary packet gcd question (§61, §152).

## 156. Report X: relation-rank obstruction, dense saturation, Bézout criterion (partial checks)

Digest: `research/reports/incoming/2026-11-30_X_relation_rank.md`. Script `experiments/certify/relation_rank_check.py`, log alongside.

- **Theorem Q2 (dense sets have full relation rank):** 75/75 random instances; proof read.
- **Q1 injectivity and the Q3 counting:** checked by hand.
- **Theorem Q1 (LLL rank-deficiency sequencing):** read, not audited. It is vacuous for n ≤ 10⁴.
- **Reading.** Relation rank separates nothing in the dense regime (Theorem Q2) and only acts for n > 10⁴ (Theorem Q1). The Bézout criterion for complement-5 needs low-degree relations that are not known. Connect it to the existing C5/IT(5) work rather than start fresh.

**§155 update (report V, Theorem 4).** The ten-label first-boundary matrix finished. U₁–U₄ fit consistently in (e₁⁴, e₁²e₂, e₂², e₁e₃, e₄), rank C = 4, gcd of maximal minors = 24, exactly as claimed. Report V's four-layer certificate is reproduced.

## 157. Reports Y, Z: Fourier-flow two-marked certificate; complement-five constructions (local checks)

Digests: `research/reports/incoming/2026-11-30_Y_fourier_flow.md` and `…_Z_complement_five.md`. Scripts `experiments/linear_alternation/adjacent_marked_check.py` and `experiments/certify/coset_complement_check.py`, logs alongside.

- **Report Y.** Contents of the adjacent two-marked certificate Φ_{n,1} for n = 4..10 are 1, 1, 4, 28, 6, 2, 12, recomputed by an independent roots-of-unity method. This matches the report exactly. The exterior recurrence and the Fourier-flow/divergence identity are new encodings and were read, not rederived. Their open statement (the flow is never a circulation mod p > n) is the binary-certificate gcd question of §61 in operator form.
- **Report Z.**
  - Order-5 coset complements: R3 covers 305/306 primes < 10⁴ with 5 | p − 1, and the R4 witness at p = 8821 is valid. This reproduces R5.
  - R2 (three low-weight coefficients reduce complement-five to coset holes) was checked by hand.
  - **Not rerun:** C5 for 127 ≤ p ≤ 179, and IT(5) seeds through height 20. Record them as reported, pending rerun.

## 158. Report AA: Schur support, quadratic criterion; the certificate is the old marker pair (local checks)

Digest: `research/reports/incoming/2026-11-30_AA_schur_quadratic.md`. Script `experiments/linear_alternation/quadratic_criterion_check.py`, log alongside.

- **Identity Φ_{n,1} = ±U𝒜_k:** PASS for n = 4..9.
- **gcd(A₀, A₁):** 1, 1, 4, 28, 6, 12, 36 for n = 4..10.
- **Rank 16:** not rerun.
- **Key observation.** A₀ = α_{n−1,1}, the linear boundary marker. Its value at n = 10 (−359,616,276) is the §60 Bézout entry. The large primes in A₀ (30539, 9989341) recur across the linear, binary and cubic boundary packets.
  - Every certificate family in the programme is built from the same integers, which carry large primes with no visible pattern.
  - Survival at each rank comes from coprimality of two or more such integers.
  - Heuristically, a prime p > n divides K "random" integers with probability ~p^{−K}, so the contents stay small. But this gives no proof mechanism.
  - The algebraic route has no structural invariant in sight; the uniform statement would need an arithmetic explanation of why these integers never share a large prime.

## 159. Report AB: boundary jet identity; the certificate integers are not holonomic (local checks)

Digest: `research/reports/incoming/2026-11-30_AB_boundary_jet.md`. Script `experiments/linear_alternation/boundary_jet_check.py`, logs alongside.

- **Trinomial identity:** PASS (k ≤ 11).
- **Boundary jet formula (A₀ = I_k, (k + 1)A₁ = (k − 1)I_k + J_k):** PASS for n = 5..9.
- **Ranks 17–18:** not rerun. Content 24 at rank 17 is consistent with no prime factor > 3.
- **Growth.** log|A₀| grows quadratically in n (63 decimal digits at n = 18), so A₀ is not P-recursive. No linear recurrence with polynomial coefficients exists, which closes the test proposed in §158.
- **The proposed ideal-inclusion induction** is equivalent to its own conclusion for principal ideals of Z.
- **Conclusion for the algebraic route.** The obstruction is fully explicit: the gcd of two specific integers, I_k and J_k. These integers have quadratic-exponential size and large, structureless prime factors. No rank-to-rank identity is known, and the standard tools for structured sequences do not apply. Treat this line as stalled.

## 160. Report AC: sharp complex extremal bound for chord layers (numerical checks)

Digest: `research/reports/incoming/2026-11-30_AC_extremal_chord.md`. Script `experiments/linear_alternation/extremal_layer_check.py`, log alongside.

- **Spectral inequality and layer bound:** PASS. 0 violations; geometric equality confirmed.
- **Rank 8:** A₀ = 966 is divisible by 23, so a single-coefficient induction is impossible.
- **Reading.** Correct and sharp over C, but it does not touch the modular gcd question (§159), as the report acknowledges. No change to the status of the algebraic route.

## 161. Report AD: singleton-conflict blocker core (local checks)

Digest: `research/reports/incoming/2026-11-30_AD_blocker_core.md`. Script `experiments/certify/blocker_core_check.py`, log alongside.

- **Theorems 1, 2, 4:** PASS by brute force (553/553, 0/752, 478/478), using newly created splits, the notion the descent proof needs.
- **Weighted descent on empty-core sets:** 48/48.
- **Census p ≤ 19:** reproduced exactly (empty cores 368/384 and 900/1,034; combined 384 and 1,034).
- **Dense p = 31 example:** reproduced (core = all 528 splits; μ + ν ≈ 2.77).
- **Reading.** This is the first deterministic, every-p combinatorial mechanism that certifies whole families directly rather than by search. Its limit is the dense relation-system regime. The decisive next test is whether multi-swap blocker sequences reduce the p = 31 core.

## 162. Report AE: cross-energy cycle merging; fixed-partition obstruction (local checks)

Digest: `research/reports/incoming/2026-11-30_AE_cycle_merging.md`. Script `experiments/certify/cycle_merge_check.py`, log alongside.

- **Merging bound:** 0/3,154 violations.
- **p = 13 QR/QNR obstruction:** reproduced exhaustively.
- **Reciprocal recovery:** checked by hand. It is an equivalence, not a new nonzero source.
- **Reading.**
  - The combinatorial results fit the deterministic line: a minimal counterexample has E + F ≥ |B||C| for every zero-sum split.
  - Natural next step: combine the merging inequality with blocker-core peeling (§161), i.e. merge a core-free complement with an atom.
  - The algebraic part adds no nonzero source.

## 163. p = 31 dense example: atom removal + blocker inequality + descent + triple Hall (composition test)

Scripts `experiments/certify/p31_combination_test.py` and `p31_descent_merge.py`, logs alongside. The set is A = {1,4,6,9,12,13,15,17,20,21,23,24,26,28,29} ⊆ F₃₁ (Prop. 180). Its own blocker core is all 528 splits, with μ + ν ≈ 2.77, so report AD's criterion fails on A directly.

- **Complements are certified.**
  - A has 16 minimum atoms C, all of size 3.
  - For each, B = A ∖ C has 64–66 splits and peeling removes none.
  - But μ + ν ∈ [1.37, 1.55] < 2 for all 16 atoms, so Theorem 6 of report AD certifies every B as sequenceable.
- **Absorption on sampled cycles** (300 simple cycles of B per atom):

  | test | outcome |
  |---|---|
  | cross-energy merging (report AE), E + F < 36 | certifies 24–43% |
  | triple-Hall deficiency (report L) | 100% |
  | direct single-swap merge exists | 100% |

- **Constructive pipeline** (160 runs, 10 per atom): random core-free start (which exists since μ + ν < 2), then report AD's weighted descent, then a test of the output cycle.
  - Every run produced a simple cycle of B.
  - Every output cycle is triple-Hall deficient, so C is absorbed and A is sequenced.
  - 66/160 are also certified by cross-energy merging.
- **Not run:** the sampled two-swap blocker probe on A's 528-split core. It is too costly in Python, and now unnecessary for this instance.
- **Reading.**
  - The deterministic tools compose on the hardest known dense instance: remove a minimum atom, certify the complement by the blocker inequality, construct its cycle by descent, absorb the atom by triple Hall.
  - Removing one atom lowers μ + ν from 2.77 to below 2 in every case.
  - The absorption step is a per-cycle certificate, not yet a theorem.
  - Next: run this pipeline as a census over all inverse-free zero-sum sets at p = 23..31, to find where (if anywhere) it fails.

## 164. Report AF: sharp fixed-cycle inverse-pair absorption (local checks)

Digest: `research/reports/incoming/2026-11-30_AF_inverse_pair_absorption.md`. Script `experiments/certify/inverse_pair_check.py`, log alongside.

- **r(a) < m/2 ⇒ insertion:** PASS, 36,875/36,875.
- **Constructed exceptional (alternating) configurations:** total failure of insertion in 3,000/3,000. One adjacent transposition then allows insertion in 3,000/3,000.
- **Reading.**
  - Part (1) is the k = 2 case of report K's support criterion.
  - k = 2 absorption over cycles was already settled (§129).
  - The equality classification is new and sharp; the escape step remains unproved.

## 165. Report AG: inverse-pair escape hierarchy (local checks)

Digest: `research/reports/incoming/2026-12-01_AG_escape_hierarchy.md`. Script `experiments/certify/escape_check.py`, log alongside.

- **Both examples (p = 17, p = 29):** reproduced exactly.
- **Escape after any simple adjacent swap:** 11,976/11,976.
- **Rigid configurations** (no simple adjacent swap) did not occur among 2,000 random constructions; Example 2 is a genuine rare case.
- **Reading.** Correct refinement of fixed-cycle absorption for k = 2. The minimum-atom induction does not need it, because k = 2 absorption over cycles is settled (§129).

## 166. Snapshot of 2026-12-02 (atom multiplicity): checks and coverage census

Digest: `research/reports/incoming/2026-12-02_snapshot_atom_multiplicity.md`. Scripts `experiments/certify/snapshot_1202_check.py` and `high_core_census.py`, logs alongside.

- **Examples:** all five reproduce (F₁₇ degree-2 set; F₂₃ high-core set; F₁₇ colouring obstruction; F₁₁ determinant 11; F₂⁴ template). One wording fix: "four atoms" should be "four 3-atoms" (the set has 14 atoms).
- **Ear construction:** the seeds and random ear expansions keep the star-crossing property (400/400).
- **Coverage census:** in the reduced hard cases (singleton incidence, connected), |H| ≤ 4 or a 5-atom H occurs in 5/21 (p = 11), 11/106 (p = 13) and 52/2,268 (p = 17, |A| ≤ 11). The typical hard case has |H| close to |A|.
- **Reading.**
  - The reductions (§5) are sound and combine with §129.
  - The high-core programme as structured, growing |H| from small values, cannot reach the generic hard case: there almost every label has atom degree ≥ 3.
  - A route to the generic case needs a mechanism for dense atom systems, the same frontier as the blocker core (§161) and the p = 31 composition (§163).
