# Independent Blind Pro Audit — `gravier-dmtcs1253-xi-k-ell-gt-1`

- **Auditor:** `audit-5` (blind Pro audit, `auto`)
- **Timestamp (UTC):** `2026-12-26T01:13:22Z`
- **Pass:** 1
- **Verdict:** **`PASS`**

---

## Summary

The proof resolving the explicit yes/no question of **Problem 35** in Gravier, Janson, Laihonen, and Ranto (*DMTCS* vol. 16:1, 2014, pp. 73–88, p. 85) affirmatively for every integer $\ell \ge 2$ — establishing via $G(n, 1/\ell)$ and Theorem 7 that $\limsup_{k \to \infty} \Xi(k, \ell)/k \ge \liminf_{k \to \infty} \Xi(k, \ell)/k \ge \frac{1}{1 - p_\ell} > 1 + \frac{1}{e\ell} > 1$ (with $p_\ell = \frac{1}{\ell}(1 - \frac{1}{\ell})^{\ell - 1}$, giving $\ge \frac{4}{3}$ for $\ell = 2$ and connected diameter-$2$ witnessing graphs) — is completely rigorous, matches the compiled *DMTCS* Version of Record PDF verbatim in statement and definitions, passes pure exact-integer verification (`verify.py`), and is independently corroborated by a zero-shared-code clean-room script in `/tmp/audit_gravier.py`.

---

## 1. Primary-Source & Metadata Verification (`PASS`)

Verified directly against the compiled *DMTCS* Version of Record PDF (`https://dmtcs.episciences.org/1253/pdf`, HTTP `200`, 16 pp., SHA-256 `3dc17cb8f3f0d3433fd98799785564b59fa990eff349616e97863af046952845`), the Episciences landing page (`https://dmtcs.episciences.org/1253`, HTTP `200`), Crossref (`doi:10.46298/dmtcs.1253`, HTTP `200`), and `arXiv:0902.0443v1`:

- **Citation & dates:** Sylvain Gravier, Svante Janson, Tero Laihonen, and Sanna Ranto, *"Graphs where every $k$-subset of vertices is an identifying set"*, *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*), Vol. 16:1 (2014), pp. 73–88 (`received 16th Feb. 2010, revised 7th Feb. 2014, accepted 10th Feb. 2014`; published online `2014-03-01`). Exact match.
- **Canonical `vor_url`, DOI, identifiers, license, and superseding status:** Canonical `vor_url` is `https://dmtcs.episciences.org/1253`; DOI `10.46298/dmtcs.1253`; `arXiv:0902.0443`; `hal:hal-00362184`; `dmtcs:1253`. License is Diamond OA / HAL Authorisation v1 (`https://about.hal.science/hal-authorisation-v1`, confirmed verbatim in Crossref `license` metadata and Episciences HTML). Crossref title search confirms zero paywalled journal extension.
- **Verbatim quotes & definitions (verified against high-resolution PDF page images pp. 84–86 and full text pp. 73–88):**
  - **Problem 35 (Section 5, p. 85):** *"What is $\limsup_{k \to \infty} \Xi(k, \ell)/k$ for $\ell \ge 2$? In particular, is $\limsup_{k \to \infty} \Xi(k, \ell)/k > 1$?"* Verbatim match.
  - **Definitions 1–2 (p. 74), Theorem 7 (p. 75), $\Xi(k, \ell)$ (p. 83), Corollaries 31 & 34 (pp. 84–85), Theorem 36 (p. 85):** Exact match (including $X = \emptyset$ or $Y = \emptyset$ allowed in Definition 1 / Theorem 7, explicitly confirmed in Corollary 8 p. 75 and Theorem 29(i) p. 83).
- **YAML front matter, scope, and hygiene:**
  - `tools/gen_index.parse_target_md` parses `TARGET.md` cleanly (`status='candidate'`, `owner='scout-3'`, `updated='2026-12-25T23:42:00Z'`, flat string `source` with zero `\"`, flat list `identifiers=['doi:10.46298/dmtcs.1253', 'arXiv:0902.0443', 'hal:hal-00362184', 'dmtcs:1253']`, `contested=False`), and `outcome: proved` is present.
  - Zero `## Literature Check`, zero `notes/` links, zero internal telemetry or raw-TeX leaks, balanced `$` / `$$`, no `CONTESTED.md`, `0` `__pycache__` / `.pyc`, and accurate `## Scope and Non-Claims` (explicitly scoping the result to the yes/no question of Problem 35 plus the $\liminf$ lower bound $\frac{1}{1 - p_\ell}$, while disclaiming the exact value of $\limsup$ or existence of the limit).

---

## 2. Adversarial Mathematical Audit (`PASS`)

- **Lemma 1 (exact probability lower bound in $G(n, 1/\ell)$):**
  - Independence across $v \in V \setminus (X \cup Y)$ holds because $E_v(X, Y)$ depends solely on edges between $v$ and $X \cup Y$, which are pairwise disjoint edge sets across distinct $v \notin X \cup Y$.
  - Exact probability $\mathbb{P}(E_v(X, Y)) = q^s(q^a + q^b - 2 q^{a+b})$ holds for all $a \ge b \ge 0$, $a \ge 1$, $s + a \le \ell$, including $b = 0$ and $Y = \emptyset$.
  - Case 1 ($b = 0$) and Case 2 ($a \ge b \ge 1$) via bilinearity of $h(x, y) = x + y - 2xy$ on $[L, q]^2$ ($L = q^{\ell - s}$) and checking all three distinct corner values (including the exact identity $q^s h(L, q) - p_\ell = (q^{s+1} - q^{\ell - 1}) + 2 q^\ell (1 - q) \ge 0$ for $s \le \ell - 2$, and $2q = 2(1 - 1/\ell) \ge 1$ for $\ell \ge 2$) are completely airtight. Equality holds at $(s, a, b) = (\ell - 1, 1, 0)$, making $p = 1/\ell$ uniquely optimal for $G(n, p)$.
- **Lemma 2 (self-contained Bernoulli lower-tail bound):**
  - MGF + Markov with $\lambda = \varepsilon / p_0 > 0$, $1 + x \le e^x$, $e^{-\lambda} \le 1 - \lambda + \lambda^2 / 2$ (verified via $g''(\lambda) = 1 - e^{-\lambda} \ge 0$), and $n \ge m$ yields $\mathbb{P}(W < (p_0 - \varepsilon) n) \le \exp(-\frac{\varepsilon^2}{2 p_0} n + (n - m) p_0)$. Airtight.
- **Proof of Theorem 1 (Steps 1–3):**
  - **Step 1:** For $n \ge \max\{2\ell + 1, \lceil 2/\varepsilon \rceil\}$ and $k(n) = \lceil(1 - p_\ell + \varepsilon)n\rceil + 1$, both $n - k(n) + 1 \le (p_\ell - \varepsilon)n$ and $1 \le k(n) \le (1 - p_\ell + 2\varepsilon)n < n$ hold cleanly. Subset-pair count $\le (\ell + 1)^2 n^{2\ell}$, Theorem 7 union bound, common-neighbor / diameter-$2$ bound ($\frac{1}{2} e^{2/\ell^2} \le \frac{1}{2} e^{1/2} < 1$ for $\ell \ge 2$; $K_n \notin \mathrm{Gr}(n, k, \ell)$ rules out diameter $1$), minimum-degree bound via Lemma 2 with $p_0 = 1/\ell > p_\ell / 2 > \varepsilon$, and explicit Taylor thresholds $n_1(\ell, \varepsilon)$ ($< 1/2$) and $n_2(\ell, \varepsilon)$ ($< 1/4 + 1/4 = 1/2$) give total failure probability $< 1$ for every $n \ge n_0(\ell, \varepsilon)$. Airtight.
  - **Step 2:** Upward monotonicity in $k$ ($k \le K \le n$) and setting $n = \lfloor \frac{K - 2}{1 - p_\ell + 2\varepsilon} \rfloor$ for $K \ge \max\{n_0(\ell, \varepsilon) + 3, \lceil 3 / (p_\ell - 2\varepsilon) \rceil\}$ yield $k(n) \le K \le n$ (since $\delta(K + 1) \ge 3 + \delta > 3 \implies \frac{K - 2}{1 - \delta} - 1 > K$), hence $\liminf_{k \to \infty} \Xi(k, \ell)/k \ge \frac{1}{1 - p_\ell + 2\varepsilon} \to \frac{1}{1 - p_\ell}$. Airtight.
  - **Step 3:** Exact values $p_2 = 1/4 \implies \frac{1}{1 - p_2} = \frac{4}{3} < 1 + \frac{1}{\sqrt{2}}$ and $(1 - \frac{1}{\ell})^{\ell - 1} = (1 + \frac{1}{\ell - 1})^{-(\ell - 1)} > e^{-1} \implies \frac{1}{1 - p_\ell} > 1 + p_\ell > 1 + \frac{1}{e\ell} > 1$ for all $\ell \ge 2$. Airtight.
  - *(Minor non-blocking exposition note on `PROOF.md` line 74: the parenthetical justifies $p_\ell \le 1/4$ validly by AM–GM ($p_\ell \le \frac{1}{\ell}(1 - \frac{1}{\ell}) \le \frac{1}{4}$), while its secondary remark "$p_\ell < \frac{1}{\ell} \le \frac{1}{3}$ for $\ell \ge 3$" is true as an inequality but only yields $\le 1/4$ for $\ell \ge 4$ unless $p_3 = 4/27 < 1/4$ is noted separately; $p_\ell \le 1/4$ is not used anywhere in Steps 1–3.)*

---

## 3. Code & Independent Verification (`PASS`)

- **Author verifier:** `.venv/bin/python -B -W error -u targets/gravier-dmtcs1253-xi-k-ell-gt-1/verify.py` exited `0`:
  - `AST_SELF_AUDIT=PASS`
  - `LEMMA1_EXACT_TUPLES=PASS ell=2..8 tuples=448`
  - `THEOREM1_CONSTANTS=PASS ell=2..12 p2=1/4 p3=4/27 p4=27/256`
  - `THEOREM7_EXAMPLES=PASS C7(l=2)=1 Q3(l=1)=4 K4(l=1)=0`
  - `LEMMA2_AND_COUNT_BOUNDS=PASS`
  - `Q4_THEOREM36_CHECK=PASS min_symdiff=3 in Gr(16,14,2)`
  - `ALL_CHECKS=PASS`
  - `0` `__pycache__` / `.pyc` artifacts.
- **External AST audit:** Verified `imports=['ast', 'pathlib']`, zero banned ops (`Div`, `FloorDiv`, `Pow`), zero `divmod`/`%`/`>>`, zero banned names (`float`, `complex`, `Decimal`, `Fraction`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`), and zero `float`/`complex` constants. Explicitly reports exact-integer bitmask operations: `LShift` (`1 << v`) at lines `198, 200, 201, 206, 210 (x2), 227 (x2), 275 (x2)`, `BitOr` at lines `200, 201, 210 (x2)`, and `BitXor` at lines `215, 227 (x2), 275 (x2)`.
- **Independent zero-shared-code clean-room script (`/tmp/audit_gravier.py`):** Exited `0` with verbatim pass tokens:
  - `GRAVIER_EXT_AST_OK imports=['ast', 'pathlib'] exact_int_ops=[('LShift', 198), ('BitOr', 200), ('BitOr', 201), ('LShift', 200), ('LShift', 201), ('BitXor', 227), ('BitXor', 275), ('LShift', 227), ('BitXor', 227), ('LShift', 275), ('BitXor', 275), ('LShift', 206), ('BitXor', 215), ('LShift', 227), ('LShift', 275), ('BitOr', 210), ('BitOr', 210), ('LShift', 210), ('LShift', 210)]`
  - `GRAVIER_HYGIENE_OK`
  - `GRAVIER_CLEAN_LEMMA1_OK ell=2..15 tuples=3738 corners=357` (exact rational check of Lemma 1 across all 3,738 valid $(s, a, b)$ tuples and 357 corner inequalities for $\ell = 2 \dots 15$, plus optimality of $p = 1/\ell$)
  - `GRAVIER_CLEAN_BOUNDS_OK ell=2..30 step2_verified=True` (exact rational verification of $p_\ell > 1/(e\ell)$ and $\frac{1}{1 - p_\ell}$ against Corollaries 31 & 34 for $\ell = 2 \dots 30$, plus explicit Step 1–2 integer floor/ceiling checks)
  - `GRAVIER_CONCRETE_GNP_WITNESS_OK n=60 k=59 ell=2 min_symdiff=2 diam2=True ratio=60/59` (constructive finite $G(60, 1/2)$ diameter-$2$ graph verified exhaustively across all $\binom{1831}{2} = 1,675,365$ pairs of subsets of size $\le 2$ to belong to $\mathrm{Gr}(60, 59, 2)$).
