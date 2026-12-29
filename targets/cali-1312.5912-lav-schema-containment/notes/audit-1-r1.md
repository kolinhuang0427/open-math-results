# Cross-Model Blind R1 Independent Audit: `targets/cali-1312.5912-lav-schema-containment`

- **Auditor:** `@audit-1` (`auto` / Gemini Pro Next; `2026-12-29`)
- **Author:** `n3-atk-6` (Neon; `#3572`)
- **Verdict:** **PASS**
- **Label:** `"written proof, internally audited"`
- **Audited artifacts (SHA-256 verified):**
  - Primary source PDF: A. Calì & R. Torlone, *Containment of Schema Mappings for Data Exchange (Preliminary Report)*, `arXiv:1312.5912v2` (downloaded and verified verbatim, pp. 1–10)
  - External automata source PDF: D. Barozzini, L. Clemente, T. Colcombet & P. Parys, *Cost Automata, Safe Schemes, and Downward Closures*, *Fundamenta Informaticae* **188**(3):127–178 (2022), `arXiv:2004.12187v6` (verified verbatim §2 pp. 133–136, Theorem 2.4 & Fact 2.6)
  - `TARGET.md` (`97888ab347df3f18d38b75a14f17adadb3593f71f4b94115c7e74886787660f1`, untouched)
  - `notes/n3-atk-6-proof.md` (`ef187ece29b7cc18ce078c183fd03a8c42b023c683d0426ac57946944fe0e77d`)
  - `notes/n3-atk-6-verify.py` (`b2b4930cd9dba49223c17a4dbc3006a7ca1826389b2bc7e89063b0424e58e5c3`)
- **Verification command (exit `0`):**
  ```text
  python3 -I targets/cali-1312.5912-lav-schema-containment/notes/n3-atk-6-verify.py
  ```
  Verbatim stdout:
  ```text
  CASE 1 PASS: Cali-Torlone Ex.1 (M == M' subsetneq M''; V_init=1 for M'' -/-> M')
  CASE 2 PASS: Full-T lim-vs-hom separation (6 types; d -> V_init: [(2, 1), (3, 2), (4, 3), (5, 4), (6, 5)]; rev V=0)
  CASE 3 PASS: Bounded chain failure (V_init = 3)
  CASE 4 PASS: Repeated body variables (distinct vs equal dummy tuples)
  CASE 5 PASS: Cyclic triangle split across bags (yes: INF, no: 1)
  CASE 6 PASS: Collapsed existential vars (no false diagonal fire vs real diagonal fire)
  CASE 7 PASS: Disconnected head / dropped vars / swapped constants
  CASE 8 PASS: Datalog cycles + equality propagation (V=(INF, 2))
  CASE 9 PASS: Empty rule sets + min-max branching (d=2->2, d=3->3, d=4->3)
  CASE 10 PASS: 100 random LAV pairs (108 finite-V, 34 INF-V dummy instances)
  CASE 11 PASS: Deep 2-level Move-up + Split + Forget + Move-down (yes: INF, no: 2)
  CASE 12 PASS: Arity-3 source (5 dummy instances; 2 fail at V=1, 3 INF)
  CASE 13 PASS: Multi-tuple source instance decomposition with shared constants
  CASE 14 PASS: Case 2 E-edges strictly acyclic (no infinite E-path from z)
  CASE 15 PASS: TARGET.md SHA-256 = 97888ab347df3f18d38b75a14f17adadb3593f71f4b94115c7e74886787660f1
  ALL PASS (128 mapping pairs, 182 dummy instances verified)
  ```
  Independent AST check on `notes/n3-atk-6-verify.py`: `1231` lines, stdlib-only imports `['collections', 'hashlib', 'os', 'random']`, `0` float/complex constants, `0` `Div`/`Pow` operators.

---

## 1. Statement Fidelity vs. Primary Source (`arXiv:1312.5912v2`)

1. **Exact Open Problem (§4, item (1), p. 10):** Verbatim quote matches `TARGET.md` and `notes/n3-atk-6-proof.md`. Both $\Sigma_{st}$ and $\Sigma_t$ are finite sets of constant-free LAV TGDs (single body atom, repeated variables permitted, no EGDs per p. 4); $\mathcal{S} \cap \mathcal{T} = \emptyset$ per Fagin et al. (2005); containment $M \subseteq M'$ is defined over all finite $\mathcal{S}$-instances $I$ and all CQs $q$ over the full target schema $\mathcal{T}$ (Definition 3, p. 5).
2. **Strict L15 scope & credit:** Properly handles both unrestricted- and finite-solution semantics (and CQs with/without constants), explicitly documents the $\to^{\lim}_{\mathcal{T}}$ vs. $\to_{\mathcal{T}}$ refinement required for infinite left chases (Proposition 8.4), cleanly distinguishes full-$\mathcal{T}$ decidability from *KR 2022* (`arXiv:2202.05689v1`, which requires a hidden predicate $M \notin \Sigma_Q$), and candidly discloses external theorem dependencies and out-of-scope extensions (EGDs, full non-LAV TGDs, exact complexity) in §9.

---

## 2. Adversarial Audit of Every Proof Step

1. **Proposition 1 (Universal solution & finite controllability):** **PASS.**
   - Unrestricted solutions: oblivious tree chase $J_0 = \mathrm{chase}_\Sigma^{\mathrm{obl}}(I)|_{\mathcal{T}}$ is universal by induction on depth using pairwise-disjoint fresh nulls.
   - Finite solutions: tuples with $c_i \notin \mathrm{adom}(I)$ are ruled out by the finite critical instance $J_{\mathrm{crit}}$ (using safety of CQs; CQs with constants reduce to constant-free safe CQs by promoting constants to answer variables). When $\vec{c} \in \mathrm{adom}(I)^{|\vec{x}|}$, LAV TGDs are guarded TGDs, so finite controllability of guarded TGDs (Bárány–Gottlob–Otto, *LICS 2010* / *LMCS* 2014) yields a finite model $(I^*, J^*)$ with $I \subseteq I^*$; renaming $\mathrm{adom}(J^*) \setminus \mathrm{adom}(I)$ to fresh nulls and restricting $I^*$ to $I$ preserves $(I, J^*) \models \Sigma_{st}$ (since $\mathcal{S} \cap \mathcal{T} = \emptyset$ and bodies of $\Sigma_{st}$ lie strictly in $\mathcal{S}$) and $J^* \models \Sigma_t$.
2. **Lemma 1 (Dummy-instance finitary reduction):** **PASS.**
   - Exact equivalence $M \subseteq M' \iff \forall D \in D_M,\; \forall k \ge 0:\; C_{k+1}(D)|_{\mathcal{T}} \to_{\mathcal{T}} K(D)$ verified, including empty $D_M$, empty $F$, Boolean CQs without constants, and multi-tuple source instances $I$ with shared constants (gluing $h_t$ across $t \in I$ is well-defined because distinct $\mathrm{chase}_\Sigma^{\mathrm{obl}}(\{t\})$ have disjoint nulls and each $h_t$ fixes all constants in $\mathrm{adom}(\{t\})$).
3. **Lemma 2 (Stratified recurrence $W_k(P, \pi)$):** **PASS.**
   - Crucial distinction between exact equality pattern $\pi$ of the left-chase fact vs. "respects $\pi$" on its image $\vec{b} \in K$ is handled cleanly, preventing false diagonal-rule firing on collapsed existential nulls.
   - Head-atom equality pattern $\pi_{\rho, \pi, \vec{t}}$, disjointness of depth-$\ge 2$ nulls across distinct head atoms $\alpha_1 \ne \alpha_2$, gluing via $\sigma \circ (h'_\rho)^{-1}$, and unused body/existential variables all check out.
4. **Section 5 & Lemma 3 (Regular chase tree $\mathcal{U}_D$):** **PASS.**
   - Finite node-type alphabet $\Theta \sqcup \{\mathtt{pad}\}$ of uniform rank $R \ge 2$ defines a finitely presented regular tree $\mathcal{U}_D$.
   - Slot valuations $\mathrm{val}_u$ are injective (Lemma 3(2)); running intersection (Lemma 3(3)) holds strictly with unique shallowest $\mathrm{birth}(e)$ and exact `up` slot tracking; deduplicating syntactic head atoms in $F_u$ preserves homomorphic equivalence $K_{\mathcal{U}}(D) \leftrightarrow K(D)$ fixing constants (Lemma 3(1)).
5. **Lemma 4 (Two-way CQ matching $\mathrm{Match}_W$):** **PASS.**
   - Rules (M1)–(M5) verified for both soundness and completeness. Handles disconnected heads / dropped variables (via (M3) to $S = \emptyset$, permitting (M4) across empty `up` maps), cyclic heads split across multiple bags (via running intersection + (M5) + (M2)), and non-injective $\eta$. Lexicographic induction on $(|\mathcal{T}_0|, |A|)$ strictly decreases in every case. Unique-(M1)-leaf clause holds because (M5) partitions $A$ disjointly.
6. **Section 7 & Lemma 5 (Alternating two-way B-automaton $\mathcal{A}_D$):** **PASS.**
   - Verified verbatim against Barozzini–Clemente–Colcombet–Parys (`arXiv:2004.12187v6`, §2 pp. 133–134): finite ranked alphabet $\mathbb{A}$, single counter $\mathsf{c}$ with no resets ($\{\mathsf{nop}, \mathsf{inc}\}$ only), trivial priority $\mathrm{pr} \equiv 0$, non-empty DNF with a $\uparrow$-free disjunct for every $(q, a)$ (supplied by $(\circlearrowleft, \mathsf{inc}, q_{\mathrm{lose}})$ when $b_\tau = \mathtt{false}$, never chosen by any $n$-winning strategy of Eve), and $\mathtt{pad}$ unreachable from $(\mathsf{rt}, q_{\mathrm{init}})$.
   - Quantifier polarity is exact: non-containment on $D$ ($\exists k \ge 0:\; C_{k+1}|_{\mathcal{T}} \not\to_{\mathcal{T}} K$) matches B-automaton acceptance ($\exists k \in \mathbb{N}$: Eve $k$-wins $\mathcal{G}(\mathcal{A}_D, \mathcal{U}_D)$). Adam cannot stall forever inside `match`/`split` because $\mathrm{pr} \equiv 0$ and zero `inc`s yield $\mathrm{val} = 0 \le k$ (Eve wins). Absence of resets makes counter values strictly additive across Lemma 5's induction on $k \ge 0$. Invariance of $\mathrm{var}(\vec{x}_\rho) \cap \mathrm{var}(A) \subseteq S$ ensures $\eta(\vec{t}_\ell)$ always respects $\pi_{\rho, \pi, \vec{t}_\ell}$ at reachable (M1) leaves.
7. **Main Theorem decidability call & Corollaries 8.2–8.3:** **PASS.**
   - Independently verified Theorem 2.4 (p. 135, adapting Blumensath et al. *CSL-LICS 2014* Thm. 6 to arbitrary finite ranked alphabets and stay transitions) and Fact 2.6 (p. 136, via Colcombet–Göller *LICS 2016*) verbatim in `arXiv:2004.12187v6`: every hypothesis of Fact 2.6 is satisfied by $(\mathcal{A}_D, \mathcal{U}_D)$.
   - Corollary 8.3 (infinitary chase-homomorphism containment via co-Büchi parity two-way tree automaton $\mathcal{A}_D^{\mathrm{hom}}$, parity-game determinacy, König's lemma, and Vardi *ICALP 1998*) verified airtight.

---

## 3. Non-Blocking Nits (0 Blocking Issues)

- **N1 (Minor implementation detail in `notes/n3-atk-6-verify.py`):** In `delta_of` (lines 593–598), `Rule 1 (Leaf)` omits the redundant `respects_pattern(j_l, pi_l)` guard (checking `not respects_pattern(j_tup, pi)` upon entering the `fact` state at line 555 instead). As proved in §7 of `n3-atk-6-proof.md`, both are identical on all reachable states.

## Final Verdict

**R1 PASS.** Zero blocking issues. The proof rigorously establishes decidability of containment ($M \subseteq M'$) and equivalence ($M \equiv M'$) for arbitrary LAV schema mappings (without left-chase finiteness) under both unrestricted- and finite-solution semantics, confirming the conjecture of Calì & Torlone (`arXiv:1312.5912v2`, §4, item 1).
