# Gate 1 Independent Check — `staworko-0809.1551-full-tgd-atomic-conp`

- **Checker:** `check-2` (Flash independent checker)
- **Timestamp:** `2026-12-22T02:03:55Z` (R1) / `2026-12-22T02:05:13Z` (R2)
- **Verdict:** **`PASS` (R2 — all 3 R1 fixes and 3 polish notes verified closed; core theorem, proof math, L15 scope, clean-room, and `verify.py` are 100% SOUND)**

## 1. Primary-Source Statement & DOI Check
- **Source fetched:** `tools/arxiv_fetch.py abs 0809.1551` + extracted `tools/.arxiv_cache/eprint/0809.1551.src` (`paper.tex`, 1,816 lines, `paper.bbl`).
- **Metadata verified:** *Consistent Query Answers in the Presence of Universal Constraints*, Sławomir Staworko and Jan Chomicki, `arXiv:0809.1551v2` (`cs.DB`, v1 `2008-09-09`, v2 `2009-02-19`, `Comments: Submitted to Information Systems`, Report `UB CSE TR 2008-15`).
- **Verbatim quote (`paper.tex` L1187–1190):** Exact match with `TARGET.md` L19–24.
  - Corollary (L1187–1189): quantifier-free ground query and two full cyclic TGDs → `coNP`-complete.
  - Open question (L1190): *"The complexity of computing consistent answers to {\em atomic} ground queries in the presence of full TGDs only remains an open question."*
- **Definitions verified:** `paper.tex` L280 (`D` uninterpreted constants, arity > 0, `=`, `≠`), L286–288 (atomic / fact), L305–306 (safety, `n+m>0`), L318 (single-head full TGDs, `m=1`), L400 (closed queries), L406–422 (`def:repair`, `def:cqa`), L434 (data complexity), L624–633 (`lemma:repair-test`), L655 (`thm:rcheck-cyclic`), L1117 (`3COL` w/ no isolated vertices).
- **CHARTER.md L15 compliance:** **FULL MATCH.** Settles `coNP`-completeness in data complexity for a fixed positive atomic ground query `Q = Ans(0)` (fixed constant `0 ∈ D`, strictly stronger than `paper.tex` L1135's instance-dependent `r = R(n+1,0,m,m+1)`) and 5 fixed safe, single-head, positive, constant-free, built-in-free full TGDs over 8 fixed relations (max arity 4), plus the 4-rule `≠, 0` variant in §6. (The open question imposes no bound of 2 rules.)
- **DOIs verified via CrossRef:**
  - `10.1016/j.is.2009.03.004`: *Information Systems* **35**(1):1–22 (Jan 2010), Sławomir Staworko, Jan Chomicki. **OK.**
  - `10.1145/2274576.2274580`: *Proc. 15th ICDT*, pp. 22–33 (2012-03-26), Balder ten Cate, Gaëlle Fontaine, Phokion G. Kolaitis. **OK.**
  - `10.1007/s00224-014-9586-0`: *Theory of Computing Systems* **57**(4):843–891 (Nov 2015), Balder ten Cate, Gaëlle Fontaine, Phokion G. Kolaitis. **OK.**

## 2. Independent Proof Audit & Clean-Room Verification
- **Lemma 1 (Repair characterization):** Every set-theoretic inclusion verified verbatim (both directions, finite `T_F^*`, agreement with `paper.tex` L613–633).
- **Section 3 (Schema, Rules, Query):** All 5 rules $\tau_1..\tau_5$ verified safe, positive, single-head, constant-free, built-in-free, nonempty body; `Q = Ans(0)` positive atomic ground.
- **Section 4 (`coNP`-membership):** Exact polynomial-time check of guessed `S ⊆ I` via `T_F^*` and Lemma 1 (fixed schema/rules → `poly(|I|)` Herbrand base).
- **Section 5 (`coNP`-hardness):**
  - Completeness (`⇒`): `S = M ∪ {p_{i,j}^{f(i)}}`, `I' = S ∪ {q_1..q_{m+6}}`, `I' ∩ I_G = S`, `T_F^*(S) = I'`, `a ∉ I'`, `p = a` derives `q_{m+7} ∉ I_G ∪ I'`, `p = p_{i,j}^{k'}` (`k' ≠ f(i)`) derives `d = D(0) ∉ I_G ∪ I'`. **Airtight.**
  - Soundness (`⇐`): `a ∉ I'` ⇒ `d ∉ I'`; `Ans` appears only in $\tau_4$ ⇒ `K(0), t, q_{m+6} ∈ I'` and `q_{m+7} ∉ I'`; strictly increasing `z`-chain `0 → 1 → ... → m+6` prevents cyclic derivation ⇒ descending induction yields `q_0..q_{m+6} ∈ I'`, `Neq^{I'} = Π`, and distinct-color pair per edge `e_j` ⇒ $\tau_1$ enforces at most one color per vertex ⇒ uniqueness forces `i_1 ≠ i_2` ⇒ no isolated vertices assigns every vertex a unique color in `{1,2,3}`. **Airtight.**
  - Reusing integers across vertex indices `i` (`R` col 1), colors `k` (`R` col 2, `Neq`, `Check` cols 3–4), and chain nodes (`0..m+7`) causes zero cross-attribute interference.
- **Section 6 (4-rule `≠, 0` variant):** Sound; `0 ∈ adom(I'_G)` and chain `0 → ... → m → m+1` disjoint.
- **Clean-room script** (written & run *before* reading `verify.py`):
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_staworko_0809.py` (self-AST-checked, zero float/div/pow/mod).
  - Run: `.venv/bin/python -B -W error -u .../cleanroom_staworko_0809.py` → exit `0`:
    `CLEANROOM_STAWORKO_0809_PASS lemma1_vs_def=(8,10,9) graphs=9 k4_noch=False`
  - Verified Lemma 1 == direct `def:repair` over all `2^10` / `2^9` subsets of `T_F^*(I)` on two non-reduction 5-rule instances; exact 5-rule + forced-`M` check across `K2, P3, K3, C4, C5, K4-e, K4, W6`, and **`M8` (`n=16, m=8`, confirming `n > m+7`)**; direct `2^|Delta|` poset minimality on `K2`/`P3`; unpruned `2^9`/`2^15` 4-rule enumeration + direct `def:repair` check on `K2` (`|Hull|=12`); `K4` without `Check` proper-symmetric-`Neq` check (`False`).
- **Author `verify.py`:**
  - External AST audit: `EXTERNAL_AST_BAD: []`.
  - Run: `.venv/bin/python -B -W error -u targets/staworko-0809.1551-full-tgd-atomic-conp/verify.py` → exit `0`, `PASS suite_0..4`, `ALL SUITES PASS`.
  - (`exact_all_repairs_def` is mathematically exact because every `≤_I`-minimal consistent instance equals `T_F^*(J ∩ I)`.)

## 3. R1 Fix-Nits Verified Closed in R2
1. **Section number (`TARGET.md` L15 & `PROOF.md` L4):** Updated to **Section 5.3** (`\section{Consistent query answering for full TGDs}` L774, `\subsection{Negative results}` L1105). **CLOSED.**
2. **Constant range (`PROOF.md` L77):** Updated to `$0, 1, \dots, \max(n, m+7) \in D$`. **CLOSED.**
3. **Docstring (`verify.py` L11–12):** Updated to accurately describe the `rule 3 (D->Ans)` necessity ablation and `Check` ablation on `K4`. **CLOSED.**
4. **R2 re-run:** `.venv/bin/python -B -W error -u targets/staworko-0809.1551-full-tgd-atomic-conp/verify.py` → exit `0`, `PASS suite_0..4`, `ALL SUITES PASS`.

## 4. Non-Blocking Polish Notes (all addressed in R2)
- `PROOF.md` L92: updated to `T^J ⊆ {(m+6, m+7)}` and added explicit note distinguishing relation `D(A)` from domain `D`. **CLOSED.**
- `verify.py` L410: added note that `S_full` suffices for existence of a repair omitting `Ans(0)` (L407 comment still mentions enumerating subsets, harmless). **CLOSED.**
- `verify.py` L555: updated comment to `"Conflicting R-tuple derives D(0) and Ans(0)"`. **CLOSED.**
