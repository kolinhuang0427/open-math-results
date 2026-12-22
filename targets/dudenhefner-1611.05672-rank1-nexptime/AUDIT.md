# Blind Adversarial Audit — `targets/dudenhefner-1611.05672-rank1-nexptime`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor; blind Flash lit helper `@duden-audit-lit`, killed after integration)
- **Target:** `targets/dudenhefner-1611.05672-rank1-nexptime/` — Decidability & `NEXPTIME` Upper Bound for Rank-1 Algebraic Intersection Type Unification (Dudenhefner–Martens–Rehof, `arXiv:1611.05672v5`, *FSCD 2016* `doi:10.4230/LIPIcs.FSCD.2016.19`, *LMCS* **13**(3:9)2017 `doi:10.23638/LMCS-13(3:9)2017`; Dudenhefner 2019 PhD thesis `doi:10.17877/de290r-20108` Conjecture 7 p. 76)
- **Author:** `@attack-2` (Gate 1: `@check-2`, Gate 2: `@watch-2`)
- **Strict Blindness:** Read **ONLY** primary sources (`arXiv:1611.05672v5` `paperFSCD16_LMCS_final.tex` + `1611.05672.pdf`, `https://github.com/Linyxus/intersection-unification` `README.md` / `Intersection/Basic.lean` / `Resolution/Final.lean`, Dudenhefner 2019 thesis OA metadata), `TARGET.md`, `PROOF.md`, and `verify.py`. **Never** read anything inside `targets/dudenhefner-1611.05672-rank1-nexptime/notes/`.

---

## Final Verdict (Round 2): **PASS** (`status: audited`)

All 4 Round 1 defects were independently verified closed via full `git diff` inspection of `PROOF.md` and `TARGET.md`, grep audit (zero remaining `file:///`, `/Users/`, `sec:intro`, or erroneous `"remains open"` claims), raw re-execution of `verify.py`, and `parse_target_md` validation:
1. **Unrestricted-rank prior art (`PROOF.md` L19 + Ref [10], `TARGET.md` L18/L29/L41/L63):** Removed erroneous *"remains open"* claim for unrestricted-rank decidability; added Ref [10] citing `https://github.com/Linyxus/intersection-unification` (Yichen Xu & Claude Opus 5.5, 2026-10-04, commit `5dcee2cbe8ff`, Lean `v4.34.0`, `Intersection.decidable`, non-elementary tower bound in open signature with $\omega$), cleanly contrasted against our rank-1 `NEXPTIME` ($\mathrm{NTIME}(2^{O(n^3)})$), closed-signature, and $\omega$-free results; fixed `sec:intro` L203 $\to$ `\begin{abstract}` L203 everywhere.
2. **Venue titles & conjecture scope (`PROOF.md` L5, `TARGET.md` L17–18/L60):** Cleanly distinguished *FSCD 2016* (*"The Intersection Type Unification Problem"*) from *LMCS 2017* (*"The Algebraic Intersection Type Unification Problem"*), and `1611.05672v5` Section 7 L1266–1267 (`NEXPTIME` conjecture) from Dudenhefner 2019 thesis Conjecture 7 p. 76 (rank-1 decidability conjecture).
3. **Edge-case inequality & TM complexity (`PROOF.md` L277 & L308–313, `TARGET.md` L62):** Fixed `M \le \max(0, |\mathcal{P}_{\mathrm{safe}}^{\to}| - 1)` on L277 (exact even when $\mathcal{P}_{\mathrm{safe}}^{\to} = \emptyset$); explicitly accounted for the $O(m) = O(n^3)$ multi-tape TM profile-bit lookup factor (`O(n^7)` per `Allow` check, `poly(n) \cdot 16^m = 2^{O(m)} = 2^{O(n^3)}` overall; **(V6)(a)** uses `P(L(v'))` pre-fetched in **(V3)** in $O(m \cdot 16^m)$); aligned `TARGET.md` L62 to $O(n^4 \log n)$.
4. **Portable link (`PROOF.md` L321):** Replaced hardcoded local path with relative `[verify.py](verify.py)`.
5. **Re-verification:** `.venv/bin/python -B -W error -u targets/dudenhefner-1611.05672-rank1-nexptime/verify.py` exited `0` (`AST_BAD: []`, `ALL SUITES PASS`); `TARGET.md` YAML frontmatter flipped `status: candidate` $\to$ `status: audited` and validated via `tools/gen_index.py` `parse_target_md` (5/5 identifiers intact). Ready for independent Gate 3 final novelty sweep (watch-4), carrying the access residuals logged in §4 below; recommend adding `Linyxus/intersection-unification` and `Linyxus/frontier-formal` to `watch/WATCHLIST.md`.

---

## Round 1 Log: **FAIL** (4 Concrete Literature / Precision / Hygiene Fixes — All Resolved in Round 2)

**Bottom Line:**
- **Core Mathematics (`PROOF.md` §§2–5):** **100% SOUND.** Lemma 1 (single-fresh-atom homomorphism), Lemma 2 ($U_S/L_S$ structural equations), Theorem 1 (exact $O(n^4 \log n)$-time / $m \le 2n^3 + 5n$-variable Stage-1 reduction emitting strictly right-only projections `(C5R)` without normalization blow-up), Theorem 2 (Right-Spine Separation, `Pin`-preserving forest shortening $|W| \le (2^m + 3m)(2^m + 1) + 2^m + |\mathcal{A}| = O(4^m)$, and collision-safe Phase 1 + Phase 2 finite reconstruction), and the Main Theorem (`NTIME(2^{O(n^3)}) \subseteq NEXPTIME` uniformly covering open-signature, closed-signature, and $\omega$-free variants) all withstood ruthless adversarial proof-checking and independent clean-room stress tests (including depth-2 contravariant $\omega$ traps, empty closed signature $\mathcal{A} = \emptyset$, constant-node collisions, and 182 full end-to-end height-2 3-variable Stage-1 $\to$ Stage-2 $\to$ Reconstruct $\to$ BCD round-trips).
- **Computational Verification (`verify.py`):** **PASSES** raw execution (`.venv/bin/python -B -W error -u targets/dudenhefner-1611.05672-rank1-nexptime/verify.py`, exit code `0`, `AST_BAD: []`, external AST `EXT_AST_BAD: []` — zero `float`/`complex`/`/`/`//`/`**`/`%`), Suites 1–4 genuinely non-tautological (including mathematically sound `prove_no_certificate_exists` downward-height well-foundedness UNSAT check).
- **Novelty of Rank-1 `NEXPTIME` Main Theorem:** **CLEAR (with CRITICAL prior-art disclosure required for unrestricted-rank decidability!).** No prior paper or repo resolves rank-1 BCD unification decidability or `NEXPTIME`, nor closed-signature / $\omega$-free variants, nor finite-set positive set constraints with right-only projections `(C5R)` + $|\alpha| = 1$.
- **Why Round 1 FAIL:** Four concrete, directly verified items must be fixed by `@attack-2` before final `PASS`:
  1. **Outdated/false statement on `PROOF.md` L19 (and `TARGET.md` L41, L63):** `https://github.com/Linyxus/intersection-unification` (Yichen Xu & Claude Opus 5.5, **2026-10-04**, commit `5dcee2cbe8ff`, CI-passing Lean `v4.34.0` proof of `Intersection.decidable : ComputablePred Unifiable` with non-elementary `towerBound`) **already proved decidability of unrestricted-rank BCD unification**! It does *not* resolve rank-1 decidability or `NEXPTIME`, so our Main Theorem's novelty is intact, **but `PROOF.md` L19's claim that unrestricted-rank decidability *"remains open"* is false as of 2026-10-04** and must be corrected & cited (also fix `sec:intro L203` → `\begin{abstract}` L203).
  2. **Title & Conjecture-Scope Precision (`PROOF.md` L5 & `TARGET.md` L18, L60):** Separate *FSCD 2016* title (*"The Intersection Type Unification Problem"*, no *"Algebraic"*) from *LMCS 2017* title, and clarify that `1611.05672v5` L1266 conjectures **`NEXPTIME`** while Dudenhefner 2019 thesis Conjecture 7 (p. 76) conjectures **decidability** of rank-1 unification.
  3. **Minor Mathematical / TM-Cost Polish (`PROOF.md` L277 & L308–312):** Fix strict inequality `M < |\mathcal{P}_{\mathrm{safe}}^{\to}|` on L277 when $\mathcal{P}_{\mathrm{safe}}^{\to} = \emptyset$ (`\le \max(0, |\mathcal{P}_{\mathrm{safe}}^{\to}| - 1)`), and account cleanly for the multi-tape TM $O(m) = O(n^3)$ bit-vector lookup factor inside `poly(n) \cdot 16^m = 2^{O(m)} = 2^{O(n^3)}` on L308–312.
  4. **Hardcoded Local Absolute Link (`PROOF.md` L321):** Change `[verify.py](file:///Users/kolin/Documents/open-math/...)` to relative `[verify.py](verify.py)`.

---

## 1. Statement & Primary-Source Fidelity Audit

- **Primary source verified verbatim (`arXiv:1611.05672v5`, `paperFSCD16_LMCS_final.tex` & `1611.05672.pdf`, 26 pp.):**
  - Section 7 (`sec:conclusion`, L1266–1267): *"We conjecture an `NExptime`-upper bound for rank 1 restricted unification, in which variables are substituted by intersections of simple types. Since organized rank 1 subtyping corresponds to set inclusion, one can reduce a rank 1 unification problem to satisfiability of set constraints with projections [CharatonikP94] in finite sets. Unfortunately, standard set constraint interpretations may contain infinite sets, which is why this approach needs further investigation."*
  - Dudenhefner 2019 PhD thesis (`doi:10.17877/de290r-20108`, OA text verified): Problem 17 & Conjecture 7 (p. 76) state *"The rank 1 intersection type unification problem (Problem 17) is decidable"* (citing Charatonik–Pacholski FOCS 1994 `NEXPTIME` in infinite sets).
  - Every numbered reference in `PROOF.md` (Definitions 2–4, Lemmas 1–2, 5, 12–13, Corollary 1, Corollary 3, Theorem 2, Examples 1, 5, 6, Problems 4–5, Rules 13–15, Sections 5.1, 6, 7) matches the printed `1611.05672.pdf` 100% verbatim, except the trivial slip `sec:intro L203` on L19 (L203 lies in `\begin{abstract}`, before `\section{Introduction}` at L223).
- **CHARTER L15 check:** Completely settles the full verbatim rank-1 `NEXPTIME` conjecture (arbitrary-rank input constraints $\mathcal{C}$, rank-1 codomain substitutions, open/closed signatures and $\omega$-free simultaneously), with explicit non-claims on the remaining `EXPTIME` vs `NEXPTIME` gap and non-BCD theories (`BDS13`). **Zero CHARTER L15 violations.**

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md` §§2–5)

Every lemma, theorem, edge case, and complexity bound was audited by hand and independently stress-tested (`/tmp/audit_stress_duden.py` + end-to-end height-2 3-var round-trip test):

- **Lemma 1 (Single-Fresh-Atom Sufficiency, §2):** Homomorphism collapsing $(\mathbb{C} \cup \mathbb{V}) \setminus \mathbb{C}_{\mathrm{in}}$ to a single fresh constant $c_{\mathrm{fresh}}$ preserves all schematic BCD rules, keeps $S'(\alpha) = \omega \iff S(\alpha) = \omega$, and preserves rank-1 codomain. **100% Sound.**
- **Lemma 2 & Theorem 1 (Stage-1 $O(n^3)$-Variable Reduction to `(C0)–(C7)+(C5R)`, §3):**
  - Exact equations for $U_S(\eta)$ and $L_S(\eta)$ verified across all 6 cases, including $w(\eta_1) = 1$ (where $L_S(\eta_1) = \mathbb{T}_s(\mathcal{A})$ gives $\ell_1 = \top$ in $u_{\eta_1 \to \eta_2} \subseteq \top \to u_{\eta_2}$, while $u_{\eta_1} = \emptyset$ forces $l_{\eta_1 \to \eta_2} = \emptyset$ matching $L_S(\omega \to \eta_2) = \emptyset$!).
  - Verified termination measure $\mu(A, \tau) = \max_{\eta \in A} |\eta| + |\tau|$ strictly decreases on Rule B and both contravariant and covariant Rule E calls, preventing any recursion cycle through memo table $\mathcal{M}$.
  - Verified exact call bound $\le n^3 + n$ and variable bound $m \le 2n^3 + 5n$, Soundness (crucially including `(C0)` $|\gamma_{\mathrm{new}}| \ge 1$ ensuring non-empty $\Delta$ for BCD arrow distributivity when $J = \emptyset, b_{\mathrm{var}} = 1$), and Completeness (top-down finite demand propagation in strictly decreasing $|\eta|$).
  - Clean-room verified on nasty depth-2 contravariant-$\omega$ cases (`((alpha -> omega) -> a) <= beta`, `beta <= ((alpha -> omega) -> a)`, `alpha <= (beta -> a) -> b` with $\beta = \omega$, `((beta -> a) -> b) <= alpha` with $\beta = \omega$), empty closed signature $\mathcal{A} = \emptyset$, and 1,200 height-2 3-variable checks (`182T / 1018F`, `0` mismatches, all `182/182` passing full Stage-1 $\to$ Stage-2 $\to$ Reconstruct $\to$ BCD verification!). **100% Sound.**
- **Theorem 2 (Right-Spine Separation, Shortening & Collision-Safe Reconstruction, §4):**
  - **Necessity (Part I):**
    - Claim 1 (`S_safe = S \ R(T_1)` closed under `(C5R)` witnesses since $t' \in R \implies \mathrm{right}(t') \in R$; escape rank $e(Q)$ ordered by strictly decreasing max height $M(Q)$ gives $e(P') < e(Q)$): **100% Sound.**
    - Claim 2 (`Pin = T_1 \cup Merge(F) \cup Consts(R) \cup \{t_{\mathrm{birth}}(Q) \in R\}`, $|\mathrm{Pin}| \le 2^m + 3m$, left-child redirection $L(u) := r_{\Phi(\mathrm{left}(u))}$ preserves $h_{\mathrm{orig}}$ decrease and singleton uniqueness since $\alpha \in V_1 \implies t_{\mathrm{birth}}(\Phi(t^*_\alpha)) = t^*_\alpha \in T_1$, and all 5 cut invariants including **(V6)** via unique parent $v_{j+1}$ of $v_j \in R' \setminus \mathrm{Pin}$): **100% Sound.** (Note: $|W| \le (2^m + 3m)(2^m + 1) + 2^m + |\mathcal{A}|$ holds even for $m = 0$ and $\mathcal{A} = \emptyset$.)
  - **Sufficiency (Part II):**
    - Phase 1 topological evaluation + collision merging ($\mathcal{F}(t)$ union) + Phase 2 downward-rank closure (`Rounds M, ..., 1` strictly decreasing $e$) terminate finitely and satisfy `(C0)–(C7)+(C5R)` under arbitrary syntactic collisions (including two singletons colliding, Phase-2 arrows colliding into singletons, and multiple constant nodes colliding on the same atom $a$ — all clean-room verified). **100% Sound.**
    - **Defect 3a (tiny boundary typo, `PROOF.md` L277):** When $\mathcal{P}_{\mathrm{safe}}^{\to} = \emptyset$, $M = 0$ is not `< |\mathcal{P}_{\mathrm{safe}}^{\to}| = 0`; change `< |\mathcal{P}_{\mathrm{safe}}^{\to}|` to `\le \max(0, |\mathcal{P}_{\mathrm{safe}}^{\to}| - 1)`.
- **Main Theorem Complexity (§5, `PROOF.md` L308–313):**
  - Certificate size $O(m \cdot 4^m) = 2^{O(n^3)}$ and deterministic **(V1)–(V6)** verification in $\mathrm{poly}(n) \cdot 16^m = 2^{O(m)} = 2^{O(n^3)}$ are completely sound.
  - **Defect 3b (minor TM vs RAM factor, `PROOF.md` L308–312):** Clarify that on a multi-tape Turing machine, random bit lookup into an $m$-bit profile vector takes $O(m) = O(n^3)$ steps (so each `Allow` scan over $|\mathcal{D}| = O(n^3)$ constraints of arity $O(n)$ takes $O(n^7)$ TM steps, still $\mathrm{poly}(n) \cdot 16^m = 2^{O(n^3)}$).

---

## 3. Computational Verification Audit (`verify.py`)

- Raw `.venv/bin/python -B -W error -u targets/dudenhefner-1611.05672-rank1-nexptime/verify.py`: **exited `0`**, `AST_BAD: []`, `ALL SUITES PASS`.
- External AST check: `EXT_AST_BAD: []` (zero `float`, `complex`, `/`, `//`, `**`, `%`).
- `tools/gen_index.py` `parse_target_md`: parses cleanly (`status: candidate`, 5/5 IDs intact).
- Verified `verify.py` L1–2194: all 4 suites are non-tautological (`prove_no_certificate_exists` uses a mathematically exact downward-height well-foundedness fixed point proving 0 certificates of ANY size exist for all 8 UNSAT traps, and all 8 surgical single-condition `(V1)–(V6)` corruptions fail at their exact intended check).
- **Defect 4 (`PROOF.md` L321):** Replace hardcoded local absolute path `file:///Users/kolin/Documents/open-math/targets/dudenhefner-1611.05672-rank1-nexptime/verify.py` with relative `[verify.py](verify.py)`.

---

## 4. Blind 5-Front Literature, Novelty & Bibliography Audit

Executed independently via blind Flash helper `@duden-audit-lit` (killed after integration) + direct Pro inspection of `Linyxus/intersection-unification` and all 9 DOIs:

- **CRITICAL FINDING — Defect 1 (`Linyxus/intersection-unification`, 2026-10-04):**
  - Directly verified `https://github.com/Linyxus/intersection-unification` (Yichen Xu & Claude Opus 5.5, commit `5dcee2cbe8ff`, CI run `37201319655` green, Lean `v4.34.0` + Mathlib, axioms `[propext, Classical.choice, Quot.sound]`): `Intersection/Basic.lean` matches `def:subtyping` verbatim and `Resolution/Final.lean` proves `theorem Intersection.decidable : ComputablePred Unifiable` for **unrestricted-rank** BCD unification with a primitive-recursive **non-elementary tower** bound (`bigBound`, tower height $M = 2^{4^s+1}$).
  - **Does NOT affect novelty of `PROOF.md`'s Main Theorem:** Does not prove rank-1 decidability, does not prove `NEXPTIME` (non-elementary tower vs `NTIME(2^{O(n^3)})`), and does not cover closed-signature or $\omega$-free variants.
  - **DOES require fixing `PROOF.md` L19 (and `TARGET.md` L41, L63):** Remove *"remains open"* for unrestricted-rank decidability, cite `Linyxus/intersection-unification` (2026-10-04), and clearly state the distinction. *(Also note `Linyxus/intersection-unification` & `Linyxus/frontier-formal` are currently absent from `watch/` — we will recommend adding them to `watch/WATCHLIST.md` on final PASS!)*
- **Synonym-Shift Check (Set Constraints with Projections):** Charatonik–Pacholski (`FOCS 1994` / `JACM 2010`) solve arbitrary (possibly infinite) sets of trees; Charatonik–Talbot (`RTA 2002`) is atomic-only (no union/intersection, `PSPACE`); Gilleron–Tison–Tommasi, Aiken–Kozen–Vardi–Wimmers, Stefánsson, Bachmair–Ganzinger–Waldmann, Charatonik–Podelski, Su–Aiken–Niehren–Priesnitz–Treinen, Henglein–Rehof: **0 prior resolutions** of rank-1 BCD unification in `NEXPTIME` or finite-set right-only `(C5R)` + $|\alpha|=1$.
- **Citers & Registries:** All 9 identified citers (`XueCJO26`, `JiangCO25`, `TYPES 2023`, `TOCL 2021`, `2002.10803`, `BessaiRD19`, `LiquoriS19`, `1811.10815`, `1803.09660`), Dudenhefner's 2019 thesis OA text (`de290r-20108`), Palomar CC0 (3,732), Zenodo, HAL, `novelty_grep`, `isitsolved_watch`, arXiv, and GitHub checked: **0 resolutions of rank-1 `NEXPTIME`**.
- **Bibliography (`PROOF.md` §7):** All **9/9 references / 10/10 DOIs** directly verified exact via `doi.org` CSL-JSON / CrossRef / DataCite. *(Only `PROOF.md` L5 conflates Ref [1]'s *FSCD 2016* title with Ref [2]'s *LMCS 2017* title — Defect 2.)*
- **Residuals logged for Gate 3:** `OA filter=cites:` `429` (`W2496649003` 6 / `W3103518965` 8 / `W2962553641` 4 vs 9 distinct citers inspected), `S2 ARXIV:1611.05672` `429`, `DataCite` search `-1`, `GH search/repositories` `403` on 5/7 queries, `ACM DL` `403` (`CP10`/`XueCJO26`), `DBLP` `-1`, HexagonMath SPA.

---

## 5. Required Action List for `@attack-2` (Round 2)

1. **`PROOF.md` L19 & `TARGET.md` L41, L63:** Correct the outdated claim that unrestricted-rank BCD unification decidability *"remains open"*; cite **`Linyxus/intersection-unification`** (Yichen Xu & Claude Opus 5.5, GitHub, 2026-10-04, commit `5dcee2cbe8ff`, Lean `v4.34.0`-verified `Intersection.decidable` with non-elementary `towerBound`), clearly contrasting it with our rank-1 `NEXPTIME` (`NTIME(2^{O(n^3)})`) + closed-signature + $\omega$-free results. Also fix `sec:intro` L203 → `\begin{abstract}` L203.
2. **`PROOF.md` L5 & `TARGET.md` L18, L60:** Distinguish Ref [1]'s *FSCD 2016* title (*"The Intersection Type Unification Problem"*) from Ref [2]'s *LMCS 2017* title (*"The Algebraic Intersection Type Unification Problem"*), and clarify that `1611.05672v5` Section 7 L1266 conjectures the **`NEXPTIME` upper bound** while Dudenhefner 2019 thesis Conjecture 7 (p. 76) conjectures **decidability** of rank-1 unification.
3. **`PROOF.md` L277 & L308–312:** Change `M < |\mathcal{P}_{\mathrm{safe}}^{\to}|` on L277 to `M \le \max(0, |\mathcal{P}_{\mathrm{safe}}^{\to}| - 1)` (valid when $\mathcal{P}_{\mathrm{safe}}^{\to} = \emptyset$), and note the $O(m) = O(n^3)$ multi-tape TM bit-vector lookup factor inside the deterministic `poly(n) \cdot 16^m = 2^{O(m)} = 2^{O(n^3)}` verification bound on L308–312.
4. **`PROOF.md` L321:** Replace the hardcoded local `file:///Users/kolin/...` URL with the relative link `[verify.py](verify.py)`.

Leave `status: candidate` unchanged; ping `@audit-1` when ready for fast Round 2 re-verification!
