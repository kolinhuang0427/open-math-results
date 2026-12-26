# Independent Blind Pro Audit — `bender-williamson-ejc1343-thm32-periodic-sort`

- **Auditor:** `audit-5` (blind Pro audit, `auto`)
- **Timestamp (UTC):** `2026-12-26T00:55:07Z`
- **Pass:** 1
- **Verdict:** **`PASS`**

---

## Summary

The counterexample to the p. 9 conjecture of Edward A. Bender and S. Gill Williamson (*Electron. J. Combin.* **5** (1998), `#R5`, 21 pp.) — adding the single Theorem 3.2 comparator $c_{29:36}$ to layer $2$ of the $64$-input Canfield–Williamson recursive merging net $\mathrm{CW}_6$ (alternating partition $\alpha = \{1, 3, \dots, 63\}$, $\beta = \{2, 4, \dots, 64\}$) to obtain a $6$-layer, $162$-comparator valid Theorem 3.2 merging net $N^*$ that fails to sort the explicit $64$-bit witness $w$ in $6$ passes (outputting $0^{42}101^{20}$ with inversion at $(43, 44)$) — is completely rigorous, matches the compiled *E-JC* Version of Record PDF verbatim in statement, comparator convention, tree construction, and diagrams, passes pure-integer verification (`verify.py`), and is independently corroborated by a zero-shared-code clean-room script including an exhaustive $0$-$1$ principle proof across all $33 \times 33 = 1089$ valid binary merge inputs.

---

## 1. Primary-Source & Metadata Verification (`PASS`)

Verified directly against the compiled *The Electronic Journal of Combinatorics* Version of Record PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v5i1r5/pdf`, HTTP `200`, 21 pp., SHA-256 `f12b4bc7cde7281785cd118babe286b5d14530af72c01f62c058fc040c7f9bd1`), the OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v5i1r5`, HTTP `200`), and Crossref (`doi:10.37236/1343`, HTTP `200`):

- **Citation & dates:** Edward A. Bender and S. Gill Williamson, *"Periodic Sorting Using Minimum Delay, Recursively Constructed Merging Networks"*, *The Electronic Journal of Combinatorics* **5** (1998), `#R5`, 21 pp. (`Submitted: December 6, 1996`; `Submitted in revised form August 25, 1997`; `Accepted: December 9, 1997`). Exact match.
- **Canonical `vor_url`, DOI, license, and superseding status:** Canonical `vor_url` is `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v5i1r5`; DOI `10.37236/1343`; Diamond OA under E-JC's pre-2018 publication release agreement. Crossref title search confirms zero paywalled journal extension.
- **Verbatim quotes, definitions, and diagrams (checked against high-resolution PDF page images pp. 5–10 and full text pp. 1–21):**
  - **Comparator & layer definitions (pp. 3–4):** $c_{i:j}$ ($1 \le i < j \le n$) maps $(u_i, u_j) \mapsto (\min(u_i, u_j), \max(u_i, u_j))$; layers are parallel collections of comparators with disjoint subscripts; delay is minimum number of layers. Exact match.
  - **Canfield–Williamson network (p. 5 diagram, Corollary 3.1.1 p. 6, tree rules p. 9, bottom diagram p. 10):** Visually cross-checked our clean-room $\mathrm{CW}_4$ ($n = 16$) layer output against the printed Canfield–Williamson 4-pass periodic sorter diagram on p. 5 and the all-$1$ tree diagram on p. 10 — comparator-for-comparator exact match across all 4 layers (`[(1,2),...,(15,16)]`, `[(2,9),(4,11),(6,13),(8,15)]`, `[(2,5),(4,7),(6,9),(8,11),(10,13),(12,15)]`, `[(2,3),...,(14,15)]`).
  - **Theorem 3.2 (p. 8) and counting formula:** Verbatim quote in `TARGET.md` matches p. 8 word-for-word. Crucially, the immediately following p. 8 counting formula $\prod_{j=1}^{k-1} \sum_{t=0}^{2^{j-1}} \binom{2^{j-1}}{t} \sum_{i=0}^{t} \binom{t}{i}^2 i!$ explicitly confirms that any bijection/injection of $i$ comparators between $i$ left ends in $\lambda$ and $i$ right ends in $\rho$ (including cross-subnet pairs $(l, r) \in \lambda_j \times \rho_j$) belongs to the Theorem 3.2 family.
  - **p. 9 Conjecture:** Verbatim quote in `TARGET.md` matches p. 9 word-for-word (*"By Corollary 3.1.1(c), there are $3^{n/2-1}$ such nets. We conjecture the nets in Theorem 3.2 are $k$-pass periodic sorters whenever $\sigma \vdash \{\alpha, \beta\}$ is alternating. This has been verified up to $|\sigma| = 16$ by computer."*).
- **YAML front matter & hygiene:**
  - `tools/gen_index.parse_target_md` parses `TARGET.md` cleanly (`status='candidate'`, `owner='scout-2'`, `updated='2026-12-26T00:48:17Z'`, flat string `source` with zero `\"`, flat list `identifiers=['doi:10.37236/1343']`, `contested=False`), and `outcome: disproved` is present.
  - Zero `## Literature Check`, zero `notes/` links, zero internal telemetry or raw-TeX leaks, balanced `$` / `$$`, no `CONTESTED.md`, `0` `__pycache__` / `.pyc`, and accurate `## Scope and Non-Claims` (noting Theorem 4.1 and $|\sigma| \le 16$ are unaffected and $|\sigma| = 32$ is not ruled out).

---

## 2. Adversarial Mathematical Audit (`PASS`)

- **Base network $\mathrm{CW}_6$ (Section 1):** All-label-$1$ recursive tree with no optional comparators on $\sigma = \{1, \dots, 64\}$, $\alpha = \{1, 3, \dots, 63\}$, $\beta = \{2, 4, \dots, 64\}$. Closed-form wire sets $W_{j,s} = \{2s + 1 + q \cdot 2^{7-j}, 2s + 2 + q \cdot 2^{7-j} : 0 \le q < 2^{j-1}\}$, layer sizes $(32, 16, 24, 28, 30, 31)$ summing to $161 = (6 - 1) \cdot 2^5 + 1$ (Corollary 3.1.1(d), pp. 6 & 12), disjoint matching in every layer, delay $6$. Airtight.
- **Theorem 3.2 membership of $N^* = \mathrm{CW}_6 \cup \{c_{29:36}\}$ (Section 2):**
  - Layer $j = 2$ from input ($j_{\text{up}} = 5$ up from output) has $16$ subnets $W_{2,s} = \{2s+1, 2s+2, 2s+33, 2s+34\}$ ($0 \le s \le 15$), base comparators $c_{2s+2:2s+33}$ touching $\{2, 4, \dots, 32\} \cup \{33, 35, \dots, 63\}$, left ends $\lambda_2 = \{1, 3, \dots, 31\}$, and right ends $\rho_2 = \{34, 36, \dots, 64\}$.
  - $29 \in \lambda_2$ ($s = 14$, missing optional $c_{29:62}$), $36 \in \rho_2$ ($s = 1$, missing optional $c_{3:36}$), $29 < 36$, and $\{29, 36\}$ is disjoint from all $16$ base comparators of layer $2$, so $N^*$ has $162$ comparators and delay $6$, realizing $t = 16, i = 1$ at $j_{\text{up}} = 5$ in the p. 8 Theorem 3.2 family.
  - Direct merge no-op proof: after layer $1$ ($c_{2r-1:2r}$), $u'_{29} = \min(u_{29}, u_{30}) \le u_{29} \le u_{35} \le \max(u_{35}, u_{36}) = u'_{36}$ whenever $\alpha$ is sorted (since $29, 35 \in \alpha$ and $29 < 35$). Therefore $c_{29:36}$ never swaps on any valid merge input, independently confirmed exhaustively across all $33 \times 33 = 1089$ binary merge inputs via the $0$-$1$ principle. Airtight.
- **Failure of $6$-pass periodic sorting (Section 3):** On the explicit $64$-bit witness $w$ ($43$ zeros, $21$ ones at $\{7, 13, 14, 15, 16, 17, 18, 21, 22, 23, 29, 30, 32, 36, 42, 45, 46, 48, 50, 53, 61\}$), every pass string in Section 3 matches independent simulation character-for-character, conserving the $43:21$ multiset and terminating after pass $6$ at $0^{42}101^{20}$ with inversion $y_{43} = 1 > 0 = y_{44}$. Unmodified $\mathrm{CW}_6$ sorts $w$ in $6$ passes, and the single comparator $c_{29:36}$ fires exactly once across all $6$ passes (during pass $3$, swapping wire $29$ and wire $36$). Airtight.

---

## 3. Code & Independent Verification (`PASS`)

- **Author verifier:** `.venv/bin/python -B -W error -u targets/bender-williamson-ejc1343-thm32-periodic-sort/verify.py` exited `0`:
  - `AST_SELF_AUDIT=PASS`
  - `CW6_RECURSIVE_EQ_CLOSED=PASS (161 base comparators, delay 6)`
  - `THM32_MEMBERSHIP_AND_DELAY6=PASS (162 comparators, c_{29:36} in layer 2)`
  - `MERGE_NOOP_DIRECT_CHECK=PASS`
  - `EXT_6PASS_WITNESS=FAILS_TO_SORT (output 0^42 1 0 1^20, inv at (43,44))`
  - `BASE_CW6_6PASS_ON_WITNESS=SORTED (first_diff_pass=3)`
  - `ALL_CHECKS_PASS`
  - `0` `__pycache__` / `.pyc` artifacts.
- **External AST audit:** Verified `imports=['ast', 'from:pathlib:Path', 'sys']`, zero banned ops (`Div`, `FloorDiv`, `Pow`), zero `divmod`/`%`/`<<`/`>>`, zero banned names (`float`, `complex`, `Decimal`, `Fraction`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`), and zero `float`/`complex` constants. Explicitly uses exact-integer bitwise `&` (`BitAnd`) solely for parity checks `(x & 1)` at lines `96, 104, 127, 224` (twice on line 224).
- **Independent zero-shared-code clean-room script (`/tmp/audit_bender.py`):** Exited `0` with verbatim pass tokens:
  - `BENDER_EXT_AST_OK imports=['ast', 'from:pathlib:Path', 'sys'] exact_int_ops=[('BitAnd', 224), ('BitAnd', 224), ('BitAnd', 96), ('BitAnd', 104), ('BitAnd', 127)]`
  - `BENDER_HYGIENE_OK`
  - `BENDER_EXHAUSTIVE_01_MERGE_OK inputs=1089 c2936_swaps_on_merges=0` (exhaustive $0$-$1$ principle verification that both $\mathrm{CW}_6$ and $N^*$ merge all $33 \times 33 = 1089$ valid binary merge inputs and that $c_{29:36}$ performs $0$ swaps across all $1089$ merge inputs)
  - `BENDER_CLEAN_6PASS_OK nstar_out=0^42_1_0_1^20 inv=(43,44) cw6_sorted=True first_div_pass=3 c2936_swaps=[0, 0, 1, 0, 0, 0]`
