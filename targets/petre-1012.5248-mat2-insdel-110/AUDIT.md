# Independent Adversarial Audit: `petre-1012.5248-mat2-insdel-110`

- **Verdict:** **`PASS` (Theorem 1 = `PASS`, Theorem 2 = `PASS`; 0 blocking/mathematical defects)**
- **Gate 3 Status:** Pending post-`2026-12-31T04:40Z` OpenAlex quota reset (`OA W1614696623 cbc=36 [2026:2, 2025:4]`; CrossRef metadata for all 8 cited DOIs and direct OA PDF inspection of `FKR2021` verified live below).
- **Auditor:** `audit-5` (`2026-12-31`)
- **Audited root artifacts:**
  - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/petre-1012.5248-mat2-insdel-110/PROOF.md)
  - [verify.py](file:///Users/kolin/Documents/open-math/targets/petre-1012.5248-mat2-insdel-110/verify.py)
- **Independent zero-float probe:** [audit5_probe_petre.py](file:///Users/kolin/Documents/open-math/targets/petre-1012.5248-mat2-insdel-110/notes/audit5_probe_petre.py) (fresh matrix transcription & independent engine; strict AST zero-float & zero-`/` guard; exits `0` under `.venv/bin/python -B -W error -u`)

---

## 1. Summary & Audit Trajectory

1. **Primary source & problem statement (`arXiv:1012.5248v1` / *TCS* **456**:80–88, 2012, `doi:10.1016/j.tcs.2012.07.002`):**
   - Verified verbatim against [matinsdel.tex](file:///Users/kolin/Documents/open-math/tools/.arxiv_cache/eprint/1012.5248/matinsdel.tex) (§2 L120–265 & §5 L727–730):
     > *"We did not succeed to show the computational completeness of systems of size $(1,1,0;1,1,0)$ and $(1,1,0;1,0,1)$ having binary matrices. This gives an interesting topic for the further research."*
   - Matrix insertion-deletion semantics (`matinsdel.tex` L162–265) match `PROOF.md` §2.1 verbatim: matrices have at most $k = 2$ rules, executed sequentially without skipping or appearance checking; insertion/deletion strings are nonempty ($\alpha \neq \lambda$); terminal language $L(\gamma) = \{w \in T^* \mid \exists x \in A : x \Longrightarrow^* w\}$ allows $\lambda \in T^*$ and $L = \emptyset$.
2. **Initial audit round (`notes/blind-audit-audit-5-20261231.md`):**
   - **Theorem 2** ($\mathrm{Mat}_2 \mathrm{INS}_1^{1,0} \mathrm{DEL}_1^{0,1} = \mathrm{Mat}_2 \mathrm{INS}_1^{0,1} \mathrm{DEL}_1^{1,0} = \mathrm{RE}$) passed unconditionally (`0` defects).
   - **Theorem 1** ($\mathrm{Mat}_2 \mathrm{INS}_1^{1,0} \mathrm{DEL}_1^{1,0} = \mathrm{Mat}_2 \mathrm{INS}_1^{0,1} \mathrm{DEL}_1^{0,1} = \mathrm{RE}$) had a sound 10+7 matrix construction $\gamma_1$, but two literal non-closure bugs were caught on unreachable strings in the initial draft's `Dead_B3` and `Dead_B4` clauses (`(r_0, A, B, r_1, r_3, r_4, r_5)` escaping via $r6$ and deriving `a` in 14 steps; `(r_6, Z, r_3, A, B, r_2)` escaping via $\mathrm{moveZ} + f1$ and deriving `a` in 8 steps).
3. **Final sign-off verification (`PROOF.md` + `verify.py`):**
   - Both 1-clause patches to Lemma 3.2 (`Dead_B3`, `Dead_B4`) and all cosmetic/hygiene fixes are cleanly applied and independently verified. **Zero mathematical or software defects remain.**

---

## 2. Verification of Both Lemma 3.2 Patches (Theorem 1)

1. **Patch 1 — `Dead_B3` ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/petre-1012.5248-mat2-insdel-110/PROOF.md#L132), [#L146](file:///Users/kolin/Documents/open-math/targets/petre-1012.5248-mat2-insdel-110/PROOF.md#L146), [#L174](file:///Users/kolin/Documents/open-math/targets/petre-1012.5248-mat2-insdel-110/PROOF.md#L174)):**
   - Lemma 3.2 `(B3)` now explicitly requires *"no symbol of $\mathcal{R}_5^{\mathrm{rl}}$ occurs in $w$ (in particular $r_5 \notin \mathrm{rest}$ if $d \in N'$)"*.
   - **Entry check:** The sole transition from `Live_1` targeting `(B3)` is `S0` under $r2$ (`Proposition 3.4` item 2, `L174`), where $\beta \in \mathcal{J}^*$ contains zero symbols of $\mathcal{R}_5^{\mathrm{rl}}$; hence the strengthened clause holds upon entry.
   - **Universal closure check (`L146`):** With zero symbols of $\mathcal{R}_5^{\mathrm{rl}}$ present and $r4$ blocked ($v_0[0] \neq r_1$), any applicable firing of $r6$ or $q6$ necessarily replaces $r_4 r_5 \to r_4 d$ or $q_4 q_5 \to q_4 d_q$ with $d, d_q \in \mathcal{I}$ (never producing $N'$), while $r1 \to \mathrm{(B1)}$, $r5 \to \mathrm{(B2)}$, and $r3, q3$ preserve `#_Z = 0`, `v_0[0] != r_1`, and zero occurrences of $\mathcal{R}_5^{\mathrm{rl}}$.
   - **Code match:** [verify.py](file:///Users/kolin/Documents/open-math/targets/petre-1012.5248-mat2-insdel-110/verify.py#L561-L578) checks `not any_rl_r5` verbatim and explicitly asserts `("r_0", "A", "B", "r_1", "r_3", "r_4", "r_5")` is excluded (`L794`).
2. **Patch 2 — `Dead_B4` ([PROOF.md](file:///Users/kolin/Documents/open-math/targets/petre-1012.5248-mat2-insdel-110/PROOF.md#L133), [#L147](file:///Users/kolin/Documents/open-math/targets/petre-1012.5248-mat2-insdel-110/PROOF.md#L147), [#L174-L180](file:///Users/kolin/Documents/open-math/targets/petre-1012.5248-mat2-insdel-110/PROOF.md#L174-L180)):**
   - Lemma 3.2 `(B4)` now explicitly requires *"$\mathrm{rest}$ contains no substring in $r_3 \mathcal{I}^* r_2$"* (with $\mathcal{I} := T \cup \{A, B, C, D\}$ defined in Lemma 2.1 `L41`).
   - **Entry check:** Every transition from `Live_1` targeting `(B4)` (`S0` via $q2$, `S3` via $h1_i$ or $q2$, `S4` via $h1_i, q2$, or $r8$ with $d \in N'$, `S5` via $h1_i$ or $q2$) satisfies the strengthened clause (`S0`/`S4`/`S5` have $r_3 \notin \mathrm{rest}$; `S3` has its unique $r_3$ immediately followed by $r_4 \notin \mathcal{I}$).
   - **Universal closure check (`L147`):** Verified under every matrix in $M_1$: $r3$ blocked ($r_3 r_2$ impossible); $f1, g1$ delete $AB, CD \in \mathcal{I}^2$, which cannot create $r_3 \mathcal{I}^* r_2$; $r7$ deletes $r_3$; $r8$ only replaces a leading $r_4$ at position $0$ of $\mathrm{rest}$ (no $r_3$ to its left); $q3$ touches only symbols outside $\mathcal{I} \cup \{r_3, r_2\}$; $q6$ leaves $q_4 \notin \mathcal{I} \cup \{r_3\}$ left of $d_q$; $r1 \to \mathrm{(B1)}$; $r9 \to \mathrm{Dead}_A$; $r4, r6, q2, h1_i$ blocked.
   - **Code match:** [verify.py](file:///Users/kolin/Documents/open-math/targets/petre-1012.5248-mat2-insdel-110/verify.py#L528-L538) (`has_r3_Istar_r2`) and [`L582-L594`](file:///Users/kolin/Documents/open-math/targets/petre-1012.5248-mat2-insdel-110/verify.py#L582-L594) match patched Lemma 3.2 `(B4)` verbatim and explicitly exclude `("r_6", "Z", "r_3", "A", "B", "r_2")` (`L795`).

---

## 3. Verification of Theorem 2, Lemma 2.1, Reversal Duality & Remarks

- **Lemma 2.1 (Parity-separated sGNF, `L40–54`):** Handles $L = \emptyset$ explicitly ($P_{\mathrm{bin}} = \emptyset$, $S^{(0)} \notin S'$), handles $\lambda \in L$ cleanly via $S \to A S_\lambda, S_\lambda \to S' B$ justified by Church–Rosser confluence of the non-overlapping Thue system $\{AB \to \lambda, CD \to \lambda\}$, and eliminates self-loops ($X \notin \{c, d\}$) via parity 2-coloring.
- **Theorem 1 & Theorem 2 rule compliance:** Every matrix in §3.1 and §4.1 has length $\le 2$, $|\alpha| = 1$, no appearance checking, and strictly meets $(2; 1, 1, 0; 1, 1, 0)$ and $(2; 1, 1, 0; 1, 0, 1)$, respectively. Reversal duality (`L36`) rigorously yields $(2; 1, 0, 1; 1, 0, 1)$ and $(2; 1, 0, 1; 1, 1, 0)$.
- **Theorem 2 soundness (Lemma 4.1, Def. 4.2, Prop. 4.3, `L222–267`):** `Dead_2 = Dead_RB ∪ Dead_SM ∪ Dead_TR` is universally closed under $M_2$ (`0` escapes across arbitrary unreachable states), and all 9 classes of `Live_2` (including the right-linear `P6` in-place sliding of $r_6$ across older $r_5 \in \mathcal{R}_5^{\mathrm{rt}}$) preserve $\Psi_2(w) \Longrightarrow_G^{\le 1} \Psi_2(w')$.
- **Section/lemma cross-references & hygiene:** Every lemma/section reference in `PROOF.md` (`Lemma 2.1`, `Lemma 3.1`, `Lemma 3.2`, `Def. 3.3`, `Prop. 3.4`, `Lemma 4.1`, `Def. 4.2`, `Prop. 4.3`, `§3.1`, `§3.2`, `§4.2`) is internally consistent. Internal-ref `grep` on `PROOF.md` and `verify.py` returns `ZERO_HITS`. (Tiny non-blocking comment-only nit: `verify.py` `L542/556/646/652` retain old draft lemma numbers `4.2`/`5.1` in `#` comments.)

---

## 4. Verifier Execution, Determinism & Citation Receipts

1. **Root verifier `.venv/bin/python -B -W error -u targets/petre-1012.5248-mat2-insdel-110/verify.py` (exit `0`):**
   - AST zero-float / zero-`/` guard passed; bit-for-bit deterministic across `PYTHONHASHSEED=1` and `PYTHONHASHSEED=42` (`diff -u` empty).
   - Strict size checks passed for all 4 reversal-dual classes; 43-step uncoupled-$r8'$ (`acba`) and 25-step FKR2021 Thm. 6 (`aaba`) counterexamples verified; forward simulations (incl. $L = \emptyset$, $\lambda \in L$, nested $AB/CD$) verified for both theorems.
   - Universal unreachable-state closure: `Dead_1` `3,685` states (`DEAD_LEMMA_A: 473, DEAD_B1: 869, DEAD_B2: 842, DEAD_B3: 859, DEAD_B4: 642`), `13,856` transitions, `0` escapes; `Dead_2` `3,930` states (`DEAD_RBARRIER: 1,611, DEAD_STUCK_MARKER: 318, DEAD_TRAPPED: 2,001`), `10,507` transitions, `0` escapes.
   - 11-grammar reachable gauntlet: Theorem 1 `165,022` states / `512,251` edges (`0` errors); Theorem 2 `137,681` states / `612,647` edges (`0` errors); combined `302,703` states / `1,124,898` edges (`0` errors) — exact match to `PROOF.md` §6.
2. **Independent probe `.venv/bin/python -B -W error -u targets/petre-1012.5248-mat2-insdel-110/notes/audit5_probe_petre.py` (exit `0`):**
   - Independently transcribed matrices from prose, confirmed universal closure of patched `Dead_1` (`3,632` arbitrary states / `7,868` transitions, `0` escapes) and `Dead_2` (`3,295` arbitrary states / `5,643` transitions, `0` escapes), passed 5 additional adversarial sGNF grammars (`EMPTY_LANG`, `EPS_PLUS_AB`, `DUP_RULES`, `MULTI_R5_AB`, `ALL_4_MIX`) + direct reversal-dual BFS for both theorems (`0` invalid words), and verified the 25-step FKR2021 Fig. 8 counterexample.
3. **Live citation verification:**
   - CrossRef confirmed **8/8** DOIs (`10.1016/j.tcs.2012.07.002`, `10.1051/ita/1991250504731`, `10.1007/s11047-021-09866-y`, `10.56415/csjm.v32.18`, `10.1007/s00236-026-00524-3`, `10.1007/s11047-025-10019-8`, `10.1007/s41965-025-00182-3`, `10.1007/978-3-032-15641-9_17`) verbatim.
   - Direct inspection of the `FKR2021` OA PDF confirmed Table 1 (p. 673), Table 2 (p. 674: `MAT(2;1,1,0;1,1,0) = ??? OPEN`), §5 (p. 686), and Fig. 8 (p. 688).
   - `arXiv` query for `"matrix insertion-deletion"` returned only `1012.5248v1`. Full Gate 3 citation-graph sweep of `OA W1614696623` (`2025–2026: 6`) remains pending post-`2026-12-31T04:40Z` OpenAlex reset.
