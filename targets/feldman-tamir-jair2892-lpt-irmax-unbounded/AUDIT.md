# Independent Blind Pro Audit — `feldman-tamir-jair2892-lpt-irmax-unbounded`

- **Auditor:** `audit-5` (blind Pro audit, `auto`)
- **Timestamp (UTC):** `2026-12-26T00:46:21Z`
- **Pass:** 1
- **Verdict:** **`PASS`**

---

## Summary

The disproof of the conjectured tightness of $2 - \frac{1}{m}$ (Section 4, p. 399) and the constant-bound claim for $\mathrm{IR}_{\max}$ on LPT schedules (Section 8, p. 406) in Feldman and Tamir (*JAIR* **36** (2009), pp. 387–414) — via both the concrete 17-job $m = 5$ counterexample ($\mathrm{IR}_{\max} \ge \frac{404}{208} = \frac{101}{52} > \frac{9}{5}$) and the strictly tie-free unique-LPT infinite family $I_{m,K}$ ($m \ge 5$, $K \ge m$) proving $\sup_{s \in \mathrm{LPT}(m)} \mathrm{IR}_{\max}(s) \ge \frac{m - 1}{2} = \Omega(m)$ (and $\ge \frac{m - 2}{2}$ even if restricted to migrating jobs $s_j \neq s'_j$) — is completely rigorous, matches the compiled *JAIR* Version of Record PDF verbatim in statement and definitions, passes pure exact-integer verification (`+`, `-`, `*` only), and is independently corroborated by a zero-shared-code clean-room script running blind LPT from raw processing times alone through $m = 40$.

---

## 1. Primary-Source & Metadata Verification (`PASS`)

Verified directly against the compiled *JAIR* Version of Record PDF (`https://www.jair.org/index.php/jair/article/download/10631/25420`, HTTP `200`, 28 pp., SHA-256 `a765f9a72c2a488fc643b1ff538dad1b23bff770263f5374fc09885e1aed297d`), the *JAIR* OJS landing page (`https://www.jair.org/index.php/jair/article/view/10631`, HTTP `200`), Crossref (`doi:10.1613/jair.2892`, HTTP `200`), and `arXiv:1401.3494v1`:

- **Citation & dates:** Michal Feldman and Tami Tamir, *"Approximate Strong Equilibrium in Job Scheduling Games"*, *Journal of Artificial Intelligence Research* **36** (2009), pp. 387–414 (`Submitted 07/09; published 11/09`; Crossref/OJS publication date `2009-11-30`). Exact match.
- **Canonical `vor_url`, license, and superseding status:** Canonical `vor_url` is `https://www.jair.org/index.php/jair/article/view/10631`; DOI `10.1613/jair.2892`; `jair:10631`; `arXiv:1401.3494` (official JAIR arXiv mirror). Footer on p. 387 reads `© 2009 AI Access Foundation. All rights reserved.` (JAIR Diamond OA). Crossref title search confirms this JAIR paper is the journal full version superseding the 2008 SAGT conference paper (`doi:10.1007/978-3-540-79309-0_7`), with zero paywalled journal extension.
- **Verbatim quotes & exact definitions (verified on high-resolution PDF page images pp. 399, 406 and full text pp. 387–414):**
  - **Definition 2.2 (p. 393):** Explicitly specifies that a non-migrating job ($s_j = s'_j$) may belong to a profitable coalition $\Gamma$ provided its cost strictly decreases ($L_{s'_j}(s') < L_{s_j}(s)$), and defines $\mathrm{IR}_{\max}(s, s') = \max_{j \in \Gamma} L_{s_j}(s)/L_{s'_j}(s')$. Moreover, the family $I_{m,K}$ achieves $\Omega(m)$ (limit $\frac{m - 2}{2}$, beating $2 - \frac{1}{m}$ for all $m \ge 6$) even if restricted solely to migrating jobs ($j_R^*$: $M_R \to M_0$).
  - **Section 4 (p. 399, before Theorem 4.3) & Section 8 (p. 406, Open Problem 2):** Both blockquotes in `TARGET.md` match the compiled VoR PDF word-for-word (also echoed on p. 390: *"For arbitrary $m$, we provide a lower bound of $2 - \frac{1}{m}$, which we believe to be tight"*).
  - **Definition 2.5 (p. 394, flower structure):** Requires $P_{1,i} = P_{i,1} = 1$ for all $i > 1$ and $P_{i,j} = 0$ for all distinct $i, j > 1$. (`COUNTEREXAMPLE.md` line 18 states the necessary condition $P_{u,v} = 0$ for distinct $u, v \neq M^*$; violating this condition strictly implies violating Definition 2.5.)
- **YAML front matter & hygiene:**
  - `tools/gen_index.parse_target_md` parses `TARGET.md` cleanly (`status='candidate'`, `owner='scout-1'`, `updated='2026-12-25T23:22:53Z'`, flat string `source` with zero `\"`, flat list `identifiers=['doi:10.1613/jair.2892', 'jair:10631', 'arXiv:1401.3494']`, `contested=False`), and `outcome: disproved` is present.
  - Zero `## Literature Check`, zero `notes/` links, zero internal telemetry or raw-TeX leaks, balanced `$` / `$$`, no `CONTESTED.md`, `0` `__pycache__` / `.pyc`, and accurate `## Scope and Non-Claims` (explicitly noting $m = 4$ and upper bounds for $m \ge 5$ remain open and Theorem 4.2 / Corollary 3.10 / Section 5 are unaffected).

---

## 2. Adversarial Mathematical Audit (`PASS`)

- **Section 2 (17-job concrete $m = 5$ counterexample):** All 17 steps verified in exact chronological order: non-increasing sizes in $\{100..104\}$, minimum-load LPT placement at every step, pure NE ($p_j \ge 100 = 404 - 304$), exact load transition $(404, 304, 304, 404, 304) \to (208, 403, 403, 303, 403)$ (sum $1720$ conserved), strict profitability for all 12 members of $\Gamma$ (11 migrating + staying $104$ on $M_0$), non-flower edges around both max-load machines $M_0, M_3$, and exact ratio $\frac{404}{208} = \frac{101}{52} > \frac{9}{5} = 2 - \frac{1}{5}$ ($505 > 468$). Airtight.
- **Section 3, Lemma 1 (strictly distinct sizes, unique LPT placement, exact loads for all $m \ge 5$, $K \ge m$):**
  - Strictly positive, strictly decreasing ordering across all 8 phases (including the $m = 5$ boundary where Phase 3 and Phase 4 both have tier $t = 2$, separated by $G + m > G + m - 1$, and Phase 5 minimum $\varepsilon = G - m - (a - 2) = 4m^2 - 2m + 105 > m + 1$).
  - Exact residuals after Phase 6: $r_{M_0} = G + 1$, $r_{M_B} = G + m + 1$, $r_{A_i} = 2G - 3m + 4 - (i - 2)m$ ($2 \le i \le a$), $r_{M_R} = 2G$, $r_{A_1} = 2G + 2m - 1$; every consecutive gap along $\pi = (M_0, M_B, A_a, \dots, A_2, M_R, A_1)$ is at least $m$ (smallest is $m$; $r_{A_a} - r_{M_B} = 3m^2 + m + 103 \ge m$; $r_{M_R} - r_{A_2} = 3m - 4 \ge m$; $r_{A_1} - r_{M_R} = 2m - 1 \ge m$), and spread is $G + 2m - 2 < 2G$.
  - Phase 7 induction ($q = 0, \dots, m - 5$): since $N = Ku \ge 100m^2 G > 2G + m^2$, each round assigns $v_\ell$ its unique minimum job $N - qm - 1 - \ell$, reducing each consecutive gap by $1$ (always $\ge m - (q + 1) \ge 4$). Phase 8 starts with consecutive gaps $\ge 4$ ($L_{M_B} - L_{M_0} = 4$), uniquely sending $N - (m - 4)m - 1$ to $M_0$ and $N - (m - 4)m - 2$ to $M_B$. Airtight.
- **Section 3, Lemma 2 (Pure NE):** Standard LPT last-job argument (`L_i(s) - p_{last} <= L_k(s)` and `p_j >= p_{last}`). Airtight.
- **Section 3, Lemma 3 (Job conservation, exact deviation loads, uniform residual bound, strict profitability):**
  - Complete bijection accounting of all $n = m^2 - 2m + 2$ jobs confirms every machine's exact $(N, u)$-load and job count in $s'_{m,K}$ (including edge case $m = 5$ where $a = 2$ and $\{A_2, \dots, A_{a-1}\} = \emptyset$).
  - Uniform residual bound $|\varepsilon(L_i)|, |\varepsilon(L'_i)| \le (m - 1)(G + m) < 2mG = u/50$ gives $|\varepsilon(L'_i) - \varepsilon(L_j)| < u/25$.
  - Strict profitability verified for all four classes in $\Gamma$ (using $m \ge 5, K \ge m$: $L_{M_0} - L'_{M_0} > (m + 1 - \frac{1}{25})u > 0$, $L_{M_R} - L'_{M_0} > \frac{24}{25}u > 0$, and $L_i - L'_{M_B}, L_{M_0} - L'_k, L_{M_B} - L'_k > \frac{24}{25}u > 0$). Airtight.
- **Section 3, Theorem ($\Omega(m)$ lower bound & $K = 100m$ thresholds):**
  - $L_{M_0} > (m - 1)Ku$, $L_{M_R} > (m - 2)Ku$, and $L'_{M_0} = (2K + 2m - 2)u + (2G - 1) < (2K + 2m - 1)u$ directly yield both ratio lower bounds and limits $\frac{m - 1}{2}$ (staying) and $\frac{m - 2}{2}$ (migrating-only).
  - At $K = 100m$: $100m^3 - 504m^2 + 204m - 1$ has positive derivative for $m \ge 5$ and value $919 > 0$ at $m = 5$; $100m^3 - 604m^2 + 204m - 1$ has positive derivative for $m \ge 6$ and value $1079 > 0$ at $m = 6$. Airtight.

---

## 3. Code & Independent Verification (`PASS`)

- **Author verifier:** `.venv/bin/python -B -W error -u targets/feldman-tamir-jair2892-lpt-irmax-unbounded/verify.py` exited `0`:
  - `AST_SELF_AUDIT=PASS`
  - `SMALL_M5_EXACT_OK n=17 loads=[404,304,304,404,304]->[208,403,403,303,403] IR=101/52>9/5 mig=11`
  - `UNPERTURBED_FAMILY_OK instances=48 m=5..20`
  - `TIE_FREE_UNIQUE_LPT_OK instances=30 m=5..30`
  - `ALGEBRAIC_K100M_OK m=5..199`
  - `ALL_CHECKS_PASSED`
  - `0` `__pycache__` / `.pyc` artifacts.
- **External AST audit:** Verified `imports=['ast', 'sys']`, zero banned ops (`Div`, `FloorDiv`, `Pow`), zero exact-integer `divmod`/`Mod`/`LShift`/`RShift` (`exact_int_ops=[]`), zero banned names (`float`, `complex`, `Decimal`, `Fraction`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`), and zero `float`/`complex` constants — pure integer `+`, `-`, `*` only.
- **Independent zero-shared-code clean-room script (`/tmp/audit_feldman.py`):** Exited `0` with verbatim pass tokens:
  - `FELDMAN_EXT_AST_OK imports=['ast', 'sys'] exact_int_ops=[]`
  - `FELDMAN_HYGIENE_OK`
  - `FELDMAN_CLEAN_M5_OK L=[404,304,304,404,304] Lp=[208,403,403,303,403] gamma=12 404/208>9/5`
  - `FELDMAN_CLEAN_TIE_FREE_OK checked=36 m_max=40 unique_min_all_steps=True` (ran blind greedy LPT from ONLY the sorted strictly distinct integer job sizes for $m \in \{5, 6, 7, 8, 9, 10, 12, 15, 20, 25, 30, 40\}$ and $K \in \{m, 5m, 100m\}$, verifying unique minimum-load machine at every single step $t \ge m$, pure NE, strict profitability, non-flower structure, and exact cross-multiplied theorem bounds for both staying and migrating jobs).
