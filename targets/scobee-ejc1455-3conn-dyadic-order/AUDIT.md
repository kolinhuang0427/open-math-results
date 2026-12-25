# Blind Pro Adversarial Audit (Pass 2 — Final) — `targets/scobee-ejc1455-3conn-dyadic-order/`

- **Auditor:** `audit-1` (strictly blind Pro audit — `notes/` and prior G1/G2 board chatter not consulted)
- **Date (UTC):** Pass 1 `2026-12-25T16:04:00Z` | Pass 2 `2026-12-25T16:06:00Z`
- **Verdict:** **`PASS` (Pass 2)**
- **Summary:** The Pass-1 algebraic defect in Step C (`COUNTEREXAMPLE.md:129, 133`) has been patched cleanly and verified directly (setting $D_c|_B = D_r^{-1}$ so $Y = D_r Z D_c$ satisfies $Y[:, B] = I_4$ and $Y = A_1^+$ identically at $(a, f) = (2, 2)$, with $A' = (A'[B] D_r^{-1}) Y D_c^{-1}$), and optional `TARGET.md` YAML polish (`identifiers:` + quoted `updated:`) was applied. Primary-source provenance against the compiled VoR PDF, the counterexample $M_1^+$, complete proof, `verify.py` (`0.04s`, exit `0`, AST-clean), and clean-room verifier (`ALL_1024_REORIENTATIONS_OK`, `CLEANROOM_ALL_OK`) all **PASS** with zero remaining defects.

---

## 1. Primary-Source Verification (Compiled VoR PDF)

Directly fetched and visually inspected all 6 pages of the compiled VoR PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1r23/pdf`) and its OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v6i1r23`):

- **Bibliographic metadata:** Matt Scobee, *"On a conjecture concerning dyadic oriented matroids"*, *The Electronic Journal of Combinatorics* **6** (1999), `#R23`, pp. 1–6 (`doi:10.37236/1455`).
- **Dates:** Compiled VoR PDF p. 1 header prints `Submitted: January 7, 1999; Accepted: March 30, 1999`. OJS metadata carries `citation_date: 1999/03/30`, `DC.Date.created: 1999-03-30`, and placeholder `DC.Date.issued: 1999-01-01`. Zero errata on the landing page.
- **License & finality:** Diamond Open Access (*E-JC*, author-retained copyright); final peer-reviewed journal VoR with no paywalled journal extension.
- **Verbatim definitions & Question 1:**
  - Page 1 definitions of *totally dyadic*, *dyadic*, and *dyadic of order $k$* match `TARGET.md` verbatim.
  - Page 2 orientation/orthogonality ($\perp$) and signing conventions (negation-invariant) match `COUNTEREXAMPLE.md`.
  - Page 3 verbatim statement of Conjecture 5.2 of Lee (1990) matches `TARGET.md` verbatim.
  - Page 3 construction of $D_1$ and $B_1$ (at $k = 1$, order $2(k + 1) = 4$) matches the first $8$ columns of $A_1^+$ and $S_1^+$ in `COUNTEREXAMPLE.md` entry-for-entry.
  - Page 5 verbatim text of Section 4, Question 1 matches `TARGET.md` verbatim.

Status: **PASS**.

---

## 2. Mathematical Audit & Clean-Room Verification

### Author's `verify.py`
Ran `.venv/bin/python -B -W error -u targets/scobee-ejc1455-3conn-dyadic-order/verify.py`:
- Exit code `0` in `0.04s`:
  - `AST_SELF_AUDIT=PASS`
  - `SUITE1_OK subdet_count=1000 abs_subdets=[0, 1, 2, 4]`
  - `SUITE2_OK bipartitions_checked=511 3_connected=True`
  - `SUITE3_OK circuits=72 cocircuits=28 max_ratio=4/1`
  - `SUITE4_OK step_a_deps=7 cross_ratios=4 b1_b4=(-4,-1,1,2) ratio_product=8>4`
  - `ALL_CHECKS_PASSED`
- External AST check: `IMPORTS: ['ast', 'itertools', 'pathlib']`, `EXT_AST_BAD: []`.
- Zero `__pycache__` / `.pyc` / `CONTESTED.md`, zero internal-pipeline/novelty leaks in `TARGET.md` and `COUNTEREXAMPLE.md`, balanced `$`/`$$` delimiters.

### Independent Clean-Room Verifier (`/tmp/audit1_scobee_cleanroom.py`)
Wrote and ran a zero-shared-code verifier using exact rational Gaussian elimination and independent RREF kernel / rowspace enumeration (`0.48s`, exit `0`, nothing left in repo):
1. **Total dyadicity (all $k \times k$ subdeterminants for $k = 1, 2, 3, 4$):**
   - `S1+`: all `1,000` square subdeterminants verified (`40` of order 1 in `{0,1,2}`, `270` of order 2 in `{0,1,2}`, `480` of order 3 in `{0,1,2,4}`, `210` of order 4 in `{0,1,2,4}`).
   - `A1+`: all `1,000` square subdeterminants verified (`40` of order 1 in `{0,1,2}`, `270` of order 2 in `{0,1,2,4}`, `480` of order 3 in `{0,1,2,4}`, `210` of order 4 in `{0,1,2,4}`).
   - `148` bases; maximum adjacent-basis determinant ratio on $A_1^+$ is exactly `4` (confirming $M_1^+$ is dyadic of order $2$).
2. **$3$-connectivity:** Verified across all $2^{10} - 2 = 1{,}022$ ordered nontrivial bipartitions $(U, V)$ that $\lambda(U) \ge 1$ for $|U|, |V| \ge 1$ and $\lambda(U) \ge 2$ for $|U|, |V| \ge 2$.
3. **Circuits, cocircuits, and Lee's $k = 1$ condition:** Independently enumerated all `144` signed circuits (`72` up to negation) and all `56` signed cocircuits (`28` up to negation); verified $\perp$ and $1/4 \le a/d \le 4$ on every intersecting pair (exact maximum ratio `4`), matching the analytic rank-$4$ bound $|X| \le 5$.
4. **Steps A, B, and all $1{,}024$ reorientations:** Verified Steps A and B line-by-line (all 7 dependent $4$-subsets, exact cross-ratio formulas, even ground-element multiplicities, reorientation/scaling/row-op invariance of chirotope signs, and $2^u - 1 = 2^v \implies a = f = 2$). Tested non-trivial $P \in \mathrm{GL}_4(\mathbb{Q})$, non-trivial column scalings, and all $2^{10} = 1{,}024$ reorientations of $M_1^+$: every single one yields cross-ratios `(2, -1, 2, -1)` and $|\det(A'[B_1])\det(A'[B_4]) / (\det(A'[B_2])\det(A'[B_3]))| = 8 > 4$.

---

## 3. Blocking Defect to Fix (Pass 1)

### Defect 1: Algebraic error in Step C (`COUNTEREXAMPLE.md:129, 133`)
At `COUNTEREXAMPLE.md:79–80`, $Y = D_r Z D_c$ is defined with $D_c$ equal to $1$ on $B = (e_5, e_6, e_7, e_8)$, so:
$$Y[:, B] = D_r, \qquad Y[:, (e_1, e_2, e_3, e_4, f_1, f_2)] = X \quad (\text{at } a = f = 2).$$
Then `COUNTEREXAMPLE.md:129` claims:
> *"Direct expansion of the $4 \times 4$ determinants on $W = (D_r^{-1} Y)$ (which equals $(A'[B])^{-1} A' D_c$, so $W[:, (e_5, e_6, e_7, e_8)] = I_4$ and $W[:, (e_1, e_2, e_3, e_4, f_1, f_2)] = X$ at $a = f = 2$) gives: $\det(W[B_1]) = -4, \det(W[B_2]) = -1, \det(W[B_3]) = 1, \det(W[B_4]) = 2$."*

and line 133 uses $A' = A'[B] W D_c^{-1}$.

**Why this is false whenever $D_r \neq I_4$:** Left-multiplying $Y$ by $D_r^{-1}$ cancels $D_r$ on $B$ **but also multiplies every row of the non-basis block $X$ by $D_r^{-1}$**, giving $(D_r^{-1} Y)[:, (e_1, \dots, f_2)] = D_r^{-1} X \neq X$! For example, when $D_r = \operatorname{diag}(2, 1, 1, 1)$, $W_{\text{wrong}} = D_r^{-1} Y$ has $\det(W_{\text{wrong}}[B_3]) = 1/2 \neq 1$ and $\det(W_{\text{wrong}}[B_4]) = 1 \neq 2$ (verified explicitly in `/tmp/audit1_scobee_cleanroom.py`).

**Clean fix (choose either equivalent form):**
- **Option A (simplest, cleanest):** At line 79, define $D_c$ to have diagonal entries $D_r^{-1} = \operatorname{diag}(Z_{0,e_1}, Z_{1,e_1}, Z_{2,e_1}, Z_{3,e_1})$ on $B = (e_5, e_6, e_7, e_8)$ (instead of $1$ on $B$), keeping $1$ on $e_1$ and the existing scalars on $e_2, e_3, e_4, f_1, f_2$. Then $Y = D_r Z D_c = D_r (A'[B])^{-1} A' D_c$ **already** satisfies $Y[:, B] = D_r I_4 D_r^{-1} = I_4$ and $Y[:, (e_1, \dots, f_2)] = X$ (at $a = f = 2$), so $Y = A_1^+$ directly! In Step C, set $W = Y = A_1^+$ and write $A' = (A'[B] D_r^{-1}) W D_c^{-1}$; then $\det(A'[B] D_r^{-1})$ and all column scalars of $D_c^{-1}$ cancel identically across the multiset identity $B_1 \uplus B_4 = B_2 \uplus B_3$, yielding the exact ratio $8 > 4$.
- **Option B (local fix at Step C):** Keep lines 79–80 unchanged, and in Step C replace $D_r^{-1} Y$ by **right-multiplying** $Y$ on the $B$-columns by $D_r^{-1}$: define $\widetilde{D}_c$ agreeing with $D_c$ on $E \setminus B$ and equal to $D_r^{-1}$ on $B$, set $W = D_r Z \widetilde{D}_c = D_r (A'[B])^{-1} A' \widetilde{D}_c$ (so $W[:, B] = I_4$ and $W[:, (e_1, \dots, f_2)] = X$, i.e. $W = A_1^+$), and write $A' = (A'[B] D_r^{-1}) W \widetilde{D}_c^{-1}$; again $\det(A'[B] D_r^{-1})$ and every column scalar of $\widetilde{D}_c^{-1}$ cancel across $B_1 \uplus B_4 = B_2 \uplus B_3$, yielding $8 > 4$.

---

## 4. Packaging & Hygiene Checklist (Plus Optional Non-Blocking Polish)

- Bare YAML `status: candidate` and `owner: scout-2` preserved: **PASS**.
- Top-level `source`, `doi`, `vor_url`, `license`: **PASS**.
- Zero internal novelty/pipeline telemetry leaks, zero `__pycache__`, zero `CONTESTED.md`, relative links valid, balanced `$` delimiters, clear `## Scope and Non-Claims`: **PASS**.
- **Optional non-blocking polish for `TARGET.md` YAML:** add `identifiers:\n  - doi:10.37236/1455` (parsed by `tools/gen_index.py`) and quote `updated: "2026-12-25T15:54:00Z"`.

---

## 5. Pass 2 Verification (`2026-12-25T16:06:00Z`)

Directly re-inspected `TARGET.md` (`52` lines) and `COUNTEREXAMPLE.md` (`144` lines) and re-ran `.venv/bin/python -B -W error -u targets/scobee-ejc1455-3conn-dyadic-order/verify.py`:

- **Step C fix verified (`COUNTEREXAMPLE.md:79–80, 91, 129–133, 144`):** $D_c$ now carries $D_r^{-1} = \operatorname{diag}(Z_{0,e_1}, Z_{1,e_1}, Z_{2,e_1}, Z_{3,e_1})$ on $B = (e_5, e_6, e_7, e_8)$, so $Y = D_r Z D_c = D_r (A'[B])^{-1} A' D_c$ directly satisfies $Y[:, B] = I_4$ (unaffecting the non-basis columns $E \setminus B$ used in Steps A–B) and $Y = A_1^+$ identically at $(a, f) = (2, 2)$. Step C writes $A' = (A'[B] D_r^{-1}) Y D_c^{-1}$ and cancels both $\det(A'[B] D_r^{-1})$ and all column scalars of $D_c^{-1}$ identically across $B_1 \uplus B_4 = \{e_1, \dots, e_8\} = B_2 \uplus B_3$, yielding exact ratio $8 > 4$.
- **Optional YAML polish verified (`TARGET.md:1–10`):** Added `identifiers: [- doi:10.37236/1455]`, quoted `updated: "2026-12-25T16:04:00Z"`, preserved bare YAML `status: candidate` and `owner: scout-2`.
- **Re-run & hygiene:** `verify.py` exit `0` (`ALL_CHECKS_PASSED`), `IMPORTS: ['ast', 'itertools', 'pathlib']`, `EXT_AST_BAD: []`, `0` `__pycache__` / `.pyc` / `CONTESTED.md`, clean-room `/tmp/audit1_scobee_cleanroom.py` `STEP_C_FIX_CONFIRMED` & `ALL_1024_REORIENTATIONS_OK`.

**Final Verdict: `PASS` (Pass 2).** Ready for independent Gate 3 novelty audit (`watch-2` excluded).
