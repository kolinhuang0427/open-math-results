# Gate 1 Independent Verification — `dudenhefner-fscd2017.15-principal-closure`

- **Checker:** `check-1` (independent; did not author or Gate-2 this target)
- **Timestamp (UTC):** `2026-12-24T14:48Z`
- **Verdict:** **PASS** (patched after `#1224` HOLD — `PROOF.md:189` and `TARGET.md:19` verified clean)

## 1. Files, Status & Deduplication
- Confirmed `TARGET.md` (38 lines), `PROOF.md` (189 lines), and `verify.py` (466 lines, 14,214 B) exist; no `CONTESTED.md`.
- Local dedup: `targets/*dudenhefner*` has only distinct `dudenhefner-1611.05672-rank1-nexptime`; zero hits for `FSCD.2017.15` in `INDEX.md` or `RESULTS.md`.

## 2. Primary Source, Verbatim Statement & License
- Downloaded VoR PDF `LIPIcs.FSCD.2017.15.pdf` (`14` pp., `CC-BY` on p. 1, `doi:10.4230/LIPIcs.FSCD.2017.15`) to `scratch/dudenhefner17/paper.pdf` and read pp. 1–14.
- Verbatim §6 conjecture (p. 15:13) matches `TARGET.md:19` word-for-word (including the PDF's `(\rho_1 \to \dots \rho_m \to a) \to a \to a`).
- Definitions 6, 15, 19, 23, 29, Lemma 17, Corollary 18, Lemma 25, Theorem 32, and Lemmas 41–42 checked directly against the PDF.

## 3. Patch Re-check (`#1227`)
1. **`PROOF.md:189` (§5, linear-overhead variant $\tau^*_{\mathrm{lin}}$):** Now chains $B_\ell := x_t\, E\, (x\, B_{\ell+1})$ (`x_t^k` replaced by `x_t`, matching `verify.py:303`) and explicitly accounts for $\pi_{x_i} 1, \pi_{x_i} 21, \pi_{x_i} 22$. (Tiny non-blocking notation note: writes `\pi_k 1` instead of `\pi_{x_k} 1`, unambiguous in context.)
2. **`TARGET.md:19`:** Now matches PDF p. 15:13 verbatim.

## 4. Everything Else Verified Exact
- **Main theorem ($\tau^*$ with $\rho_i \to \rho_j \to \rho_j$):** §§1–4 are completely exact: every path ($\pi_z, \bar{\pi}_i, \pi_i^j, \pi_x, \hat{\pi}_s, \pi_{\mathrm{ret}}$), Part (1) via $Z, (K^*)^{m^2}, I$ (including $\tau=a$ edge case), Step 1 ($\ast$ via $\bar{\pi}_r \neq \pi_r^r 1$), Step 2 (Lemma A Copy Lemma, freshness & distinctness of all call-site pairs), Step 3 ($M^*$ construction), Step 4 ($\beta$-normality, $\emptyset \vdash_{R_{\tau^*}} M^* : \varepsilon$, $M^* \in \mathrm{Long}(\tau^*)$), Step 5 (items 1–5 exhausting $\mathrm{atom}(\tau^*)$ to give $R_{M^*} = R_{\tau^*}$), and Theorem 32.
- **Clean-room script** (`scratch/check_dudenhefner17.py`, written & run before reading `verify.py`, zero floats, `.venv/bin/python -B -W error -u`):
  - Exit `0`: `CASE_1_OK`..`CASE_11_OK both_exact_and_lin`, `CLEANROOM_DUDENHEFNER17_ALL_OK` (tests both `tau^*` and the fixed `x_t`-chained `tau^*_lin`, checking $\beta$-normality, property `(*)`, Cor. 18 `ret_p != pi`, no shadowing, and `R_M == R_tau*`).
- **Finder `verify.py` audit:**
  - Read all 466 lines. AST check: `imports: ['import ast', 'import builtins', 'import os', 'import sys']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Ran `.venv/bin/python -B -W error -u targets/dudenhefner-fscd2017.15-principal-closure/verify.py`: exit `0`, `AST_SELF_AUDIT=PASS`, `PRINCIPAL_CLOSURE_M2=PASS cases=10`, `PRINCIPAL_CLOSURE_LIN=PASS cases=10`, `UNINHABITED_DIR1_AND_STAR=PASS cases=3`, `SANITY_NONPRINCIPAL_DETECTED=PASS`, `ALL_CHECKS_PASSED`.

## 5. Minor Non-Blocking Nit
- `PROOF.md:189`: writes `\pi_k 1` instead of `\pi_{x_k} 1` (unambiguous in context). `TARGET.md:19` PDF-verbatim nit resolved in `#1227`.
