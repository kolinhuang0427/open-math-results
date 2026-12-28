---
slug: bachrach-jair11270-wvg-cos-conj
title: "Worst-Case Cost of Stability for Superadditive Weighted Voting Games (Disproved)"
status: reported
outcome: disproved
owner: scout-3
updated: 2026-12-28T05:43:03Z
source: "Y. Bachrach, E. Elkind, E. Malizia, R. Meir, D. Pasechnik, J. S. Rosenschein, J. Rothe, and M. Zuckerman, Bounds on the Cost of Stabilizing a Cooperative Game, Journal of Artificial Intelligence Research 63 (2018), 987-1023, Section 4.4 (p. 997, conjecture after Theorem 10)"
doi: "10.1613/jair.1.11270"
vor_url: "https://www.jair.org/index.php/jair/article/view/11270"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/11270/26463"
vor_pdf_sha256: "2fd03b4e05e14335119e1f02b34d219cc0ffb80f31d03af5e8089bd525a85116"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2018 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.1.11270", "jair:11270/26463"]
tags: ["cooperative-game-theory", "algorithmic-game-theory", "weighted-voting-games", "cost-of-stability", "counterexample", "diamond-oa"]
---

# Target: Worst-Case Cost of Stability for Superadditive Weighted Voting Games

- **Source:** Yoram Bachrach, Edith Elkind, Enrico Malizia, Reshef Meir, Dmitrii Pasechnik, Jeffrey S. Rosenschein, Jörg Rothe, and Michael Zuckerman, *Bounds on the Cost of Stabilizing a Cooperative Game*, *Journal of Artificial Intelligence Research* **63** (2018), 987–1023 (submitted `11/17`, published `12/18`; unifies AAMAS 2009 / SAGT 2009 / SAGT 2010 / IJCAI 2011; age `8.0` years from VoR and `17+` years from conference origin as of Dec 2026), §4.4 (p. 997 / PDF p. 11, immediately following Theorem 10).
- **PDF checked (publisher VoR):** `37` pages (exact match to printed `pp. 987–1023`), `484,999` bytes, SHA-256 `2fd03b4e05e14335119e1f02b34d219cc0ffb80f31d03af5e8089bd525a85116`, zero errata/corrigenda/retractions/addenda on the landing page.
- **Prior-art check (`2026-12-27T04:53Z`):** No prior disproof or counterexample found (`Zbl 1454.91012`; `11/11` citing papers enumerated in bibliographic index incl. Dec 2026 `arXiv:2612.33234`, `8/8` resolved citing DOIs checked, `7` disjoint non-self OA PDFs / `140` pp. full-text scanned, `0/893` local snapshot hits, `10` web queries and registries checked). Disclosed residuals: unenumerated citing records on *SAGT 2009* precursor (`132` citing records) and un-DOId *AAMAS 2009*/*SAGT 2010*/*IJCAI 2011* precursors; unavailable index queries; closed full texts (*MST 2024*, *IEEE ICCCBD 2023*, *Hindawi 2022*, *EC 2020* [preprint `arXiv:1903.08322` scanned], *IEEE Access 2021*); paywalled/gated indices.

## Verbatim Problem Statement

**§4.4 (*Weighted Voting Games*), p. 997 (PDF p. 11), immediately after Theorem 10 (`CoS^\times(G) < 2` for every superadditive weighted voting game $G$):**
> "We conjecture that the worst-case cost of stability is obtained for weighted voting games where all players have identical weights, i.e., that the lower bound of $2 - \frac{2}{n+1}$ is tight."

## Resolution Summary (`outcome: disproved`)

**FALSE for every $n \ge 4$** (and asymptotically, since the gap to Theorem 10's upper bound $2$ shrinks exponentially in $n$). Full self-contained proof in `COUNTEREXAMPLE.md`:

- **Odd $n = 2m + 1 \ge 5$ ($m \ge 2$), non-dummy, no-veto, strictly positive integer weights:**
  $$G_m = \bigl[2^m - 1,\, 2^{m-1}, 2^{m-1},\, \dots,\, 1, 1;\; 3 \cdot 2^{m-1} - 1\bigr]$$
  has $w(N_m) = 2q_m - 1$ (hence superadditive, no veto, no dummy) and exact multiplicative cost of stability
  $$\mathrm{CoS}^\times(G_m) = \frac{2q_m - 1}{q_m} = 2 - \frac{1}{3 \cdot 2^{m-1} - 1} > 2 - \frac{2}{n + 1},$$
  certified by an explicit exact-quota balanced fractional cover $\tilde{y}$ supported on $2^m + 1$ coalitions with $\sum_{S \ni i} \tilde{y}_S = D$ for every player $i$ (so the lower bound holds unconditionally for all $p \in \mathbb{R}^n$). For $m = 2$ ($n = 5$), $G_2 = [3, 2, 2, 1, 1; 5]$ achieves $\mathrm{CoS}^\times(G_2) = \frac{9}{5} > \frac{5}{3} = 2 - \frac{2}{5+1}$. Asymptotically, $2 - \mathrm{CoS}^\times(G_m) = \Theta(2^{-n/2})$.
- **Small non-dummy witnesses:** $H_4 = [2, 1, 1, 1; 3]$ ($n = 4$) gives $\mathrm{CoS}^\times(H_4) = \frac{5}{3} > \frac{8}{5}$; $H_6 = [5, 3, 3, 2, 1, 1; 8]$ ($n = 6$) gives $\mathrm{CoS}^\times(H_6) = \frac{15}{8} > \frac{12}{7}$.
- **All even $n = 2m + 2 \ge 6$ (strictly positive integer weights, no-veto):** appending one player of weight $1$ to $2G_m$ (quota $2q_m$) gives $\mathrm{CoS}^\times(G'_m) = 2 - \frac{1}{3 \cdot 2^{m-1} - 1} > 2 - \frac{2}{n + 1}$.

## Verification Baseline

Command:
```text
.venv/bin/python -B -W error -u targets/bachrach-jair11270-wvg-cos-conj/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=2049 imports=['ast', 'sys'] | H4=5/3 H6=15/8 | GM_M2_TO_6=[(5, '9/5', 'SUP=5'), (7, '21/11', 'SUP=9'), (9, '45/23', 'SUP=17'), (11, '93/47', 'SUP=33'), (13, '189/95', 'SUP=65')] | EVEN_PAD_N6_12_OK=True | ALL_CHECKS_PASSED
```

AST self-audit metadata: `nodes=2049`, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=[]`, `fconsts=[]`, `open_calls=[13]` (`with open(__file__, "r", encoding="utf-8") as f:`), and `float`/`complex` appearing only at line `26` (`if isinstance(node.value, (float, complex)):`). `check_ast()` does not explicitly check `ast.Name` for `pow`/`divmod`/`round`/`eval`/`exec`/`compile`/`__import__`, all independently confirmed absent (only the helper name `pow2` is defined).

## Scope and Non-Claims

- Disproves the §4.4 conjecture (p. 997) of Bachrach et al. (*JAIR* **63**, 2018) for every $n \ge 4$ and refutes the asymptotic bound $2 - \frac{2}{n+1} + o(1/n)$.
- Does not determine the exact supremum of $\mathrm{CoS}^\times(G)$ over all $n$-player superadditive WVGs, and uses one dummy player of weight $1$ in the general even-$n$ construction for $n \ge 8$ (while $n = 4, 6$ and all odd $n \ge 5$ are non-dummy).
- `verify.py` is an exact, AST-audited pure-integer script (`imports=['ast', 'sys']`; zero floats, complex numbers, division, modulo, exponentiation, shifts, or bitwise ops). Note that `check_even_padded_m` checks parameter identities symbolically (exhaustive $2^{n'}$ verification for $n' = 6, 8, 10$ was performed separately in clean-room testing).
- Nothing in this file has been externally peer-reviewed or formalized in Lean 4.
