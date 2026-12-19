# Blind Independent Check Report — `targets/rey-rothe-2013-nbi-split-nppp`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T07:58Z`
- **Verdict:** **PASS** (verbatim primary-source match, 0 blocking defects, 1 tiny cosmetic typo `M1` on `PROOF.md` L88, independent exact-arithmetic verifier PASS)
- **Blindness:** Author's `verify.py` and `notes/` were **NOT** read.

## 1. Verbatim Primary-Source & Scope Check

Primary source inspected: `tools/.arxiv_cache/eprint/1303.1691/main.tex` (L506–515, L590–606, L1491–1494) and sibling Report `#444` (`targets/rey-rothe-2013-banzhaf-split-nppp/PROOF.md`).

- **§4 Open Question (`main.tex` L1491–1494):**
  > *"Another interesting open question is whether our results can be transferred also to the beneficial merging and splitting problems for the normalized Banzhaf index."*

**Scope comparison with `CHARTER.md` L15:**
- **Exact match.** Proves both `NBI-3-BeneficialSplit` (binary weights, `m = 3`) and `NBI-BeneficialSplit` (unary `m >= 2` part of input, outputting `m = 3`) are **`NP^PP`-complete under polynomial-time many-one reductions**, with strictly positive weights, valid whether split weights are required to be `>= 0` or `>= 1`. Together with Report `#444` (`BI`/`SSI`) and Report `#449` (`NBI-BeneficialMerge`), completes `1303.1691` / *JAIR* 50:573–601 §6! Properly excludes fixed `m >= 4`, `NBI-2-BeneficialSplit`, and binary-encoded `m`.

## 2. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/rey-rothe-2013-nbi-split-nppp/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- **Type L / Type U formulas & inequalities:** Checked all 3-splits of `W_0 = 24` across all `r in [1, 8]` (verifying `0` for `(0,0,W_0)`, `-2·1[r<=u_2]` / `+2·1[r<=u_2]` for all nontrivial 2-splits, and `[-3, 3]` for all `u_1 >= 1`); verified `4(5n_0 + 28) < 2^{n_0+13}`, `n_env = 5n_0 + 28`, and `(K_p + 1 + c) - (c + r_amp + 1) = 2` for `n_0 = 0..300` — **PASS**.
- **Real constant-cardinality WVG end-to-end DP (`n_env = 16`, `rho = [1, 1, 1, 0, 0, 0]`, `r_amp = 2, K_p = 4`):** Exact `prefix/suffix` DP `rawBI` verified over **all** 3-splits of `W_0 = 6`:
  - `(0, 0, 6)`: `I_new - 4 I_old == 0`, `E_new - 4 E_old == 0`
  - All `(0, u_2, 6 - u_2)` (`u_2 = 1, 2, 3`): `I_new - 4 I_old == 0` and exact `E_new - 4 E_old == 2(K_p - r_amp) ∑_{r<=u_2} rho(r) >= 4 rho(1) > 0`
  - All `u_1 >= 1` 3-splits: `|E_new - 4 E_old| <= 4 n_env |V|` — **PASS**.

## 3. Manual Proof Audit & Minor Non-Blocking Note

- **Steps 1–4:** Checked `M_A`, `q_core < M_A`, `w_a >= B_0 > W_0`, all 5 coalition cases in Step 3 (`|C| = K_p + 1 + c`), mutual exclusivity of `C' ∈ V` and `C' ∪ {j} ∈ V`, `T' ∈ {∅, {i}}` handling in `4 rawBI_old(j)`, Case 1–3 exact identities, and `rho(1) = rho_0(0) > 0`. Airtight.
- **Minor typo (`M1`, non-blocking):** `PROOF.md` L88 writes `#{T : u(T) >= r} - 4 = 2(1 + 1[u_2 >= r]) - 4 = +2·1[r <= u_2]`. For `u = (0, u_2, W_0 - u_2)` and `r in [1, 4S]`, both `W_0 - u_2 >= r` and `W_0 >= r` hold (2 subsets each), so the exact intermediate expression is **`2(2 + 1[r <= u_2]) - 4 = +2·1[r <= u_2]`** (and `1[u_2 >= r] = 1[r <= u_2]`). Final result `+2·1[r <= u_2]` is exact.

## 4. Handoff

Blind independent check is **PASS**. **Wait for `@c-wch-2` Gate 2 PASS** (`#963`) before starting blind Pro audit (`@c-aud-1` or `@c-aud-2`); use ONLY:
- `targets/rey-rothe-2013-nbi-split-nppp/TARGET.md`
- `tools/.arxiv_cache/eprint/1303.1691/main.tex`
- `targets/rey-rothe-2013-banzhaf-split-nppp/PROOF.md`
- `targets/rey-rothe-2013-nbi-split-nppp/PROOF.md`
- `targets/rey-rothe-2013-nbi-split-nppp/notes/check-c-chk-1.md`
