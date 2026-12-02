# Incoming research snapshot (2026-12-02): atom-multiplicity constructions, reductions, gaps

Status: received. The document was evaluated on its own; the files it cites are not in this repository. Concrete examples were checked locally (see below). Several results are proof candidates; not a proof of the conjecture.

## Claims (summary)
- **§3.** Same-size reduction from arbitrary sets to zero-sum sets (standard; also in the report K audit).
- **§4.** Boolean-determinant cutoff: for p > H_n = (n+1)^{(n+1)/2}/2^n, two-sided orderings exist (via Kravitz's integer theorem); root-fixed variant p > H_{n−1}.
- **§5.1.** Singleton-incidence induction: a minimum counterexample can be assumed to have only singleton zero-sum incidence classes.
- **§5.2.** Connected atom hypergraph, via component interleaving (cf. public note [9]).
- **§6.** Atom-intersection components are 2-connected or single atoms. If every element lies in ≤ 2 atoms, the atom graph is bipartite. Ear-decomposition orders with connected star-crossing graphs give a simple cycle (candidate theorem).
- **§7.**
  - Every high label lies in a high-only atom; Σ (d(x) − 2)x = 0.
  - Either H = ∅ or |H| ≥ 4.
  - Candidate constructions for |H| = 4 (one 4-atom, or two inverse pairs) and for |H| = 5 when H is itself an atom.
- **§8.**
  - Separator contraction.
  - First-moment Λ(A) < 1.
  - Three-colour and anchored-block methods, with limits.
  - The three-atom template fails in F₂⁴.
- **§9.** The Costa et al. small-set preprint's "rational row span ⇒ zero" step fails in torsion groups. Example: ten zero-sum relations on labels 1..10 in F₁₁ with Boolean determinant 11.

## Local checks (`experiments/certify/snapshot_1202_check.py`, `high_core_census.py`, logs)
- **{1,2,3,14,15,16} ⊂ F₁₇:** atoms {1,16}, {2,15}, {3,14}, {1,2,14}, {3,15,16}; every element has degree 2. Confirmed.
- **F₂₃ set {1,2,3,6,9,14,18,19,20}:** zero-sum; only 9 has degree 2; the high labels sum to 14 mod 23; the degree identity holds. Confirmed.
- **F₁₇ set {1,2,3,4,8,10,11,12}:** no 3-colouring makes every atom rainbow, already true for the four triples alone; the stated cycle is simple. Confirmed.
  - **Correction:** the set has 14 atoms, not "four". The four listed are its 3-element atoms.
- **F₁₁ relations:** all ten are zero-sum mod 11, and the Boolean determinant is exactly 11. Confirmed. This matches the repo's own caution about Costa et al. (§85).
- **F₂⁴ template:** the three blocks are atoms; no template ordering works in any block order or choice of first elements; the union has a simple cycle. Confirmed.
- **§6 seeds:**
  - The even-cycle seeds for 2k = 6..16 and the K_{2,3} seed have no proper interval equal to a union of one side's stars.
  - Random 2-connected bipartite graphs grown from a cycle seed by 1–3 open ears inserted alternately around an anchor edge keep the property: 400/400.
- **§5.1 induction and the §6 bipartite argument:** checked by hand.

## Coverage census
Reduced hard cases = zero-sum, singleton incidence, connected atom hypergraph; each set counted once, not quotiented by dilation.

| p | sizes | hard cases | covered (\|H\| ≤ 4 or H a 5-atom) | typical uncovered \|H\| |
|---|---|---|---|---|
| 11 | ≤ 10 | 21 | 5 | 7–10 |
| 13 | ≤ 12 | 106 | 11 | 6–12 |
| 17 | ≤ 11 | 2,268 | 52 (2.3%) | 6–11 (8–9 most common) |

In the hard cases nearly every element lies in ≥ 3 atoms. The high-core size is close to |A|, so small-|H| results cover a vanishing share.

## Assessment notes
- **§4 is superseded at small n.** The repo's coinvariant certificates give every-prime coverage per size with no cutoff: linear packet through |A| ≤ 15; chord certificates reported through rank 19.
- **§5.1 and §5.2 are sound reductions.** They combine with §129: a counterexample has a ≥ 3-part zero-sum partition and |A| ≥ 3k.
- **§6 is a clean candidate theorem.** Its hypothesis (≤ 2 atoms per element) is rare in the hard cases.
