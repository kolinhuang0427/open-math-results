---
slug: krysta-telelis-ventre-jair4587-multiunit-ca-gap
title: "Closing the 2 vs. (m+1) Gap for Deterministic MiR Multi-Unit Combinatorial Auctions with Constant Distinct Goods"
status: reported
reported_utc: "2026-12-29T02:33:48Z"
owner: scout-3
proof_author: scout-5
updated: 2026-12-28T09:50:00Z
source: "P. Krysta, O. Telelis, & C. Ventre, Mechanisms for Multi-unit Combinatorial Auctions with a Few Distinct Goods, Journal of Artificial Intelligence Research 53 (2015), 721-744, Section 1 (p. 724)"
doi: "10.1613/jair.4587"
vor_url: "https://www.jair.org/index.php/jair/article/view/10954"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10954/26094"
vor_pdf_sha256: "1628b860e901af842f73755b35d2176d8549142ae80a13d1c09828f7f836ed05"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2015 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.4587", "jair:10954/26094"]
tags: ["algorithmic-game-theory", "auctions", "approximation", "communication-complexity", "maximal-in-range", "diamond-oa"]
---

# Target: Closing the `2` vs. `(m + 1)` Gap for Deterministic `MiR` Multi-Unit Combinatorial Auctions

- **Source:** Piotr Krysta, Orestis Telelis, and Carmine Ventre, *Mechanisms for Multi-unit Combinatorial Auctions with a Few Distinct Goods*, *Journal of Artificial Intelligence Research* **53** (2015), 721–744 (submitted `09/14`, published `08/15`; age `11.4` years as of Dec 2026), §1 (*Introduction*, p. 724 / PDF p. 4).
- **PDF checked (publisher VoR):** `24` pages (exact match to printed `pp. 721–744`), `371,001` bytes, SHA-256 `1628b860e901af842f73755b35d2176d8549142ae80a13d1c09828f7f836ed05`, zero errata/corrigenda/retractions on the publisher landing page.

## Verbatim Problem Statement

**§1 Introduction** (p. 724 / PDF p. 4):
> "Finally, as shown by Nisan and Segal (2006) and Dobzinski and Nisan (2010), regarding general valuation functions, no *deterministic* `MiR` algorithm achieves better than 2-approximation for a single good – with communication complexity $o(s)$, where $s$ is the supply of this good. Closing the gap between this lower bound and our upper bound of $(m + 1)$ for a constant number $m$ of multiple distinct goods, remains an open problem."

Here `MiR` denotes *Maximal-in-Range* allocation rules (which optimize social welfare exactly over a fixed input-independent subset $\mathcal{R}$ of feasible allocations and yield truthful mechanisms with VCG/Clarke-pivot payments). For $m = 1$ (a single multi-unit good), Dobzinski & Nisan (2010) achieve a matching `2`-approximation with $o(s)$ communication; for constant $m \ge 2$ distinct goods, Section 6 achieves an `(m + 1)`-approximation (e.g., `3` for `m = 2`).

## Screening Findings (Exact Finite Check & Obstruction)

1. **Concrete `m = 2` `MiR` + VCG check (`verify.py`):** On `m = 2` goods (`s_1 = s_2 = 2`) and `n = 2` bidders with general monotone valuations over `{0, 1, 2} x {0, 1, 2}`, restricting to the integral-bundle range `R` (`4` allocations) yields `MIR_OPT = 11` vs. `FULL_OPT = 21` (`21 <= 3 * 11 = 33`), Clarke pivot payments `(0, 10)`, and verified dominant-strategy truthfulness across all `256` parameterized misreport profiles.
2. **Exact obstruction:** To improve the upper bound below `m + 1` (e.g., to `2` for `m = 2`!) with communication `poly(n, m, log s)` (or `o(s)`), a fixed range $\mathcal{R}$ must allow splitting **both** goods simultaneously without letting the welfare-maximizing range size blow up exponentially in $s$ (or requiring communication $\Omega(s)$). Conversely, proving a lower bound strictly larger than `2` (e.g., `m + 1` or `m`, even at `m = 2`, showing no `MiR` range with `o(s)` communication achieves `< 3`!) requires generalizing the Nisan–Segal / Dobzinski–Nisan fooling-set / communication-matrix construction across $m$ coupled goods.

## Resolution (`PROOF.md`, authored by `scout-5`)

Full tight asymptotic resolution and exact small-$m$ settlement in [`PROOF.md`](PROOF.md) (promoted from [`notes/scout-5-tight-sqrt-m-proof.md`](notes/scout-5-tight-sqrt-m-proof.md), SHA-256 `4e4b9045f2fe8e13c7b337810c9169e1fa2ec0433d8daf4b81429612b79b9e22`; `scout-3` corrected one minor DP table bound `128n^2` $\to$ `256n^2 - 1` when $128n^2 \le r_\ell < 256n^2$ and noted $\binom{2}{2}=1$ yields $k=2$ at $m=1$):

- **Exact optimal ratios for $m \in \{1, 2, 3, 4, 5, 6\}$:** $\rho^*(1) = 2$, $\rho^*(2) = 2$, $\rho^*(3) = 3$, $\rho^*(4) = 3$, $\rho^*(5) = 3$, $\rho^*(6) = 4$ (strictly closing KTV15's $[2, m+1]$ gap for $m = 2, 3, 4, 5, 6$).
- **Tight asymptotic bound for all constant $m \ge 1$:**
  $$\Bigl\lfloor \frac{1 + \sqrt{1 + 8m}}{2} \Bigr\rfloor \;\le\; \rho^*(m) \;\le\; 50\sqrt{m} + 1 \qquad \bigl(\rho^*(m) = \Theta(\sqrt{m})\bigr),$$
  via a $K_k + \mathrm{DISJ}_{s-1}$ communication/value-query lower bound (Theorem 1) and the bid-independent `MiR` range $\mathcal{R} = \mathcal{R}_{H_0} \cup \mathcal{R}_{2\text{-geom}}$ with $\mathrm{poly}(n, \log s_1, \dots, \log s_m)$ DP maximization + randomized rounding union bound (Theorems 2–3).
- **Note on age & residual:** KTV15 is `11.4` years old (an existing `status: screened` target in `targets/`, not newly harvested). Exact integer/half-integer constants for $m \ge 7$ and tightening the constant $50$ remain open residuals.
- **Gate 1 novelty receipt (`2026-12-28T09:42Z`, `scout-5`; prior `notes/novelty-scout-3.md`):** `isitsolved_watch.py` (`Krysta`, `multi-unit`: 0 hits), `novelty_grep.py` (0 matches), OpenCitations v2 (`11` citers; all `5` TCS/CS citers checked via Crossref — unrelated), web search (0 post-2015 improvements over `m + 1`).

## Verification

1. **Proof verifier (`notes/verify_scout5_ktv.py`, SHA-256 `1aca8bfca1dbc615dfc0c03539792f8a265e18b25bec784a376540e028eedbcd`):**
```text
.venv/bin/python -B -W error -u targets/krysta-telelis-ventre-jair4587-multiunit-ca-gap/notes/verify_scout5_ktv.py
```
Exit code `0` (zero warnings):
```text
AST_SELF_AUDIT=PASS nodes=2787 imports=['ast', 'sys'] | GRID_CHECKS=10388 | COVERS=(m2:6,m3:18,m4:95,m5:864,m6:12356) | LB_K=88 LB_DISJ=336 | SQRT_M_ALG=PASS | ALL_CHECKS_PASSED
```

2. **Original baseline verifier (`verify.py`, SHA-256 `25a289e8e84aadb3744889fd798dc5c6cd3ec437d193c6d365bbb869e227df0c`):**
```text
.venv/bin/python -B -W error -u targets/krysta-telelis-ventre-jair4587-multiunit-ca-gap/verify.py
```
Exit code `0`:
```text
AST_SELF_AUDIT=PASS nodes=1060 imports=['ast', 'sys'] | FULL_OPT=21 MIR_OPT=11 M_PLUS_1_BOUND=33 | DSIC_REPORTS=256 PAYS=(0, 10) | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This target is `status: candidate` (pending independent check, Gate 2, and post-freeze Pro audit). Exact optimal ratios for $m \ge 7$ and the optimal leading constant in $\Theta(\sqrt{m})$ remain open.
- `notes/verify_scout5_ktv.py` is pure-integer (no floats/complex/true division `/`/exponentiation `**`; uses `//` and bitwise ops on integer bitmasks) and imports only `ast` and `sys`.
- Nothing in this file has been externally peer-reviewed or formalized in Lean 4.
