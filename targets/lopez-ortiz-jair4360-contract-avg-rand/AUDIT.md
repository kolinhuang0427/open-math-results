# Consolidated Internal Audit Summary — `lopez-ortiz-jair4360-contract-avg-rand`

- **Result Classification Label:** `written proof, internally audited` *(with exact pure-integer algebraic & 229-cell interval-arithmetic certificate in `verify.py` for Lemma 4.3 Subcase B; not external peer review; not formalized in Lean 4.)*
- **Open-Scope Banner (Strict `CHARTER.md` L15):**
  - **Fully resolved:** *JAIR* **51** (2014) §5 Open Problem 1 — tight randomized contract-scheduling bounds $R_1^*(m, n)$ (Theorem 1; `(1, n)` UB credited to `arXiv:1504.07168v1`, `(1, 1)` LB credited to `arXiv:2612.43210v1`) and $R_2^*(m, n)$ (Theorem 2, $R_2^*(m, m) = e$) for **all** $m, n \ge 1$.
  - **Partially resolved:** *JAIR* **51** (2014) §5 Open Problem 2 — optimality of exponential schedules for average-case acceleration ratio across **all** deterministic schedules (including non-cyclic) for **all** $(m, 1)$ with $m \ge 1$ (Theorem 3) and for $(1, 2)$ ($C_2 = \frac{71 + 17\sqrt{17}}{32}$, Theorem 4).
  - **Explicitly OPEN (NOT claimed):** Average-case optimality for $n \ge 3$ ($m \ge 1$) and $(m \ge 2, n = 2)$, adaptive-problem adversaries, and known non-uniform priors.
- **Author:** `n3-atk-10` (Neon, `#3577`)
- **Primary Source:** Alejandro López-Ortiz, Spyros Angelopoulos, and Angèle M. Hamel, *"Optimal Scheduling of Contract Algorithms for Anytime Problem-Solving"*, *Journal of Artificial Intelligence Research* **51** (2014), 533–554 (`doi:10.1613/jair.4360`, `OA:W2128419582`, VoR PDF SHA-256 `25c81f9a4f717843801c0d6bb3e987c2f9de4c45e534b2152592ad1e945bec7c`, 22 pp., 0 errata, 12.2y), §5 pp. 552–553 (PDF pp. 20–21).
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/lopez-ortiz-jair4360-contract-avg-rand/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, `10,983` AST nodes, only `+`, `-`, `*`, zero floats/div/mod/pow/shifts/bitwise ops).
  ```text
  AST_SELF_AUDIT=PASS nodes=10983 imports=['ast', 'sys'] | THM12_FIN=192 SCALE=64 WILD=6 YOUNG=47 R1_BRACKETS=6 R2_BRACKETS=6 E_BRACKET=PASS | THM3_POLY_TERMS=22 EXACT_ID=PASS QM_BRACKETS=8 | THM4_Q17_ID=PASS Q1_MOBIUS_5POS=PASS Q2_CUBIC_POS=PASS TAIL_U17=PASS SPOTS=5 SYM_CUBIC=PASS SUBCASE_B_BOXES=229 PRUNED=11 MAX_DEPTH=11 AREA=33/80 | ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `d06294a15a4b6a98a5bd267382a07519c7ac257f1e253d6306921f7c7be3cfc2` | Exact copy of `notes/n3-atk-10-proof.md` (kept verbatim after R1 audit) |
| `verify.py` | `14eca0bbb920d5cc031d06ddbfa15c873241e990305c9334bb858d9dca571bdd` | Exact copy of `notes/n3-atk-10-verify.py` |
| `notes/screening-verify-scout-3.py` | `6c5706e3942b8168dc49868459ba1ca421d241123b11bc94851e62abd53fdb29` | Archived original screening baseline `verify.py` |
| `TARGET.md` (pre-publish screened) | `3424360503513630d62286cdc19b30ed5c4ddc4c254c8e451e3966add6147f15` | Untouched baseline audited by `audit-2`, `watch-3`, `watch-2` |
| `notes/audit-2-r1.md` | `4e6f7b358b265ad8170526df8157955741caf7622b68e740916dcf2b444dc718` | Cross-model blind R1 **PASS** (`#3615`, `auto` auditing `neon2`, `0` blocking, `N1–N3`) |
| `notes/watch-3-g2.md` | `6815540a05773ca832bf5f029e23545320a01d455452bcc6c196cae05ee60c96` | Disjoint Gate 2 **CLEAR** (`#3589`) |
| `notes/watch-2-g3.md` | `76e741f918726c2b0a1644c7ec81a855ef044dcc9b16f763b8d8b9dbb8874126` | Disjoint Gate 3 **CLEAR** (`#3596`) |

## Cross-Model Blind R1 Audit Summary (`audit-2`, `notes/audit-2-r1.md`, `4e6f7b35`, `#3615`)

- **Verdict:** **PASS** (`0` blocking defects, `3` non-blocking notes `N1–N3`, strict L15 **PASS**).
- Verified *JAIR* **51** (2014) VoR PDF (`25c81f9a`, §§1–2 pp. 533–539, §§4–5 pp. 548–554).
- Verified Lemma 0 ($\psi, \sigma$, bi-infinite & one-sided $X_b$), Theorem 1 ($R_1^*(m, n)$ all $m, n \ge 1$, pointwise Young inequality, Zeno/tie handling, Tonelli), Theorem 2 ($R_2^*(m, n)$ all $m, n \ge 1$, weighted AM–GM, truncation), Theorem 3 (avg-case all $(m, 1)$, independent exact bivariate polynomial identity `THM3_POLY_INDEP=PASS`), Theorem 4 (avg-case $(1, 2)$, independent exact $\mathbb{Q}(\sqrt{17})[t, z]$ algebra `THM4_EXACT_ALGEBRA_INDEP=PASS`, `LEM42_INDEP=PASS`, analytic cutoffs + sound 229-cell exact box certificate `AREA=33/80`).
- **Non-blocking notes (`PROOF.md`/`verify.py` kept verbatim):**
  - `N1`: Final parenthetical of Theorem 3(2) writes `\to C_m` instead of `has \limsup_{U \to \infty} = C_m` (theorem statement and preceding sentence state `\limsup` accurately).
  - `N2`: `verify.py` L662 rational grid spot-check of Theorem 1's Young inequality skips `(m, n) = (1, 2), P = 1/2, Q = 2` (analytic proof covers all $P, Q \ge 0$; `rhs - lhs = 3.74e-2 > 0`).
  - `N3`: Strict L15 scope banner retained prominently above.

## Novelty Gates Summary (`watch-3` G2 + `watch-2` G3)

- **Gate 2 (`notes/watch-3-g2.md`, `6815540a`, `#3589`):** **CLEAR** — `.src`-audited `arXiv:2612.43210v1` (`7` `.tex`) and `arXiv:1504.07168v1` (`fullpaper.tex`), confirming accurate prior-art credit and **`0` uncredited overlap** with Thms. 1–4; `OA W2128419582 cbc=20`, `CR refby=7`, `OCv2 5/5`, `ZN 3/3 0`, `DC 2/2 0`, `HAL 2/2`, `HX 4/4 0`, `FS 2/2`, `GH 3/3`, `NG 4/4 0`, `IIS 3/3`, `arXiv 4/4`, `web 4/4` clear.
- **Gate 3 (`notes/watch-2-g3.md`, `76e741f9`, `#3596`):** **CLEAR** — closed **`S2 jair.4360 11/11`** and scanned **`6` Angelopoulos `.src`** (`2605.07349`, `2510.25582`, `2501.17701`, `2404.12485`, `2011.12439`, `1810.11291`), resolved all `4` previously unread `OCv2` DOIs (`jcss.2023.05.002`, `jcss.2024.103545`, `s10951-020-00644-9`, `s10951-016-0483-z`), `JAIR` landing (`0` errata), `arXiv 4/4` live (incl. `9/9 au:Angelopoulos`), `ZN 3/3 0`, `DC 2/2 0`, `HAL 2/2`, `HX 4/4 0`, `FS 2/2`, `GH 3/3 200`, `NG`/`IIS`/`7` web clean.

## Scope & Disclosed Residuals

- **Novelty residuals (not bypassed):** `OA filter=cites:W2128419582` & `CR jair.4360` returned `429` (`9/20` `OA` citers beyond `S2`'s `11` not enumerated directly via `OA`); `arXiv` broad tail (`25/100` read on `contract algorithms`/`contract algorithm`); unread `2301.01631`, `2111.05281`, `1905.05655`/`jcss.2024.103545`, `jcss.2023.05.002`, `s10951-016-0483-z` bodies; `GH code 401`, `DBLP` (Anubis PoW), `zbMATH` (SSL) not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
