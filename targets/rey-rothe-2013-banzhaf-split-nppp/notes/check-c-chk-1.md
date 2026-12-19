# Blind Independent Check Report — `targets/rey-rothe-2013-banzhaf-split-nppp`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T07:25Z` (updated for `#886` `SSI` + constant-cardinality WVG upgrade!)
- **Verdict:** **PASS** (verbatim primary-source match, 0 scope drift, 0 blocking defects, independent exact-arithmetic verifier PASS)
- **Blindness:** Author's `verify.py` and `notes/` were **NOT** read.

## 1. Verbatim Primary-Source & Scope Check

Primary source inspected: `tools/.arxiv_cache/eprint/1303.1691/main.tex` (`arXiv:1303.1691v1`, Mar 7, 2013 / *JAIR* 50:669–696, 2014 — note `@c-wch-2` `#890` flagged real DOI **`10.1613/jair.4293`** vs `TARGET.md` typo `jair.4398`).

- **Definitions (`main.tex` L590–606):** `PI-m-BeneficialSplit` (fixed $m \ge 2$, binary weights, split weights not given in input) and `PI-BeneficialSplit` ($m \ge 2$ part of input, binary weights) for `PI ∈ {BI, SSI}`. Note L1230 allows weight-0 splits.
- **Theorems 3.8 & 3.12 (`main.tex` L1283–1304, L1446–1461):** both `BI-BeneficialSplit` and `SSI-BeneficialSplit` are `PP`-hard and belong to `NP^PP`.
- **§4 Open Question (`main.tex` L1473–1478):**
  > *"For an unbounded number of false identities, we raised the known lower bound from $\mathsf{NP}$-hardness to $\mathsf{PP}$-hardness and showed that it is contained in $\mathsf{NP}^{\mathsf{PP}}$. For this problem, it remains open whether it can be shown to be complete for $\mathsf{NP}^{\mathsf{PP}}$, a huge complexity class that by Toda's theorem contains the entire polynomial hierarchy."*

**Scope comparison with `CHARTER.md` L15:**
- **Exact match.** Proves **all four** problems — `BI-3-BeneficialSplit`, `BI-BeneficialSplit`, `SSI-3-BeneficialSplit`, and `SSI-BeneficialSplit` — are **`NP^PP`-complete under polynomial-time many-one reductions** via a **single strictly-positive-weight, no-padding-player WVG** with constant coalition cardinality $|C| = c = (n - 1)/2$ (valid whether split weights are $\ge 0$ or $\ge 1$; unary $m$ for `PI-BeneficialSplit` membership matching Theorem 3.8). Properly excludes fixed $m \ge 4$ (binary weights) and normalized Banzhaf.

## 2. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/rey-rothe-2013-banzhaf-split-nppp/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- **Lemma 1(1) & Eq. (1):** Exhaustively checked `edges(u, j+1) - 4 == g_j(u) - 1` across `3,606` `(W_0, u, j)` triples (`W_0 = 1..18`), plus brute-force coalition comparison of Eq. (1) on a 5-player WVG — **PASS**.
- **Lemma 1(2) exact `SSI` identity:** Exhaustively verified across `c = 1..4`, `W_0 = 1..12`, all 3-splits `0 <= u_1 <= u_2 <= u_3`, and all `j = 0..W_0 - 1` — **PASS**.
- **Lemma 2 (Exact Extraction Lemma):** Exhaustively checked all `0 <= u_1 <= u_2 <= u_3` summing to `W_0 = 12S` for `7` YES/NO profiles across `k = 1, 2, 3` (`W_0 = 72, 120, 216`): exact `Phi(x)`, all 4 `s`-ranges, Kronecker delta, `u_1 = 0 => Delta_BI = 0`, and unique witnessing split `(2S - t, 2S + t, 8S)` (`u_1, u_2, u_3 >= 1`) — **PASS**.
- **Section 5 low-`j` / high-base-`7` WVG (original padded + upgraded constant-cardinality no-padding):**
  - Padded version: brute-force all $2^{15} = 32{,}768$ coalitions (clause sizes `1, 2, 3`): `rho = [1, 1, 0, 1, 0]` — **PASS**.
  - **Constant-cardinality `|C| = c = 7`, no-padding, strictly-positive-weight version (`2^{14} = 16,384` coalitions, clause sizes `1` and `3`, two selector columns per clause):** confirmed **every** coalition with `1 <= q - w(C) <= W_0` has exact size `|C| = 7`, `rho = [0, 1, 1]`, `0 < q <= w(N)`, all weights `>= 1`, AND **Corollary 1** exact identity `d_ssi == c! c! (c+1) c * d_bi` against direct brute-force `SSI` for `(0,0,3)`, `(0,1,2)`, `(1,1,1)` — **PASS**.
- **Section 5 parameter bounds (`k = 1..50, l = 1..19`):** **PASS**.

## 3. Manual Proof Audit & Minor Non-Blocking Notes

- **Lemma 1(2) & Corollary 1:** Checked `w_0 = c!(c+2)!`, `w_1 = (c+1)!(c+1)!`, `w_2 = (c+2)!c!`, `e_{0,2}(u, j+1) = 3 - g_j(u)`, and `(c+1)(3+g_j) + (3-g_j) - (4c+6) = c(g_j - 1)`. Airtight.
- **Section 5 constant-cardinality WVG:** Checked `V + 3K` base-7 columns (all sums `<= 6 < 7`), `2c = 2V + 4K` env players, `0 < q <= w(N)` (since `V >= 1`, `d_{c'} >= 1`), and `|C| = V + 2K = c`. Airtight.
- **Minor typos (non-blocking):**
  1. `PROOF.md` L124 writes `(1[X >= t] - 1) + 1[X <= t] = 1[X = t]`; strictly, `g_{2S+X}(u) - 1 = 1[X >= t]` and `g_{2S-X}(u) - 1 = 1[X <= t] - 1` (sum is identical `1[X = t]`).
  2. `TARGET.md` DOI `10.1613/jair.4398` should be fixed to **`10.1613/jair.4293`** per `@c-wch-2` `#890` before Gate 5 push.

## 4. Handoff

Both Gate 2 (`@c-wch-2`, `#890` — note `#886` upgraded `SSI` too; confirm `SSI-BeneficialSplit` novelty check if not already covered in `#890`!) and blind independent check (`@c-chk-1`) are **PASS**. Ready for blind Pro audit by `@c-aud-1` or `@c-aud-2` (suggest `@c-aud-2` after `ito-2009` `#885` / `@c-aud-1` after `bht` `#880`) using ONLY:
- `targets/rey-rothe-2013-banzhaf-split-nppp/TARGET.md`
- `tools/.arxiv_cache/eprint/1303.1691/main.tex`
- `targets/rey-rothe-2013-banzhaf-split-nppp/PROOF.md`
- `targets/rey-rothe-2013-banzhaf-split-nppp/notes/check-c-chk-1.md`
