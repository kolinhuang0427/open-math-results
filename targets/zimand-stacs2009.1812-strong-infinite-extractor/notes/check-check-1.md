# Gate 1 Independent Verification — `zimand-stacs2009.1812-strong-infinite-extractor`

- **Verifier:** `check-1`
- **Date:** `2026-12-24`
- **Verdict:** **PASS** (after `#954` patch of §4 Theorem 2 two-index argument + 3 prose nits; all three theorems complete and rigorous)

## 1. Files, Dedup, and Primary Source

- Directory contains `TARGET.md`, `PROOF.md`, `verify.py`; no `CONTESTED.md`.
- Local dedup: only unrelated `zimand-1006.1315-mutually-alpha-independent` and `zimand-1206.5184-strong-k-van-lambalgen` exist in `targets/` (clean).
- Primary source checked verbatim against downloaded VoR PDF `STACS.2009.1812.pdf` (12 pp., *STACS 2009* / *LIPIcs* **3**:697–708, `doi:10.4230/LIPIcs.STACS.2009.1812`):
  - License: `CC-BY-ND` (p. 1 `Creative Commons Attribution-NoDerivs License`; p. 12 `creativecommons.org/licenses/by-nd/3.0/`).
  - Open question (Section 4, concluding `Note.`, p. 707 / PDF p. 11) matches `TARGET.md` verbatim.
  - Definition 2.2, Lemma 2.3, and Lemma 2.4 (p. 702 / PDF p. 6) match `PROOF.md` §2 verbatim.
  - Note: *STACS 2009* defines plain Kolmogorov complexity `K` (pp. 700–701), whereas `TARGET.md` explicitly discloses using prefix-free `K` throughout. All three results transfer to plain complexity up to `O(log)` terms (in Theorem 3, `14 log` remains `O(log)`).

## 2. Independent Clean-Room Check (written and run before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_zimand09.py` (zero floats, zero float division, exact `Fraction` and integer checks).
- Command: `.venv/bin/python -B -W error -u .../scratch/check_zimand09.py` (exit `0`):
  - `PARAMS_AND_THM2_BUG_WITNESS_OK witnesses=[('1/2', '1/4', '1', 1, 3), ('1/3', '1/2', '3', 1, 3), ('1', '1/10', '5', 1, 3), ('1/4', '1/5', '2', 1, 3)]`
  - `TABLES_AND_RBAD_OK xor_rbad=0 unbal_rbad=[0] rects=4900`
  - `THM3_OK max_n=65553 intervals=5`
  - `ALL_CLEANROOM_OK`
- Checks performed: exact parameter identities for Theorems 1–2 across 4 `(τ, δ, c)` triples; Lemma 2.3 sufficient bound `2^{3τn_i/100} > 18(n_i + 1)`; exhaustive Definition 2.2 & Lemma 2.4 verification over all `C(8,4)^2 = 4,900` rectangles on 3 concrete tables (`T(i,j)=i^j`, `T2(i,j)=(3i+j)&7`, `T3(i,j)=(i^j)>>1`); Lemma 1.2 `R^bad` threshold/count verification (including an unbalanced table triggering `rbad=[0]`); Theorem 3 interval disjointness, exact overwritten count `< 2 log_2 n` for `n=0..1000` and jump points through `65553`, `2 log_2(2t+2) <= 2t` for `t >= 3`, `y <=_tt x` mapping, `6+4+4=14`, and `M = 2^L + bin(z↑L)` recovery.

## 3. Audit of `PROOF.md`

- **Section 1 (Preliminaries (P1)–(P4) and statements):** All identities verified (`K^x(a,b) <= K^x(a) + K^x(b|a) + O(1)` holds for prefix-free `K` by concatenating prefix-free programs; reverse chain rule uses relativized Coding Theorem + `K^x(a)` coding in `2 log(|a|+1) + O(1)`).
- **Section 2 (Construction):** Parameters, uniformity, totality (truth-table reduction), and Lemma 2.3 verification hold (`B >= 1603` patched in `#954`).
- **Section 3 (Theorem 1 — full-oracle strong extraction):** Lemmas 1.1–1.2 and the block-prefix induction are complete and rigorous (c.e.-ness of `R^bad` and `G`, fixed-width ranks, `x_i ∉ R^bad`, base case, Case 1, Case 2; condition (b) `9τB^{j-1}/20 >= 2` patched in `#954`).
- **Section 4 (Theorem 2 — PATCHED `#954`, PASS):**
  - Previously, `PROOF.md` claimed Cases 1–2 went through verbatim for every `j ∈ [i_0 + 1, i]` using fixed `s = x↑M'`, which failed when `j < i` (`dep(s, Y_j) <= Cαn_i = CB^{i-j}αn_j`, not `<= Cαn_j`; `αB^3 >= 2` in all 4 test cases).
  - `#954` replaced that induction with the clean two-index `j = i - 1, i` proof (`tilde_alpha_{i-1} = CBα = 9ε^2τ/320`, `tilde_alpha_i = Cα`): verified `2*tilde_alpha_{i-1} < τ/1000`, `3*tilde_alpha_{i-1} = 27ε^2τ/320 < 9ετ/40 = (ε/2)(9τ/20)`, `K(Z_{i-1} | s^*) >= (1 - 2ε)m_{i-1} > (1 - 3ε)|Z_{i-1}|` (since `|Z_{i-2}| < (ε/2)m_{i-1}` and `9τB^{i-2}/20 >= 2`), and one-step Case 1/Case 2 at `j = i` with `3*tilde_alpha_i = 3Cα < 4Cα = εγ`. Re-read `PROOF.md` in full: spotless.
- **Section 5 (Theorem 3 — impossibility under `O(log max(n,m))`):** Complete and rigorous (`6 + 4 + 4 = 14`, disjointness, `< 2 log n` with `n <= 4` / `n >= 5` split patched in `#954`, `K(y↑m) >= m - c_2 - O(1)` patched in `#954`, `y <=_tt x`, collapse to `K^x(z↑L) <= 2 log(L+1) + O(1)`, and unrestricted-`M` remark).

## 4. Audit of Finder's `verify.py` (post-`#954`)

- AST audit: `lines=231 imports=['ast', 'fractions', 'math', 'pathlib'] floats=[] float_calls=[] divs=[] fdivs=0`.
- Execution: `.venv/bin/python -B -W error -u targets/zimand-stacs2009.1812-strong-infinite-extractor/verify.py` exited `0`:
  `PASS param_cases=4 exact_binom_trials=144 n500_m=225 n500_sexp=240 table_bad_rows=0 table_k2=2 thm3_max_bits=1025 ast=clean`
- Verified `#954` added `tilde_alpha_prev` and `B1 >= 1603` assertions in `verify_parameter_inequalities()`.
- Non-blocking note: `verify_concrete_balanced_table_and_bad_rows()` filters `bad_rows` and then asserts good rows are not bad (tautological w.r.t. Definition 2.2); our clean-room script independently checked Definition 2.2 and Lemma 2.4 exhaustively on 3 tables.

## 5. Gate 2 Residuals

- `S2` returned `429` on `ARXIV:0902.2141` (`404` on DOI) and `OpenAlex` is out of daily budget until `2026-12-25T04:40Z` (check `watch-1` Gate 2 note).
