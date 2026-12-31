# Price of Greed for Multi-Commodity Source Location on Trees with $q = 2$ (Ito, Paterson & Sugihara 2009)

- **Status:** `reported`
- **Outcome:** `disproved`
- **Age:** `17.90y`
- **Source:** Hiro Ito, Mike Paterson, and Kenya Sugihara, *"The Multi-Commodity Source Location Problems and the Price of Greed"*, *Journal of Graph Algorithms and Applications* (JGAA) **13**(1):55–73, 2009 (§3.2 Theorem 3(III)–(IV), p. 67 / PDF p. 13, and §4 *Conclusions and Future Work*, p. 70 / PDF p. 16)
- **Owner:** `scout-1`
- **Updated:** `2026-12-31T04:53:00Z`
- **Identifiers:**
  - `doi:10.7155/jgaa.00176`
  - `jgaa:paper176`
  - `Zbl 1279.90096`
  - `emis:51175`
  - `ISSN 1526-1719`

> **Disclaimer:** All proofs, counterexamples, and computational checks here are **not externally peer-reviewed and not formalized in Lean 4**.

## VoR Verification & Metadata

- **Canonical VoR PDF:** `https://jgaa.info/index.php/jgaa/article/download/paper176/2790` (`19` pp., `page_count == pp. 55–73`, `350,553` B, SHA-256 `c500b48a4072fedfafd6140b64845406995864e719b3352c68c3d0d2fa692592`).
- **Landing page:** `https://jgaa.info/index.php/jgaa/article/view/paper176`.
- **Preliminary version:** *WALCOM 2008*, LNCS **4921**:169–179 (`doi:10.1007/978-3-540-77891-2_16`).
- **Dates:** PDF p. 1 prints `Submitted: January 2008`, `Accepted: December 2008`, `Final: January 2009`, `Published: February 2009` (age `17.90` yr / `6,538` days as of `2026-12-27`); landing metadata lists issued `2009-02-01` and OJS modified `2024-03-16`; Crossref lists `published-online: 2009` and `deposited: 2024-08-20`.
- **License discrepancy:** Landing metadata lists `Copyright (c) 2009 Hiro Ito, Mike Paterson, Kenya Sugihara` and `CC BY 4.0` (`https://creativecommons.org/licenses/by/4.0/`); Crossref lists `license: None`; the VoR PDF prints no license or copyright footer.
- **Errata:** None found on the journal landing page or Crossref (`update-to: None`).
- **Citation & novelty audit:** Crossref `is-referenced-by-count: 0`; OpenCitations v2 `0` citers; Semantic Scholar `2/2` citers (`arXiv:2005.11026`, full-text scanned — cites as `[13]` in intro classification only, studying LoMuF geo-distributed flow scheduling; and `doi:10.1007/s11750-015-0395-7`, *TOP* **23**(3):619–646, 2015, closed Springer residual on static/dynamic single-cover source locations). The *WALCOM 2008* preliminary version has Crossref `1` and OpenCitations v2 `1` citer (the same *TOP* 2015 paper). Local snapshot search (`0/953` files), `isitsolved.com`, `lefttosolve.com`, `hexagonmath.org` (`11,246` URLs), `HAL`, `GitHub`, and web searches found no erratum, counterexample, or resolution. Unretrieved residuals: full text of `doi:10.1007/s11750-015-0395-7`, `DataCite` timeout, broad unrelated `Zenodo` hits, and closed citation indices.

## Source Definitions & Verbatim Conjecture

In §1 (pp. 56–57) and §3 (pp. 60, 66–67), an instance with $k = 2$, $q = 2$, and integer $p \ge 1$ is a connected vertex-unweighted tree $T = (V, E)$ with $|V| \ge 2p$, unit edge capacities $c(e) = 1$, and nonnegative edge weights $w : E \to \mathbb{R}_+$ (vertex weights $0$). Players $1, \dots, p$ each select $q = 2$ source vertices, pairwise disjoint across players (already-covered non-source vertices remain eligible as sources for later players, and each player's profit is summed independently). A source pair $S = \{s, t\}$ ($s \ne t$) covers a vertex $v$ iff the edge-connectivity between $S$ and $v$ is at least $2$ (i.e., $v$ lies on the unique $s$–$t$ path $P_T(s, t)$ in $T$), and covers an edge iff both endpoints are covered (i.e., $e \in P_T(s, t)$); thus $w_2(S) = d_T(s, t) = \sum_{e \in P_T(s, t)} w(e)$.

In §3.2 (*The Case of Locating Sources on Any Vertex*), players may select any vertices of $V$ (not restricted to leaves). The price of greed $\mathrm{POG}_2(T, p, 2)$ is the ratio of the maximum total profit of $p$ disjoint pairs (a maximum-weight matching of size $p$ in the tree-distance metric on $V$) to the **worst** (minimum) total profit achievable when players $1, \dots, p$ sequentially choose a currently available pair maximizing their own profit.

From §4 (*Conclusions and Future Work*), p. 70 (PDF p. 16):

> "In addition, for general $p$, we can only give lower bounds $POG_2(p, 2) \ge 2 - 1/p$ for odd $p \ge 3$ and $POG_2(p, 2) \ge 2 - 1/(p - 1)$ for even $p \ge 4$, while the upper bound for $p \ge 3$ and $q = 2$ is $2$. We conjecture these lower bounds are tight."

*(These bounds match §3.2 Theorem 3(III)–(IV), p. 67. The proof of Theorem 3(III) on p. 70 contains the harmless typo "For $p = 2$ and $p \ge 3$" for $q = 2$ and $p \ge 3$.)*

## Resolution Summary (`COUNTEREXAMPLE.md`)

For every integer $k \ge 1$, the $(4k + 6)$-vertex tree $T_k$ has core vertices $m, x, y, w$, leaf set $X = \{x_1, \dots, x_{2k}\}$ attached to $x$, and leaf set $A = \{a_1, \dots, a_{2k+2}\}$ attached to $w$, with unit edge capacities and weights $w(mx) = w(my) = w(mw) = 1$, $w(x x_i) = 2$ ($1 \le i \le 2k$), and $w(w a_j) = 0$ ($1 \le j \le 2k + 2$). For both $p = 2k + 2$ (even, $p \ge 4$) and $p = 2k + 3$ (odd, $p \ge 5$), $|V(T_k)| = 4k + 6 \ge 2p$:

- **Even $p = 2k + 2 \ge 4$:** $\mathrm{POG}_2(T_k, p, 2) \ge \dfrac{4p - 4}{2p - 1} = 2 - \dfrac{2}{2p - 1} > 2 - \dfrac{1}{p - 1}$ (smallest instance $k = 1$, $p = 4$, $10$ vertices: $\mathrm{OPT} = 12$, $\mathrm{GRD}_{\min} = 7$, ratio $12/7 > 5/3$).
- **Odd $p = 2k + 3 \ge 5$:** $\mathrm{POG}_2(T_k, p, 2) \ge \dfrac{4p - 7}{2p - 3} = 2 - \dfrac{1}{2p - 3} > 2 - \dfrac{1}{p}$ (smallest instance $k = 1$, $p = 5$, $10$ vertices: $\mathrm{OPT} = 13$, $\mathrm{GRD}_{\min} = 7$, ratio $13/7 > 9/5$).

A strictly positive integer-weighted variant $T_k(M)$ with $M = 24k^2 + 20k + 10$ ($w(mx) = M$, $w(my) = M + 2$, $w(mw) = M - 2$, $w(x x_i) = 2M + 3$, $w(w a_j) = 1$) strictly exceeds the conjectured bounds for **every** $p \ge 4$ under **every** legal greedy tie-breaking order (`min = max`), showing neither zero-weight edges nor adversarial tie-breaking is required.

## Scope Notes

- The conjecture is disproved for **every** integer $p \ge 4$ (all even $p \ge 4$ and all odd $p \ge 5$).
- The single case $p = 3$ is outside $\{T_k\}_{k \ge 1}$ and is **not** claimed here.
- Theorem 2 (leaf-only case), Theorem 3(I) ($q \ge 3$), and Theorem 3(II) ($p = q = 2$, $\mathrm{POG}_2(2, 2) = 4/3$) are unaffected.

## Automated Verification (`verify.py`)

Command: `.venv/bin/python -B -W error targets/ito-paterson-sugihara-jgaa2009-pog2/verify.py` (exit `0`, runtime `0.051s`, `450` lines, `14,797` B, SHA-256 `152e8f36db6977a676e13ffb13b896a1d31eea9ecd140408b433fabd129c0572`, pure arbitrary-precision integers).

Verbatim stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'BitXor', 'LShift', 'Mult', 'Sub'] augops=['Add', 'BitXor'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0
IPS09_POG2_VERIFY_OK cut_eq_dist=T1,T1pos,T2 T1_p4=12/7>5/3 T1_p5=13/7>9/5 T1pos_M=54_p4=652/387==387_p5=704/388==388 T2_p6=20/11_p7=21/11 full_k=1..20(p=4..43) poly_k=1..50(p=4..103) ALL_CHECKS_PASSED
```

Static keyword-hit disclosure for `verify.py`: `{'float': 2, 'complex': 2, 'random': 1, 'eval': 1, 'exec': 1, 'compile': 1, 'subprocess': 1, 'socket': 1, 'urllib': 1, 'http': 1, 'open': 2, 'pow': 1, 'import': 2}` — every hit belongs to `ast_self_audit`'s blocklist/check logic (plus the two top-level `import ast` / `import sys` statements).
