# Incoming report D (2026-11-30): §141 Expected-energy absorption — exact formula and conditioning-free theorems

Digest (theorem numbering as in the report).

- **Theorem 164 (exact conditioned expected energy).** q_L(t) = Σ_{j=1}^{n−1} #{S ⊂ L, |S| = j, ΣS = t}/C(n,j); q_L^s for simple circular orders. E E(X,V)/(km) = Σ_{t≠0} q_C(t) q_B^s(t). Target: < 1/2 (old threshold).
- **Theorem 165 (cut-averaged absorption).** ABS (arbitrary internal cut) succeeds if E(X,V) < (k−1)m. Proof: E = Σ_j E_j, Σ_{x,y} N(x,y,j) = E + E_j, sum over cuts = kE. Corollary 165.1: Pr(success) ≥ 1 − E/((k−1)m). Corollary 165.2: E + min_j E_j < km suffices; original last-cut pattern succeeds if E + Σ_{c∈C} D_V(c) < km; for k ≥ 3 (no inverse pair in C) this gives E < 2km/3.
- **Theorem 166.** Mixed relations 𝒵_mix = {Z ⊆ A zero-sum, ∅ ≠ Z∩C ⊊ C}; M(C,B) = Σ_Z 1/(C(k,i(Z)) C(m,j(Z))) = Σ_{t≠0} q_C(t) q_B(t). Bayes: conditioned expectation = (1/s_B) Σ_Z s_B(Z∩B)/(…) ≤ M(C,B)/s_B. s_B ≥ 1 − (m/2) q_B(0).
- **Theorem 167.** Rearrangeable if M(C,B) < (1 − 1/k)(1 − (m/2) q_B(0)); cut-specific M + M_{k−1} < 1 − (m/2)q_B(0).
- **Counterexample to the old energy target, p = 29:** C = {1,7,21}, B = {2,4,6,11,16,17,19,20,24,26}; 362,880 circular orders, 135,760 simple; conditioned normalized energy 102049/169700 ≈ 0.601349 > 1/2 but < 2/3; success probability ≥ 33253/339400 > 0.0979; cycles certified 21,974 (old) vs 86,112 (new).
- **Theorem 168 (mixed-trace absorption).** 𝒯_C = {∅ ≠ U ⊊ C : ΣU ∈ Σ(B)}, L_C = Σ_{U∈𝒯_C} 1/C(k,|U|). If L_C < 1, original ABS holds; a random C-order works for every edge of every simple σ with probability ≥ 1 − L_C. Corollary 168.1: two inseparable labels in C (every zero-sum subset of A contains both or neither) ⇒ absorption into every simple complement ordering.
- **Theorem 169.** If 𝒯_C meets every maximal chain and L_C = 1 then k even and 𝒯_C = all (k/2)-subsets. Minimal counterexamples have L_C ≥ 1; odd k ⇒ L_C > 1.
- **Theorem 170 (missing multiples).** If jt ∉ Σ(B) then D_V(t) ≤ m − ⌈m/j⌉; bound (170.1) on E_C E/(km).
- **Theorem 171.** Families of cardinality k + q(k+1)² (arrays of side k+1, one mixed relation over J with |J| = 1 (k = 3) or 2 (k ≥ 4)): unique minimum atom, connected atom graph, singleton membership classes, E_s E/(km) ≤ 4/9 (k = 3) or 4/(3C(k,2)) (k ≥ 4). Simple complement via three diagonal transversals.
- **Theorem 172.** Signed renewal: for B = ⊔{4i+1, 4i+4, −(4i+2), −(4i+3)}, some t ≠ 0 has q_B(t) ≥ 1/(10√m); no universal O(1/m) renewal bound for signed sets.
- Data (normalized energy unconditioned / conditioned): p=23 (k=3,m=7) 0.3810/0.4303; p=29 (3,10) 0.5696/0.6013; p=31 (3,8) 0.4524/0.4622; p=59 (3,8) 0.3929/0.4078; p=1009 (3,9) 0.0265/0.0335. p=23 example C = {1,3,19}, B = {2,7,8,10,11,14,17}: q_B(0) = 4/35, M = 8/21, M_2 = 4/21, M + M_2 = 4/7 < 3/5 ⇒ Theorem 167 certifies.
- (173.1): normalized expected energy = (k−1)(m−1)/(p−1) + Σ_{t≠0} u_C(t) u_B(t) (arithmetic correlation). Next target: some minimum atom with Σ_{U∈𝒯_C} q_B^s(ΣU)/C(k,|U|) < 1 − 1/k.
