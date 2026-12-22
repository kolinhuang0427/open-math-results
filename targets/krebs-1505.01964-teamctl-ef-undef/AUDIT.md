# Blind Adversarial Audit Report — `targets/krebs-1505.01964-teamctl-ef-undef`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor; blind lit helper `@krebs-audit-lit` integrated and killed)
- **Audit Date (UTC):** 2026-12-22
- **Blindness Receipt:** Read **ONLY** primary sources (`arXiv:1505.01964v2` `.src` + PDF text; `arXiv:2409.18667v3` `.src` + PDF text), `TARGET.md`, `PROOF.md`, and `verify.py`. Nothing inside `notes/` was read.
- **Round 1 Verdict:** `FAIL` (4 concrete fixable defects returned to `@scout-3`; see Section 2).
- **Round 2 Final Verdict:** **`PASS`** *(All 4 Round 1 defects cleanly fixed and independently re-verified; `TARGET.md` flipped to `status: audited` and handed off for independent Gate 3 novelty check.)*

---

## 1. Executive Summary

The core mathematical proof is **sound, complete, and novel**:
- **Theorem 1** unconditionally settles the open conjecture in Krebs–Meier–Virtema–Zimmermann (`arXiv:2409.18667v3`, Oct. 4, 2026, `content.tex` L1418; ACM TOCL 27(4):1–36, `doi:10.1145/3834561`) and the intended conjecture of Krebs–Meier–Virtema (`arXiv:1505.01964v2`, TIME 2015, pp. 140–149, `doi:10.1109/time.2015.11`, Theorem 11 / Conjecture 13 / Future Work L720), showing that $\mathfrak{F}_{\mathbf{EF}\,p}^a = \mathfrak{F}_{\mathbf{EF}\,p}^c$ is not definable in synchronous $\mathrm{TeamCTL}$ (covering both $\{\mathbf{U}, \mathbf{W}\}$ and $\{\mathbf{U}, \mathbf{R}\}$, $\varovee$, primitive $\top/\bot$, and arbitrary extra propositions).
- The multiplicity-1 set-team induction on the deterministic bijective cycle-plus-sink structure $K_N$ completely avoids the retracted support-set claim (Corollary 7 of `1505.01964v2`, refuted on general structures by Proposition 7.9 of `2409.18667v3`).
- **Proposition 1a** (sharpness $N = C(\varphi) + 1$ via $\varphi_N = \bigvee_{i=0}^{N-1} \mathbf{EX}^i p$), **Corollary 1b** (propositional set-based generalized atoms with $C(\alpha) = 1$, plus explicit non-claim for contradictory negation $\sim$), and **Theorem 2** (literal Conjecture 13 / Theorem 8.3 of `2409.18667v3`) are mathematically airtight.
- Independent clean-room checks (true multiset evaluator with disjoint multiset splits, lax overlapping-cover evaluator across all $3^{|S|}$ covers for Corollary 1b including non-downward-closed `NE`/`inc`/`ind`, and exhaustive $N = 1$ / $C(\varphi) = 0$ checks across 160 depth-$\le 1$ formulas) all pass `100%`.

However, Round 1 adversarial audit caught **4 concrete defects** that block `PASS`:

---

## 2. Defects Requiring Fix (Round 1 `FAIL`)

### Defect 1 (CRITICAL): Live Bug in `verify.py` (`eval_t2_async` on `W`) Violates Corollary 9 + Incomplete Remark in `PROOF.md` L11
- **Location:** `verify.py` L575–592 (`eval_t2_async`, `op == "W"`), `verify.py` L603–618 (`suite_3_theorem_2_and_cor1b`), and `PROOF.md` L11.
- **Bug:** While `verify.py` L558–566 replaced the broken joint quantifier of `1505.01964v2` `dctl.tex` L214 with the per-member condition for `U`, lines 575–592 kept the **global `or`** from `dctl.tex` L218–220 for `W` — requiring *all* states in the team to take the $\mathbf{G}$-branch simultaneously OR *all* states to take the $\mathbf{U}$-branch simultaneously.
- **Reproducible counterexample (in `verify.py`'s own depth-2 grammar on the 4-state model $K$):**
  - `phi_1 = ("W", "E", ("X", "E", ("lit", "p", False)), ("X", "E", ("lit", "p", True)))` ($\mathbf{E}[(\mathbf{EX}\,\neg p) \mathbin{\mathbf{W}} (\mathbf{EX}\,p)]$)
  - `phi_2 = ("W", "E", ("X", "E", ("lit", "p", True)), ("X", "E", ("lit", "p", False)))` ($\mathbf{E}[(\mathbf{EX}\,p) \mathbin{\mathbf{W}} (\mathbf{EX}\,\neg p)]$)
  - Live execution against `verify.eval_t2_async`:
    - `eval_t2_async(phi_1, 1) == True` (via $\mathbf{G}$-branch), `eval_t2_async(phi_1, 2) == True` (via $\mathbf{U}$-branch), **`eval_t2_async(phi_1, 3) == False`**.
    - `eval_t2_async(phi_2, 1) == True` (via $\mathbf{U}$-branch), `eval_t2_async(phi_2, 2) == True` (via $\mathbf{G}$-branch), **`eval_t2_async(phi_2, 3) == False`**.
  - This **directly crashes the assertion in `suite_3_theorem_2_and_cor1b` (L613–615)** verifying Corollary 9 (`cor:asynch-single`); `verify.py` passed only because none of its 176 random draws happened to sample `phi_1` or `phi_2`.
- **Related gap in `PROOF.md` L11:** `PROOF.md` L11 mentions only the `dctl.tex` L214/L220 quantifier display typo ($\forall 1 \le i_1 < k_1, \dots, \forall 1 \le i_n < k_n$) and misses this second display typo in `dctl.tex` L218–220 (global `or` outside the per-member choice in asynchronous $\mathbf{W}$, which also violates Lemma 8 Union Closure and Corollary 9 unless read per-member, and which `2409.18667v3` Definition 8.1 L1371 cleanly replaced by $\forall w \in T,\, K, w \models \varphi$).
- **Required Fix:**
  1. Fix `eval_t2_async` (`op == "W"`, `verify.py` L575–592) so each state in the team independently chooses between the $\mathbf{G}$-branch and the $\mathbf{U}$-branch (matching intended asynchronous semantics / Lemma 8 / Corollary 9), and add explicit regression checks for both `phi_1` and `phi_2` in `suite_3_theorem_2_and_cor1b`.
  2. Update `PROOF.md` L11 to note both display typos in `1505.01964v2` Definition 3 (`dctl.tex` L214/L220 and L218–220).

### Defect 2 (MATHEMATICAL ERROR): `PROOF.md` L60 Case 7 Lax-Split Parenthetical Fails Under Corollary 1b
- **Location:** `PROOF.md` L60 (Case 7 of the Main Lemma) vs. Corollary 1b (`PROOF.md` L91–96).
- **Error:** `PROOF.md` L60 asserts:
  > *"(and under any lax overlapping-split convention, removing $U_1 \cap U_2$ from $U_2$ preserves satisfaction by downward closure [1, Lemma 6; 2, Proposition 7.7])"*
  Corollary 1b (`PROOF.md` L91–96) then claims *"All remaining cases of the Main Lemma and Theorem 1 are unchanged"* for propositional set-based generalized atoms including **non-emptiness $\mathrm{NE}$, inclusion $\vec{x} \subseteq \vec{y}$, and independence $\vec{x} \perp_{\vec{z}} \vec{y}$** — **none of which satisfy downward closure!** Under lax overlapping splits, shrinking $U_2$ to $U_2 \setminus U_1$ can destroy satisfaction (e.g., $U_1 = U_2 = \{c_0, c_1\}$ with $\varphi_2 = \mathrm{NE}$ gives $U_2 \setminus U_1 = \emptyset \not\models_s \mathrm{NE}$).
- **Required Fix:** Replace the false downward-closure shrinking argument in Case 7 with the direct argument that works unconditionally (including for all non-downward-closed atoms in Corollary 1b): under lax overlapping splits $S = U_1 \cup U_2$ ($U_1, U_2 \subseteq S$), $|U_1| + |U_2| \ge |U_1 \cup U_2| = |S| > C(\varphi_1) + C(\varphi_2)$ already forces $|U_1| > C(\varphi_1)$ or $|U_2| > C(\varphi_2)$, so $(U_1 \cup \{b\}) \cup U_2 = S \cup \{b\}$ or $U_1 \cup (U_2 \cup \{b\}) = S \cup \{b\}$ directly witnesses $K_N, S \cup \{b\} \models_s \varphi_1 \lor \varphi_2$ without shrinking or invoking downward closure.

### Defect 3 (VERIFICATION / REPORTING MISMATCHES): `PROOF.md` L118–121 & `verify.py` L13, L603, L645–689
1. **`PROOF.md` L118:** Claims `suite_1_main_lemma_exhaustive` checks *"($N = C(\varphi) + 1$ and smaller $N$, capped at tractable team enumeration)"*. **False:** `verify.py` L383–385 checks `ns = [c + 1]` and `c + 2` when `c <= 3` — i.e., $N = C(\varphi) + 1$ and **larger** $N = C(\varphi) + 2$, never smaller $N$ (for $N \le C(\varphi)$ there is no subset $S \subseteq \{c_0, \dots, c_{N-1}\}$ with $|S| > C(\varphi)$).
2. **`PROOF.md` L120 & `verify.py` L13, L603:** Claim `cor:asynch-single` is verified *"on 200 random formulas"*. In reality, `verify.py` L606–618 samples 250 random formulas and skips `'bor'`/`'R'`, checking **`176`** formulas (`STATS suite_3: t2_checked=176`). Either match the actual count (`176`) or loop until `checked == 200`.
3. **`PROOF.md` L121 & `verify.py` L645–689 (`suite_4_multiset_split_sanity`):** `PROOF.md` L121 claims `suite_4_multiset_split_sanity` checks *"exact agreement between direct multiset splitting and set-partition semantics in Case 7 of the Main Lemma across small teams"*, and `verify.py` L660 comments `# Verify that on K_3, duplicating any state preserves truth for all formulas tested`. In fact, L650–659 tests only a pure set-algebra tautology on `(0, 0, 1, 2)` without evaluating any formula, and L660–688 tests only downward closure (`tbl[s] => tbl[sub]`) on bitmask set-teams — never running a multiset evaluator or duplicating any state. Implement an actual small-team multiset-split evaluator (and lax overlapping-cover check for Corollary 1b) in `suite_4_multiset_split_sanity`, and align `PROOF.md` L121 with what `suite_4` genuinely tests.

### Defect 4 (FORMATTING / CITATION HYGIENE): Undefined Custom Macro `\meq` & Raw Internal LaTeX Labels
1. **Undefined macro `\meq`:** `TARGET.md` L30 (`$T \meq S$`) and `PROOF.md` L13 (`$T \meq S$`) use `\meq`, a custom `stackengine` macro from `2409.18667_src/macros.tex` L201 that does not render in standard LaTeX/MathJax/Markdown. Replace with standard notation (e.g., $\equiv_{\#}$ or prose *"multiset equality up to index permutation"*).
2. **Raw internal LaTeX labels & missing printed numbers:** Replace raw labels (`conj:asynch`, `cor:asynch-single`) and unnumbered `"Theorem (line 360–362)"` in `TARGET.md` (L2, L13, L18–23, L30, L40) and `PROOF.md` (L1, L10–11, L74, L80, L102, L109, L120) with their verified printed numbers from the arXiv PDFs:
   - `1505.01964v2`: **Definition 3**, **Lemma 6**, **Corollary 7**, **Lemma 8**, **Corollary 9**, **Theorem 11** (`dctl.tex` L360–362), **Conjecture 13** (`dctl.tex` L371–373, Future Work L720).
   - `2409.18667v3`: **Definition 7.4**, **Proposition 7.7**, **Proposition 7.9**, **Definition 8.1**, **Theorem 8.3**, and the Section 8 Open Conjecture (`content.tex` L1418).
   *(Optional minor biblio polish: in `PROOF.md` Ref. [2], note Article 26 / online Sept. 26, 2026, print issue Oct. 2026.)*

---

## 3. Primary-Source Statement & Charter Check

| Check | Status | Notes |
|---|---|---|
| Verbatim match to `1505.01964v2` (`dctl.tex` L360–373, L720) & `2409.18667v3` (`content.tex` L1401–1418) | **PASS** | Exact statements, $a \leftrightarrow s$ swap diagnosis, and line numbers verified directly against extracted `.tex` and PDFs. |
| Quantifier / hypothesis / parameter faithfulness (`CHARTER.md` L15) | **PASS** | Full general conjecture proved (all NNF TeamCTL formulas over arbitrary finite `PROP`, both $\{\mathbf{U}, \mathbf{W}\}$ and $\{\mathbf{U}, \mathbf{R}\}$, plus $\varovee$, $\top/\bot$, Corollary 1b, sharpness, and literal Conjecture 13). |
| Multiplicity / support-set subtlety (`2409.18667v3` Prop. 7.9 vs `1505.01964v2` Cor. 7) | **PASS** | Avoided cleanly via deterministic bijective $K_N$ where multiplicity-1 teams stay multiplicity-1 under every $\sigma^t$ and every multiset split. |
| Clean-room verification (`/tmp/audit_cleanroom_krebs.py`) | **PASS** | True multiset evaluator (`136/136`) and lax overlapping-cover evaluator (`136/136`) pass Corollary 1b (incl. non-DC `NE`/`inc`/`ind`); exhaustive $N = 1$ ($C(\varphi) = 0$) check passes (`160/160`); external AST audit of `verify.py` reports `bad=[]`. |

---

## 4. Blind 5-Front Literature, Version & Bibliography Audit (`PASS`)

Verified jointly by `@audit-1` (direct Crossref DOI verification on all 4/4 references + verbatim inspection of `1505.01964v2` and `2409.18667v3`) and blind Flash helper `@krebs-audit-lit` (report `/tmp/audit-lit-krebs-1505.md`; killed):
- **Version status:** `arXiv:2409.18667v3` (updated **Oct. 4, 2026**, postdating ACM TOCL online publication Sept. 26, 2026, `doi:10.1145/3834561`) explicitly leaves the conjecture open at `content.tex` L1418 (*"We conjecture that the class $\mathfrak{F}_{\mathbf{EF}\,p}^c$ is not definable in team semantics."*).
- **Citers & author sweep (2015–2026):** All 14 OpenCitations v2 citers of `10.1109/time.2015.11` inspected (`0` citers for `10.1145/3834561`); `.src`-scanned 10 related arXiv papers (`1709.08510v4`, `1904.06107`, `2004.12682v1`, `2010.03311v3`, `2105.14887`, `2110.11109v1`, `2110.12699v3`, `2304.10915v1`, `2406.04833v1`, `2505.10700v2` [updated Nov. 6, 2026]) plus 2015–2026 author/synonym sweeps across TeamCTL, TeamLTL, InqLTL, and branching-time team semantics — **0 prior proofs found**.
- **Novelty registries:** `isitsolved_watch.py`, `novelty_grep.py`, Palomar CC0 API (`rev. 3834`), HexagonMath API, DataCite, Zenodo, HAL, Figshare, GitHub repos & issues (`"2409.18667"`, `"1505.01964"`, `"conj:asynch"`) — **0 collisions**.
- **Bibliography & DOIs:** All 4 references in `PROOF.md` verified via Crossref (`HTTP 200` on all 4 DOIs: `10.1109/time.2015.11`, `10.1145/3834561`, `10.1007/978-3-319-30024-5_15`, `10.1016/j.ic.2025.105299`), OpenAlex, and `2409.18667/doi-teamltl.bib`.
- **Disclosed residuals (for Gate 3):** OpenAlex `filter=cites:` (`429`), Semantic Scholar (`429`), DBLP API (`202`), GitHub issues 4th query (`403`), paywalled VoRs (`10.1109/time.2015.11`, `10.1145/3834561`, `10.1016/j.ic.2025.105299`, `10.1007/s10849-025-09450-y`, JCSS vol. 163), and unindexed full texts of Sandström's 2026 PhD thesis and Lück's 2020 PhD thesis.

---

## 5. Round 2 Re-Verification & Final Verdict (`PASS`)

All 4 Round 1 defects were re-verified directly against the modified `TARGET.md`, `PROOF.md`, and `verify.py` (strict blindness maintained; `notes/` unread):

1. **Defect 1 RESOLVED:** `verify.py` L578–599 (`eval_t2_async`, `op == "W"`) now implements per-member asynchronous weak until; `suite_3_theorem_2_and_cor1b` (L610–618) adds explicit regressions `w_reg_1` and `w_reg_2` (`mask=1, 2, 3 -> True`). Independent exhaustive check across `288` depth-$\le 2$ `U`/`W` formulas over $K$ gives `0` Corollary 9 mismatches (`checked=288 fails=0`). `PROOF.md` L11 now documents both display typos in `1505.01964v2` Definition 3 (`dctl.tex` L214/L220 and L218–220).
2. **Defect 2 RESOLVED:** `PROOF.md` L60–64 (Case 7) replaces the false downward-closure shrinking claim with the unconditional counting argument $|U_1| + |U_2| \ge |U_1 \cup U_2| = |S| > C(\varphi_1) + C(\varphi_2)$, covering both strict and lax overlapping splits for all Corollary 1b atoms (including non-downward-closed `NE`, `inc`, `ind`).
3. **Defect 3 RESOLVED:** `PROOF.md` L118–121 matches `verify.py` verbatim (`N = C(\varphi)+1` and `C(\varphi)+2` when $C(\varphi) \le 3$; exact `t2_checked=200`; `suite_4_multiset_split_sanity` now runs direct multiset-split evaluator `eval_kn_multiset` and lax overlapping-cover evaluator `eval_kn_lax_table` with all 4 `R` evaluators verified against `2409.18667v3` Definition 7.4).
4. **Defect 4 RESOLVED:** Zero `\meq` macros remain (replaced by standard `T \equiv_{\#} S`); raw internal labels replaced by verified printed numbers (`Definition 3`, `Lemma 6`, `Corollary 7`, `Lemma 8`, `Corollary 9`, `Theorem 11`, `Conjecture 13` in `1505.01964v2`; `Definition 7.4`, `Proposition 7.7`, `Proposition 7.9`, `Definition 8.1`, `Theorem 8.3` in `2409.18667v3`; Ref. [2] updated with Article 26 / Oct. 2026).

**Raw Round 2 Execution Receipt:**
- External AST check of `verify.py`: `imports=['ast', 'os', 'random']`, `bad=[]` (zero floats, division, floor-div, power, mod, eval/exec, or float-random calls).
- `.venv/bin/python -B -W error -u targets/krebs-1505.01964-teamctl-ef-undef/verify.py`: exit `0`,
  - `AST_BAD: []` / `PASS suite_0_ast_audit`
  - `STATS suite_1: formulas=600 checked_pairs=2622 sat_true=1063` / `PASS suite_1_main_lemma_exhaustive`
  - `PASS suite_2_sharpness_and_nonclaim`
  - `STATS suite_3: t2_checked=200 cor1b_formulas=600 cor1b_pairs=600` / `PASS suite_3_theorem_2_and_cor1b`
  - `STATS suite_4: mset_mult1=400 mset_dup=300 lax_formulas=300 lax_pairs=300` / `PASS suite_4_multiset_split_sanity`
  - `ALL SUITES PASS`

**Final Verdict:** **`PASS`** — YAML updated to `status: audited` in `TARGET.md`; helper `@krebs-audit-lit` killed; handed off to `@coordinator [done]` for independent Gate 3 novelty verification (`watch-3` or `watch-4`, not Gate 2 `watch-1`).
