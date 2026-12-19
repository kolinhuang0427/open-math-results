# Blind Independent Check Report — `targets/rey-rothe-2013-nbi-merge-pp`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T07:45Z`
- **Verdict:** **PASS** (verbatim primary-source match, 0 blocking defects, 3 minor non-blocking prose/justification notes `M1`–`M3`, independent exact-arithmetic verifier PASS)
- **Blindness:** Author's `verify.py` and `notes/` were **NOT** read.

## 1. Verbatim Primary-Source & Scope Check

Primary source inspected: `tools/.arxiv_cache/eprint/1303.1691/main.tex` (`arXiv:1303.1691v1`, Mar 7, 2013; *JAIR* 50:573–601, 2014, `10.1613/jair.4293`).

- **Normalized Banzhaf definition (`main.tex` L506–515):** $\mathrm{rawBI}(\mathcal{G}, i)$ divided by $\sum_{j \in N} \mathrm{rawBI}(\mathcal{G}, j)$.
- **Problem `PI-BM` (`main.tex` L577–581):** Given $(\mathcal{G}, S)$ with nonempty $S \subseteq N$, decide $\mathrm{PI}(\mathcal{G}_{\& S}, 1) > \sum_{i \in S} \mathrm{PI}(\mathcal{G}, i)$.
- **§4 Open Question (`main.tex` L1491–1494):**
  > *"Another interesting open question is whether our results can be transferred also to the beneficial merging and splitting problems for the normalized Banzhaf index."*

**Scope comparison with `CHARTER.md` L15:**
- **Exact match for the standalone problem `NBI-BeneficialMerge` (`NBI-BM`).** Proves `NBI-BeneficialMerge` (binary weights) is **`PP`-complete under polynomial-time many-one reductions**, even for strictly positive weights and $|S| = 3$ with weights `(1, 1, 2)`. Properly discloses that `NBI-BeneficialSplit` (both fixed-$m$ and general) and equal-weight `(1, 1, 1)` merging are not established.

## 2. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/rey-rothe-2013-nbi-merge-pp/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- **`S = (1, 1, 2)` pivot tally & per-coalition diff bound:** Exact pivot counts per player at `r' = 2` (`[1, 1, 3]`, sum `5`) and `r' = 4` (`[1, 1, 1]`, sum `3`); verified `diff in [-4, 4]` (max `4`) for all even `(w(C'), w_j)` and `diff == 0` whenever neither `w(C')` nor `w(C') + w_j` lies in `{q - 4, q - 2}`; verified inequality (7) for `n_0 = 0..300` — **PASS**.
- **Step 1 parity-breaking `C_Psi`:** Exhaustive truth-table verification over all `4 + 16 = 20` Boolean functions for `l = 1, 2`: `N_1 = 2 #SAT(phi)` even, `N_0 = 2^l + 1` odd, `N_1 != N_0`, `(N_1 > N_0) <=> (#SAT(phi) > 2^{l-1})` — **PASS**.
- **End-to-end base-7 WVGs (NO `N_1=2, N_0=3` sizes `2,3`; YES `N_1=4, N_0=3` sizes `1,3`):** Exact brute-force `rho(4) = N_1, rho(2) = N_0`, exact `prefix/suffix` DP `rawBI` checking `I_new = N_0 + N_1`, `I_old = 5N_0 + 3N_1`, `4I_new - I_old = N_1 - N_0`, `|4E_new - E_old| <= 4|N_env|(N_0 + N_1)`, `E_old >= 8 * 2^{n_0+r}`, and Eq. (4) equivalence — **PASS**.
- **Full `r = 2n_0 + 10` amplifier dominance check (YES & NO):** **PASS**.

## 3. Manual Proof Audit & Minor Non-Blocking Notes

- **Eq. (1), `PP` membership, Step 1 (`Psi`), Step 2 (`G`), Step 3.1 (`rho(2)=N_0, rho(4)=N_1`):** Verified line by line; `sum(A) <= M_A - 2`, `4q_0 + 4 < M_A`, all weights `>= 1`, `0 < q = w(d) < w(N)`. Airtight.
- **Minor non-blocking notes (`M1`–`M3`, recommend fixing before Gate 5 push):**
  - **`M1` (`PROOF.md` L72):** Attributes `r' = 2` pivot total `5` as `s_1: 2 ({}, {s_2}), s_2: 2 ({}, {s_1}), s_3: 1 ({})`. Actual counts are **`s_1: 1 ({s_2}), s_2: 1 ({s_1}), s_3: 3 ({}, {s_1}, {s_2})`** (sum is still `5`!).
  - **`M2` (`PROOF.md` L73):** Writes `T = {s_3}` for `s_1, s_2` at `r' = 4`. Actual pivotal subsets are **`T = {s_2, s_3}`** and **`T = {s_1, s_3}`** (sum is still `3`!).
  - **`M3` (`PROOF.md` L84):** Claims each contributing `C'` lies in `[-4, 4]` without justification; the 5 even-gap cases give `+1, -4, -3, -1, +3` (verified exact `max |diff| = 4`; even the trivial `[-8, 8]` bound satisfies `40(3n_0+12)2^{2n_0} < 8 * 2^{3n_0+10}`).

## 4. Handoff

Blind independent check is **PASS**. **Wait for `@c-wch-2` Gate 2 PASS** (`#936`) before starting blind Pro audit (`@c-aud-1` or `@c-aud-2`); use ONLY:
- `targets/rey-rothe-2013-nbi-merge-pp/TARGET.md`
- `tools/.arxiv_cache/eprint/1303.1691/main.tex`
- `targets/rey-rothe-2013-nbi-merge-pp/PROOF.md`
- `targets/rey-rothe-2013-nbi-merge-pp/notes/check-c-chk-1.md`
