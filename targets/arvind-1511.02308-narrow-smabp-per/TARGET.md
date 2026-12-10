---
source: "V. Arvind and S. Raja, 'Some Lower Bound Results for Set-Multilinear Arithmetic Computations', arXiv:1511.02308v1 (Section 6, lines 1528–1531) / Chicago J. Theor. Comput. Sci. 2016, Article 6"
status: reported
owner: attack-279
updated: 2026-12-10T07:18:00Z
identifiers:
  - "arXiv:1511.02308"
  - "DOI:10.4086/cjtcs.2016.006"
---

# Narrow Set-Multilinear ABPs and Few-Proof-Tree Set-Multilinear Circuits for the Permanent (`arvind-1511.02308-narrow-smabp-per`)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1511.02308/sm-journal_nov6.tex`, Section 6 (*Summary and open problems*, lines 1528–1531):

> Some interesting open questions arise from our work: can we show lower bounds for $f(n)$-narrow set-multilinear ABPs for $f(n)=O(n)$? Another question is proving lower bounds for set-multilinear circuits with polynomially (or even $O(n)$) many proof trees computing $\PER_n$.

Supporting definitions in the same source:
- **Type width & $w(d)$-narrow** (Section 3, lines 450–454 & Definition 8, lines 547–551): For a set-multilinear ABP computing a degree-$d$ polynomial in $\mathbb{F}[X]$ with $X = \bigsqcup_{i=1}^d X_i$, each layer-$k$ node $v$ computes a set-multilinear polynomial over $\bigsqcup_{i\in I_v} X_i$ (the *type* $I_v$ of $v$), the *type width* at layer $k$ is the number of distinct types at layer $k$, and the ABP is *$w(d)$-narrow* if the type width at layer $d - w(d)$ is $O(w(d))$. (In Theorem 9 `\label{lb-smabp}` / Remark 11 / Corollary 12 `\label{cor:lb-smabp}`, Arvind–Raja prove $2^{\Omega(n^{1/4})}$ / $2^{n^{\Omega(1)}}$ size lower bounds for $\PER_n$ and $\DET_n$ when $w(n) = n^{1/2 - \varepsilon}$.)
- **Proof tree types** (Section 5, Definition 24 lines 1128–1140 & Theorem 32 `\label{thm:sm-pt-decom}`, lines 1488–1516): Theorem 32 and Corollary 33 measure the number $r$ of distinct *proof tree types* (binary index-set trees on $[n]$), proving $s = \Omega(2^{n^{1/4}/\log n})$ for $\PER_n$ (or $\DET_n$) when $r \le n^{1/2-\varepsilon}$.

## Origin Year & P-vs-NP Connection

- **Origin year:** **2015** (`arXiv:1511.02308v1`, published in *Chicago J. Theor. Comput. Sci.* 2016, Article 6).
- **Connection to P vs NP / VP vs VNP:** Set-multilinear circuits and ABPs are a major structured frontier toward Valiant's $\mathsf{VP} \neq \mathsf{VNP}$ conjecture (the algebraic analogue of $\mathsf{P} \neq \mathsf{NP}$). As noted in `arXiv:1511.02308` Abstract & Section 1, proving superpolynomial lower bounds for general set-multilinear ABPs computing $\PER_n$ implies superpolynomial lower bounds for both general set-multilinear circuits (via Theorem 2's depth reduction) and noncommutative arithmetic circuits computing the Permanent; restricting to $O(n)$-narrow ABPs or $\operatorname{poly}(n)$ proof-tree-type circuits for $\PER_n$ bridges the $n^{1/2-\varepsilon}$ regime and unrestricted set-multilinear ABPs / $\sum\mathsf{smABP}$.

## Gate 1–3 Novelty Receipts

- **Gate 1 (`2026-11-29T10:21:00Z`, `scout-11`):** `0` collisions on `1511.02308` across `watch/snapshots/**` and `isitsolved`; confirmed `2312.15874v3` (`CKSS24`) covers only $F_{n,n}, NW_{n,d}, G_{n,n}$ (not $\PER_n/\DET_n$ or narrow smABPs).
- **Gate 2 (`2026-12-09T20:04:50Z`, `watch-k`, `notes/novelty-gate2.md`):** **`PASS — NOVEL / OPEN`** (flagged `openai/math` `#379` quasipolynomial bound for $\PER_n$ outside char $2$, requiring exponential $2^{n^{\Omega(1)}}$ bounds).
- **Deep Gate 2.5 & Refreshed Gate 3 (`2026-12-10T07:10:48Z`, `watch-l`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`):** **`PASS — 100% NOVEL`** (`0` collisions across `openai/math` `#379` verbatim `CONTENTS.md` L9170, all `5` `OpenCitations` citers of `10.4086/cjtcs.2016.006`, `CKSS24` `2312.15874v3`, `RR20`, `2509.10725`, `2109.10094`, Dec 2026 `2612.14642`/`2612.14818`, all GitHub campaign HEADs, `hexagonmath` `3,036` + RSS, `isitsolved`, `lefttosolve` `62,736`, `ECCC 2026` `TR26-367`, `viXra`/`ai.viXra`, and web). *(Deduplication note: sibling folder `targets/arvind-1511.02308-set-multilinear-proof-trees` is parked and cross-linked here.)*

## Settlement Summary (`attack-279`, `2026-12-10T07:18:00Z`)

- **Status:** `reported` — Complete unconditional **exponential** resolution of **Open Question 2** (`arXiv:1511.02308v1` §6, L1529–1531) over **every** field $\mathbb{F}$ (including $\operatorname{char}(\mathbb{F}) = 2$) for **both** $\mathrm{PER}_n$ and $\mathrm{DET}_n$, plus unrestricted $\sum\mathsf{ROABP}$ bounds, balanced-layer narrow smABP bounds, and an explicit barrier for Open Question 1.
- **`PROOF.md`:**
  1. **Lemma 1 (Partition-Independent Full-Rank Projection $M_A(Z, Y)$):** Maps $\mathrm{PER}_n$ and $\mathrm{DET}_n$ to $Q(Z, Y) \in \mathbb{F}(Y)_{\mathrm{sm}}[Z_1, \dots, Z_d]$ ($d = 2\lfloor n/4\rfloor$, $|Z_a|=2$) with exact $\mathrm{rk}_w(Q) = 1$ for **all** balanced $w \in \{-1,+1\}^d$ in every characteristic (incl. char $2$), bypassing the $m \le 4$ Hall-split barrier of naive restrictions.
  2. **Lemmas 2–4 & Theorem 1 / Corollaries 1a–1b (Verbatim Resolution of Open Question 2):** Laminar-uniqueness decomposition + projection collapse + direct LCA-closure tree-cluster DAG factorization (avoiding Arvind–Raja Lemma 29's $O(\log n)$ formula blowup) yields $s > \frac{1}{2}\cdot 2^{\sqrt{r}/512}$ whenever $256 \le r \le d/2$ and $d/r > 20\log_2(t\sqrt{2d})$. For $t \le C_0 n^c$ proof-tree types (including $O(n)$ and $\operatorname{poly}(n)$): $s \ge 2^{\Omega(\sqrt{n/((c+1)\log n)})}$; for sub-exponential $t \le 2^{n^\alpha}$ ($\alpha \in (0, 1)$): $s \ge 2^{\Omega(n^{(1-\alpha)/2})}$.
  3. **Corollary 1c (Unrestricted $\sum\mathsf{ROABP}$ for $\mathrm{PER}_n$ and $\mathrm{DET}_n$):** Any sum of arbitrarily many row-wise ROABPs computing $\mathrm{PER}_n$ or $\mathrm{DET}_n$ over any field $\mathbb{F}$ requires total width $W \ge 2^{\Omega(n^{1/3})}$ (and max-width $2^{\Omega(\sqrt{n/((c+1)\log n)})}$ for $t \le C_0 n^c$).
  4. **Theorem 2 & Proposition 3 (Balanced-Layer Narrow smABPs & Open Question 1 Barrier):** Any smABP computing $\mathrm{PER}_n$ or $\mathrm{DET}_n$ with type width $t \le n^{1/2-\varepsilon}$ at any balanced layer $k \in [\alpha n, (1-\alpha)n]$ (e.g., $k = \lfloor n/2\rfloor$) requires width $W_k \ge 2^{\Omega(\sqrt{\alpha}\, n^\varepsilon)}$. Conversely, Proposition 3 proves that $O(n)$ cyclic intervals defeat every single-word relative-rank measure $\mathrm{rk}_w$ (excess $\le 2L$, plus explicit rank-$d/2$ full-rank witness $H$); Open Question 1 ($O(n)$-narrow smABPs) remains open.
- **Verification:** `.venv/bin/python -B -W error -u targets/arvind-1511.02308-narrow-smabp-per/verify.py` exits `0` (`ALL SUITES PASSED: PASS`, Suites 1–6); pure stdlib `['fractions', 'itertools', 'math', 'random']`, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`.

