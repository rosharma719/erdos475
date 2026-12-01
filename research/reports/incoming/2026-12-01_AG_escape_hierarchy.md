# Incoming report AG (2026-12-01): escape from the exceptional inverse-pair configuration

Status: received. Checked locally (see below). Not a proof.

## Claims
- **Theorem (strengthened escape).** In the exceptional alternating configuration (report AF), any simplicity-preserving adjacent transposition makes inverse-pair insertion possible. This replaces AF's escape condition.
- **Example 1** (p = 17, a = 1, U = (8,15,0,12,4,1,11,9,14,5)). AF's condition fails at every swap, yet the theorem applies. Explicit ordering: (1,8,16,3,2,7,12,9,14,10,15,5).
- **Example 2** (p = 29, a = 1, U = (3,20,23,1,19,24,6,27,11,17,26,7,0,4,16,12)). Alternating, and no simplicity-preserving adjacent swap exists.
  - Simultaneous disjoint swaps ⇔ unions of directed cycles of the replacement functional graph f. Here the only cycle contains adjacent indices, so that mechanism fails too.
  - Reversing the first three labels rescues it: (28,7,1,3,17,18,5,11,21,13,6,9,10,22,4,12,25,20).
- **Hierarchy.**
  - Direct insertion below overlap: proved.
  - Escape after any simple adjacent swap: proved.
  - Existence of a simple adjacent swap: false.
  - Existence of a simple simultaneous disjoint swap: false.
  - Escape by general block reversals: open.

## Local checks (`experiments/certify/escape_check.py`, `.log`)
- **Example 1:** reproduced. Labels, alternation, the replacement vector W and the final ordering's simplicity all match.
- **Example 2:** reproduced. Labels, alternation, the failing wrap, 0 simplicity-preserving adjacent swaps, and the reversal ordering's simplicity all match.
- **Theorem:** in 2,000 constructed exceptional configurations (p ≤ 53, m ≤ 16), wrap insertion succeeded after each simplicity-preserving adjacent swap: 11,976/11,976.
- **Rigid configurations:** none of the 2,000 random constructed configurations lacked a simple adjacent swap. Rigidity (Example 2) is rare.

## Assessment notes
- Absorbing an inverse pair into *some* cycle is already settled (§129, Theorem 123). This fixed-cycle hierarchy is not needed for the minimum-atom induction at k = 2.
- Its value is as a model for fixed-cycle repair at k ≥ 3.
