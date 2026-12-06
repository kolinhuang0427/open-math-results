# Adversarial Audit Report (Pass 3 — Final): `corradini-1108.4466-pafas-read-expressiveness`

- **Auditor:** `audit-34` (strictly blind Pro adversarial audit; `CHARTER.md` Gate 2/3)
- **Date (UTC):** `2026-12-06`
- **Audited Files:** `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, prior `AUDIT.md` passes, and primary source `tools/.arxiv_cache/eprint/1108.4466/CorradiniExpress2011.tex` (`arXiv:1108.4466v1` / *EXPRESS 2011*, EPTCS 64:31–43). No files in `notes/` or author commentary were inspected.
- **Verdict:** **PASS** *(All Pass-1 and Pass-2 findings are genuinely and rigorously resolved. The complete proof of equal expressiveness of `PAFAS_r` and proper `PAFAS_s` up to timed bisimilarity $\sim$ in `PROOF.md` and the exact pure-stdlib zero-float/zero-`ast.Div` verifier `verify.py` withstood full adversarial scrutiny, verbatim primary-source verification, and 275+ independent adversarial stress tests with zero blocking issues; 2 minor non-blocking cosmetic errata are logged below.)*

---

## 1. Executive Summary

The candidate settles the 2011 open expressiveness question of Corradini, Di Berardini, and Vogler (`arXiv:1108.4466v1` / *EXPRESS 2011*, EPTCS 64, Abstract ll. 170–173, §1 l. 277, §5 ll. 934–936 & 1070–1139, §6 ll. 1154–1158) in the negative: **`PAFAS_r` and the proper fragment of `PAFAS_s` have the exact same expressiveness up to timed bisimilarity $\sim$.**

Every closed initial process $P \in \PG_1$ (and more generally every closed reachable process $Q \in \PG_{\mathrm{reach}}$, plus dummy urgent recursions via Law L7) constructively compiles to a closed Read Normal Form process $N \in \NF \cap \PG_{\mathrm{reach}}$ ($N \in \NF \cap \PG_1$ if $P \in \PG_1$) with $Q \sim N$ in full `PAFAS_r` timed bisimilarity and $Q \sim_s \denotes{N}$ for the proper `PAFAS_s` process $\denotes{N} \in \SG$ ($\SG_1$ if $P \in \PG_1$) by Theorem 5.1 of `arXiv:1108.4466v1`.

---

## 2. Pass-1 & Pass-2 Defect Resolution Matrix

Every defect raised in Pass 1 (`audit-28`) and Pass 2 (`audit-34`) has been independently verified as completely fixed:

| Defect | Origin | Pass-3 Verification Status |
|---|---|---|
| Descending sequential Bekič elimination (`PROOF.md` ll. 77–81, 100–109; `verify.py` ll. 714–724, 1149–1160) | Pass 1 (Critical) | **RESOLVED.** Both `PROOF.md` and `verify.py` use descending sequential substitution $E_i\{U_m/X_m\}\cdots\{U_{i+1}/X_{i+1}\}$ (`range(m - 1, i, -1)`), with verified parametric backward induction (l. 107 syntactic identity checked exact) and explicit closedness/free-variable assertions passing `P_min`, `Boss18`, `Cycle4_Rec`, and 150 random 3-rec shadowing torture tests. |
| Bijective finite-involution $\Psi$ & infinite-support general relabellings $\Phi$ (`PROOF.md` ll. 16, 54, 185–189, 272, 280–289) | Pass 1 (Moderate) | **RESOLVED.** $ib(\Psi \circ \Phi) \subseteq ib(\Psi) \cup \Psi(ib(\Phi))$ and finite-modification closure hold unconditionally; `split_top` Case 6 (`H_0`, `H_1`) has zero contradiction even for constant-$g$ or hide-all ($\Phi_\B$) relabellings (verified on true infinite-support `GenPhi` tests). |
| Open-term syntactic sort $\synsort{\cdot}_{\mathcal{E}}$, action universe $\mathrm{Act}_{\mathcal{E}}(\cdot)$, and external/semantic sort $\mathrm{Ext}_{\mathcal{E}}(\cdot)$ (`PROOF.md` ll. 83–92) | Pass 1 & Pass 2 (Critical) | **RESOLVED.** $\synsort{T}_{\mathcal{E}}$, $\mathrm{Syncs}(T)$, $\mathrm{Act}_{\mathcal{E}}(T) = \synsort{T}_{\mathcal{E}} \cup \mathrm{Syncs}(T)$, and $\mathrm{Ext}(P) / \mathrm{Ext}_{\mathcal{E}}(T)$ are cleanly separated, with $\sim$-invariance and $\mathrm{Ext}_{\mathcal{E}}(T[\Phi]) \subseteq \Phi(\mathrm{Ext}_{\mathcal{E}}(T)) \cap \B$ rigorously proved. |
| Finding 1(a)–(d): Literally false syntactic-sort claims/hypotheses in Lemmas 2, 3, 4 (`PROOF.md` ll. 148–156, 206–216, 241–259, 275–296) | Pass 2 (Critical) | **RESOLVED.** Lemma 2 (l. 148) and Lemma 4 (ll. 275, 296) state $\mathrm{Ext}_{\mathcal{E}}$ equality via $\sim$-invariance and finiteness of $\mathrm{Act}_{\mathcal{E}}$. Lemma 3 (l. 208) requires $(\mathrm{Ext}_{\mathcal{E}}(Q) \cup B_{\mathrm{un}}) \cap (\mathrm{Ext}_{\mathcal{E}}(R_1 \|_A R_2) \cup A) = \emptyset$ (excluding both the untrimmed-$A$ counterexample $Q = a.a.\Nil, R = \Nil \|_{\{a\}} \Nil$ and the dead-$B_{\mathrm{un}}$ counterexample $Q = a.\Nil \|_{\{a\}} \Nil, R = a.\Nil \|_{\{a\}} a.\Nil$). Lemma 3 Part 1 (ll. 210, 216) accurately states $\mathrm{Ext}(T) \subseteq E$ (blocked $S_T$ actions refused) and proves $B_{\mathrm{un}} \setminus B_{\mathrm{un}}^{\mathrm{hid}} \subseteq \mathrm{Act}_{\mathcal{E}}(Q)$. Phase 2 (ll. 250–257) proves the 3-way parallel equivalence across all 5 disjoint regions of $\B$. Lemma 4 Case 4 (ll. 281–294) uses $S_Q := \mathrm{Act}_{\mathcal{E}}(Q)$, $S_R := \mathrm{Act}_{\mathcal{E}}(R)$, outer non-bijective relabelling $\Theta(\Psi(a)) = a$ on $F$ and $\Theta(x) = x$ outside $F$ (also fixing the old `[\Psi^{-1}] = [\Psi]` collision on $S_Q \cap S_R$), and proves the 4-line structural induction $B_{\mathrm{un}}(\mathrm{push\_bij}(P, \Psi)) \setminus B_{\mathrm{un}}^{\mathrm{hid}} \subseteq F$ discharging Lemma 3's hypothesis completely. |
| Finding 2: Lemma 1.1 Part (b) transitivity/height-induction inversion & urgent-in-`Pref`/`Rec` grammar violation (`PROOF.md` ll. 111–135) | Pass 2 (Moderate) | **RESOLVED.** Single-step symmetric context-closure generator $\mathcal{S}'$ restricts variable positions inside `Pref`/`Rec` to $\mathcal{S}_0^{\mathrm{lazy}} \cup (\mathcal{S}_0^{\mathrm{lazy}})^{-1} \cup ({\sim} \cap (\PG_1 \times \PG_1))$ (keeping every term strictly in $\PG_{\mathrm{reach}}$). Step 1 (l. 125) first reduces bisimulation of $\mathcal{S} = (\mathcal{S}')^*$ to bisimulation-up-to-$(\mathcal{S}')^*$ of $\mathcal{S}'$ without any height constraint; Step 2 (ll. 127–135) then proves single-step matching for $\mathcal{S}'$ by SOS derivation-height induction (including `Rec` staying in single-step $\mathcal{S}'$ at height $h - 1$ and body pairs in ${\sim} \circ \mathcal{S}' \circ {\sim} \subseteq \mathcal{S}$). |
| Finding 3: Post-tick $\mathrm{CanTick}$ omission in Lemma 3 (`PROOF.md` l. 234) | Pass 2 (Minor) | **RESOLVED.** Line 234 now gives the exact `Rel_t` equivalence $\mathrm{CanTick}(Q'') \iff \mathrm{CanTick}((Q_{\mathrm{in}}'' \|_{S_U} U'') \|_E T'') \wedge \tau \notin \Phi(\mathrm{Urg}((Q_{\mathrm{in}}'' \|_{S_U} U'') \|_E T''))$. |

---

## 3. Primary-Source & Full Mathematical Verification

1. **Primary-Source Fidelity (`CorradiniExpress2011.tex`, `arXiv:1108.4466v1`):**
   - Exact open problem statement matches Abstract (ll. 170–173), §1 (l. 277), §5 (ll. 934–936, 1070–1139), and §6 (ll. 1154–1158).
   - Syntax, guardedness (§2 ll. 357–375, §3 ll. 704–721, §5 l. 1128), general relabellings & Def. 2.1 syntactic sort (ll. 331–338, 396–401), operational domain $\PG_1 \subseteq \PG_{\mathrm{reach}}$ (ll. 348–351), `PAFAS_r` SOS (Tables 1–3), `PAFAS_s` SOS (Defs. 3.1–3.2), timed bisimilarity (Def. 4.1), RNF & properness predicates (§3 ll. 764–776, Def. 5.1), translation $\denotes{\cdot}$ (Def. 5.2), and Theorem 5.1 (`teo-inverse-mapping`, ll. 993–1001) match verbatim.
2. **Complete Proof Verification (`PROOF.md` §§1–8):**
   - **Lemma 0 (ll. 49–72):** Finite sync trimming, bijective relabelling, disjoint relabelling pull-out (including infinite-support $\Phi$), and Monotonicity of Urgency (Lemma 0.4) verified across all SOS rules of Tables 1–3.
   - **Lemma 1 (ll. 75–143):** Descending sequential Bekič elimination, capture-freedom/closedness invariant, parametric Bekič verification (Part 1a), bisimulation-up-to-transitivity + SOS derivation-height induction (Part 1b), bottom-up prefix-guarded extraction with alpha-renaming (Part 2), and RNF reassembly with read-guarded $\rec$ bodies (Part 3) verified complete and sound.
   - **Lemma 2 (ll. 146–157):** Read-prefix normalization on $\rec$-free ra-proper terms (including lazy/urgent visible and $\tau$ actions, infinite-support $\Phi$) verified sound.
   - **Lemma 3 (ll. 160–259):** `dup_fresh`, 7-case `split_top`, external read-guarded parallel unlocker $(U, S_U)$, Part (1) structural & sort invariants, Initial Faithfulness & Isolation, Post-Win bisimulation $\mathcal{R}_2$ & Subset Invariant (pre-tick via Lemma 0.4 and post-tick via `Rel_t`), and 3-phase bisimulation $\mathcal{R}$ (with 5-region Phase-2 check) verified complete and sound.
   - **Lemma 4 (ll. 263–296):** `push_bij`, lexicographic termination on $(p(Q)+p(R), d(Q)+d(R)) \in \mathbb{N}^2$, disjointification via $\Psi$ and $\Theta$, 4-line structural induction on $B_{\mathrm{un}}(\mathrm{push\_bij}(P, \Psi)) \setminus B_{\mathrm{un}}^{\mathrm{hid}} \subseteq F$, and strict primary-measure decrease on both recursive calls in Case 4 verified complete and sound.
   - **Main Theorem (§8, ll. 300–310):** Steps 1–5 (extraction $\to$ sync trimming $\to$ one-pass normalization $\to$ combined system $\mathcal{E}'$ uniqueness by Lemma 1.1 $\to$ RNF reassembly by Lemma 1.3 + Theorem 5.1 bridge to proper `PAFAS_s`) verified complete and airtight.

---

## 4. Mechanical, AST, & Independent Adversarial Stress-Test Receipts

1. **Exact execution of `verify.py`:**
   - Command: `.venv/bin/python -W error -u targets/corradini-1108.4466-pafas-read-expressiveness/verify.py`
   - SHA-256 prefix: `057cf6cf4d31b74f` (`1575` lines), exit code `0`.
   - Output:
     ```text
     AST_ZERO_FLOAT_AND_TRUEDIV_OK
     [Suite 1] PASS: All 24/24 primary-source & adversarial boss tests verified (EXACT full-LTS PAFAS_r & PAFAS_s bisim=18, bounded infinite-state=6).
     [Suite 2] PASS: 200/200 seeded hardcore random tests verified (non_RNF=164, EXACT_full_LTS_both_PAFAS_r_and_PAFAS_s=200).
     ALL_CHECKS_PASS
     ```
2. **Independent AST & stdlib audit of `verify.py`:**
   - Imports: `['ast', 'dataclasses', 'pathlib', 'random', 'typing']` (pure stdlib only, `non_stdlib = []`).
   - Zero float literals (`[]`), zero `float()` calls (`[]`), zero `ast.Div` `/` operators (`[]`).
3. **Independent In-Memory Adversarial Stress Suite (275+ tests, zero scratch files written to target folder):**
   - Cross-checked `verify.py`'s SOS against an independent from-scratch SOS reference implementation derived directly from Tables 1–3 of `CorradiniExpress2011.tex`, with an extra unused action `_EXTRA_Z` in the refusal universe: **0 mismatches**.
   - **16 new hand-crafted adversarial bosses** (dummy recursions, direct nested `rec`, 4-rec mutual clone cycle `Cycle4_Rec`, triple shadowed `rec x`, non-injective `Rel` collapsing $B_{\mathrm{un}}$ with deep action, double `Rel` hiding $B_{\mathrm{un}}$ to $\tau$ then renaming, blocked urgent-left/deep-right nested under `Par`+`Sum`, pure read-only sync $E_{\mathrm{ord}} = \emptyset$ with $B_{\mathrm{un}} \neq \emptyset$, 3-way read-ord nondet sync, $2 \times 2$ urgent sync + deep awakening, urgent $\underline{\tau}$ prefix & read, overlapping swap-relabelling sync, untrimmed sync actions): **16/16 PASS**.
   - **150 random deep multi-recursion torture tests** (depth 3, up to 3 nested `Rec`s with deliberate variable-name shadowing): **150/150 PASS** (`EXACT=149`, `DEPTH4=1`), zero unbound free variables, all RNF & proper `PAFAS_s`.
   - **100 randomly stepped reachable-state tests** (1–4 transitions via $\onar{\alpha}{}, \rnar{\alpha}{}, \nar{X}{r}$ before compiling): **100/100 PASS**.
   - **9 shared-sync / `push_bij` / dead-`B_un` overlap tests**: **9/9 PASS (`EXACT`)**.
   - **True infinite-support general relabelling (`GenPhi`) tests** (`hide_all` $\Phi_\B$ and constant-$g$ relabellings on $ib(\Psi \circ \Phi)$, Lemma 0.3 refusal sets, and `split_top` Case 6): **ALL PASS**.

---

## 5. Minor Non-Blocking Cosmetic Errata

1. **`PROOF.md` l. 120:** The parenthetical operator-closure remark mentions *"and (on $\PG_1 \times \PG_1$) `Pref`"* via stepping through a finite $\mathcal{S}'$-chain (note an intermediate state in a $\sim$-chain between $\PG_1$ terms could lie in $\PG_{\mathrm{reach}} \setminus \PG_1$, e.g., $\Nil \sim \underline{b}.\Nil \|_{\{b\}} \Nil$). This remark is completely unused — `Case C \equiv \mu. C_0` (l. 132) proves the `Pref` case directly inside $\mathcal{S}'$, and l. 133 uses only `ReadR`, `Sum`, `Par`, and `Rel` closure of $\mathcal{S}$.
2. **`verify.py` l. 1394:** Inline comment still reads `+ 16 adversarial bosses` (there are 19 adversarial bosses = 24 tests in `named_suite`; the printed summary and `PROOF.md` §9 accurately report `24/24`).
