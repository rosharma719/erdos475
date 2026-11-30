# Incoming report J (2026-11-30): the subcritical anchor-conflict lemma is false; unrestricted repair

Status: received; partly checked locally (see "Local checks"). Not a proof of Graham's conjecture.

## Setting
Cyclic ordering a_1..a_n of a zero-sum set A ⊂ Z_p^*, vertices v_i = a_1+…+a_i (v_n = 0).
Swapping a_i, a_{i+1} replaces v_i by w_i = v_{i-1}+v_{i+1}−v_i and changes no other vertex.

## Claims
1. **Theorem 1 (double-loop obstruction).** Suppose v_i = v_h, w_i = v_j and w_h = v_ℓ. Under the old anchored rule (an occupied alternative forces an anchor), both i and h are forced to stay, which is impossible. The expected count is Θ(n^4/p^3) = Θ(c^4 p) at n = cp.
   - The proof uses a Fourier pair-orientation mixing lemma, (0.9)^L, with L ≈ 100 log p, plus a second moment.
   - Result: Pr(clean anchored repair) = O_c(log p / p) for the uniformly random zero-sum set and ordering, also after short-interval conditioning (cost ≤ e^4).
   - **The subcritical anchor-conflict lemma (memo after report I) is false at every fixed density c > 0.**
2. **Theorem 2 (unrestricted repair is 2-SAT).** Let x_i = 1 mean "replace v_i by w_i". Clauses:
   - ¬(chosen values equal) for every pair of distinct positions, in all four value combinations (v/v, v/w, w/v, w/w);
   - ¬x_i ∨ ¬x_{i+1} for cyclically adjacent positions.

   A simple ordering is reachable by one round of disjoint adjacent transpositions iff the formula is satisfiable. This holds for collision classes of any size, and an occupied alternative w_i = v_j becomes the implication x_i ⇒ x_j instead of an obstruction.
3. **Theorem 3 (global Hall).** Take the candidate multigraph G on Z_p with one edge e_i = {v_i, w_i} per position (no loops). Ignoring adjacency, a collision-free choice exists iff every component has |E| ≤ |V|, i.e. G is a pseudoforest.
4. **Theorem 4 (two-level pseudoforest repair).** Suppose every *active* component of G (one containing a collision) is a tree. Let J be the multigraph on active components with one edge per adjacent pair of positions in active components. If J is a pseudoforest, a simultaneous repair exists.
5. **Theorem 5 (candidate-endpoint rank).** For |I| = s < n/2, rank{v_i, w_i : i ∈ I} ≥ 2s − a(I), where a(I) is the number of cyclically adjacent pairs in I.
6. **Theorem 6 (bounded-core exclusion).** Random-set ensemble, n = cp: a complex (|E| > |V|) connected subgraph of G with ≤ K edges occurs with probability O_{K,c}(1/p). The rank loss from adjacency is offset by the n^{s−a} placement count.
7. **Theorem 7 (separated-core subcriticality).** For n < p/3, complex cores with pairwise nonadjacent positions and < n/2 edges occur with probability O_c(1/p).
8. **Experiments (report's own).** Unrestricted repair succeeds:
   - p=1009: 500/500 at 9.9%, 498 at 19.8%, 379 at 29.7%, 23 at 39.6%, 0 at 49.6%.
   - p=10007: 100/100 at 20%, 16/100 at 30%.

   Hall allocation alone succeeds ≈ 499/500 up to 39.6%. The empirical critical density for one-round repair is ≈ 0.25–0.35, and adjacency compatibility, not vertex shortage, is the binding constraint there.
9. **Open problems named in the report:**
   - (A) large complex cores that contain adjacent positions;
   - (B) the 2-SAT implication graph, i.e. contradictory implication bicycles;
   - (C) the transfer from random sets to fixed A.

## Local checks (`experiments/certify/unrestricted_repair_check.py`, `.log`)
- **Theorem 2:** the 2-SAT formulation agrees with brute force over all independent swap sets on 1120/1120 random instances (p ∈ {11, 13, 17, 19}, 4 ≤ n ≤ 11).
- **Theorem 5:** exhaustive for n ≤ 12 and all I with |I| < n/2. The bound holds in the translation-free frame, and its difference form (2s − a − 1) holds in the pinned frame. The only failures put the constant root vertex v_n = 0 in I, which is a framing artifact, not a counterexample.
- **Theorem 4 typo:** to force the *original* endpoint v_i of e_i, root the tree at w_i, not v_i. With root-farther assignment, edge e_i receives the endpoint farther from the root. This is harmless.
- Random-ensemble reproduction: see the log.
