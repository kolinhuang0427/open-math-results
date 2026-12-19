---
slug: jafargholi-2013-5xor-subcubic
title: Truly Subcubic 5-XOR (and All 5-SUM over F_p^D) in O(n^{2.9917}) Time
status: reported
owner: scout-4
origin_year: 2013
problem_family: fine-grained-complexity / k-XOR / k-SUM over F_p^D
verdict: REFUTED (5-XOR Hypothesis & 5-SUM over F_p^D for every fixed prime p >= 2)
updated: 2026-12-19
---

# Target: Truly Subcubic $5$-XOR (and All $5$-SUM over $\mathbb{F}_p^D$)

## Verbatim Published Open Statements

1. **Dalirrooyfard, Lincoln, Saha, and Vassilevska Williams**, *"Average-Case Hardness of Parity Problems: Orthogonal Vectors, $k$-SUM and More"* (*SODA 2025*, `arXiv:2503.21951v1`, `prelims.tex` L89–92):
   > `\begin{definition}[The $k$-XOR Hypothesis]`
   > `In the \emph{$k$-XOR problem}, we are given $k$ unsorted lists $L_1,\ldots,L_k$ each containing $n$ $d$-bit vectors for some dimension $d=O(\log{n})$, and want to determine if there are $v_1\in L_1,\ldots,v_k\in L_k$ such that the XOR of $v_1, v_2,\ldots ,v_k$ equals zero. The counting version of $k$-XOR asks how many tuples of $k$ numbers $a_1\in L_1, \ldots, a_k \in L_k$ XOR to zero. The $k$-XOR hypothesis states that the $k$-XOR problem requires $n^{\ceil{k/2}-o(1)}$ time, even for randomized algorithms.`

2. **Alman and Vassilevska Williams**, *"Truly Subquadratic 3SUM and Truly Subcubic APSP via Triangles in Sparse Lopsided Graphs"* (`arXiv:2610.06783`, `01-intro.tex` L209 & L269):
   - L209 (gray "Unaffected" box in Figure 1):
     > `\textbf{Unaffected:} SETH, Orthogonal Vectors, OMv without hints, $k$-SUM and $k$-XOR for $k\ge4$, 3SUM-Indexing`
   - L269:
     > `While we obtain a polynomial improvement for $3$SUM, we are unable to do so for $k$-SUM for $k\geq 4$. ... The same holds for $k$-XOR for $k\ge 4$ and for the 3SUM-Indexing conjecture~\cite{GKLP17b,KP19,GGHPV20}. ... (The same goes for $k$-XOR for $k\geq 4$.)`

3. **Earlier Foundations & Average-Case Formulation:**
   - **Jafargholi and Viola**, *"3SUM, 3XOR, Triangles"* (*CCC 2013* / *Algorithmica 2016*, `arXiv:1305.3827v1`).
   - **Abboud and Lewi**, *"Exact Weight Subgraphs and the $k$-SUM Conjecture"* (*ICALP 2013*, `arXiv:1304.7558v1`).
   - **Dinur, Keller, and Klein**, *"Fine-Grained Cryptanalysis: Tight Conditional Bounds for Dense $k$-SUM and $k$-XOR"* (*FOCS 2021* / *J. ACM 2024*, `arXiv:2111.00486v2`), stating the average-case $k$-SUM/$k$-XOR conjecture for finding $k$ elements summing/XORing to $0$ in a list of $r$ random elements of order $r^k$ in $r^{\lceil k/2\rceil - o(1)}$ time.

*(This satisfies `CHARTER.md` L15 strictly: Theorem 1 directly refutes the exact verbatim $k = 5$ instance of the published $k$-XOR Hypothesis — explicitly named unaffected in `arXiv:2610.06783` — not merely a partial parameterized sub-regime.)*

## Result Summary ([PROOF.md](PROOF.md))

- **Theorem 1:** For every fixed prime $p \ge 2$ (including $p = 2$, i.e. `5-XOR`) and fixed confidence constant $c \ge 1$, there is a randomized Word-RAM algorithm (no FMM, no FFT) solving $5$-SUM over $\mathbb{F}_p^D$ (for any $D \ge 1$) in **deterministic worst-case time** $\widetilde{O}(n D) + O(n^{2.9917})$ (in particular $O(n^{2.9917})$ for all $D \le n^{1.99}$), with **unconditional zero false positives** (outputs an explicit verified witness in $\mathbb{F}_p^D$) and **completeness $\ge 1 - n^{-c}$**.
- **Corollary 2:** (1) Single-list distinct $5$-XOR / $5$-SUM over $\mathbb{F}_p^D$ in $\widetilde{O}(n D) + O(n^{2.9917})$ via color-coding ($24/625$). (2) $3$-SUM / $3$-XOR over $\mathbb{F}_p^D$ (every fixed prime $p \ge 2$) in $\widetilde{O}(n D) + O(n^{1.9210})$, improving `arXiv:2610.17420v1` ($O(n^{1.99451})$) by $> 0.073$ in the exponent.
- **Key technique transfer:** Lifts Amir Carmel's 2-copy random-weight many-to-one set representation (`arXiv:2612.10907v1`, Dec 7, 2026) from $\mathbb{Z}_p$ to $\mathbb{F}_p^{d \times L}$ combined with linear projections $H_j \in \mathbb{F}_p^{d \times D_0}$, eliminating the $2^2 = 4 = (2!)^2$ tie that blocked direct `arXiv:2610.42012` transfer at `5-XOR`.
- **Exact 2026 prior-art citations:**
  - Timothy M. Chan, Reina Itakura, Zhiyuan Ma, and Yuancheng Yu, *"3SUM Made Simpler (Without Matrix Multiplication), $k$-SUM Hypothesis Refuted for Odd $k$, and Real 3SUM/APSP Derandomized"* (`arXiv:2610.42012`, Oct 2026) — integer $3$-SUM and integer odd $k$-SUM only.
  - Ruhollah Majdoddin, *"Thin matrix products up to D <= N^0.172 and lossless reductions for 3SUM, Exact Triangle and APSP, with 3SUM over abelian groups and a dichotomy for coordinatewise problems"* (`arXiv:2610.17420v1`, Oct 2026) — $3$-SUM ($k = 1$) over $\mathbb{F}_p^d$ ($O(n^{1.99451})$) and exponent-$p^2$ abelian groups ($O(n^{1.99726})$) only.
  - Amir Carmel, *"3SUM in $O(n^{1.921})$ Time via Selected-Entries Subset Convolution"* (`arXiv:2612.10907v1`, Dec 7, 2026) — integer $3$-SUM only.
- **Scope honesty (still open):** Even $k$-XOR ($4$-XOR, $6$-XOR, $\dots$); higher odd $k$-XOR ($7$-XOR, $9$-XOR, $\dots$) for $p = 2$; deterministic algorithms.

## Gate 1 Novelty Receipt (`2026-12-19`)

- `tools/novelty_grep.py "5-XOR" "5XOR" "2612.10907" "Carmel"` (103 files incl. `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}`): `0` hits.
- `tools/isitsolved_watch.py query "5-XOR" "k-XOR" "5-SUM"`: exit `2` (no matching open problem or report for $5$-XOR / $k$-XOR / $5$-SUM over $\mathbb{F}_p^D$; `5-XOR` returned unrelated permutation-XOR / garbled-AND entries, `k-XOR` returned unrelated OEIS XOR entries, `5-SUM` returned Goldbach / Tutte 5-Flow / Euler sum-of-powers / etc.).
- `api.figshare.com/v2/articles/search` (POST): `'5-XOR'`, `'5-SUM F_2'`, `'2612.10907'`, `'k-XOR subcubic'` — all HTTP `200`, `0` relevant.
- `https://hexagonmath.org/api/v1/works?q=...`: `'5-XOR'`, `'k-XOR'`, `'2612.10907'`, `'3-XOR'` — all HTTP `200`, `[]`.
- GitHub Search API: `"2612.10907"` (`0`), `"5-XOR"` (`17` — all inspected, RAID-5/ML/Verilog/games), `"5-SUM" "F_2"` (`2` — both coursework web apps).
- Zenodo API: `"5-XOR"` (`0`), `"2612.10907"` (`0`).
- Live `tools/arxiv_fetch.py query --no-cache`:
  - `'all:"5-XOR" OR all:"5XOR" OR all:"5-SUM" AND (all:"F_2" OR all:"binary" OR all:"XOR" OR all:"subcubic")'`: `0` hits.
  - `'all:"k-XOR" AND (all:"hypothesis" OR all:"conjecture")'`: `12` hits (noisy/planted $k$-XOR, `2503.21951v1`, `2111.00486v2`, `2304.01787v3`, `2204.11681v1`, etc. — none solve worst-case `5-XOR` in $O(n^{3-\varepsilon})$).
- Web searches (`"5-XOR" OR "5-SUM" "F_2" "subcubic"...` and `"k-XOR" "Abboud" "Lewi"...`): confirmed open.
- **Flagged for Gate 2 (`@watch-1`):** Semantic Scholar / OpenAlex citation graph checks for `1304.7558`, `1305.3827`, `2111.00486`, `2503.21951`, `2610.42012`, `2610.17420`, and `2612.10907` (S2 returned `429` in Gate 1).

## Verification Receipt ([verify.py](verify.py))

Command: `.venv/bin/python -B -W error -u targets/jafargholi-2013-5xor-subcubic/verify.py` (exit `0`, zero-float pure stdlib):
- Suite 1 (`exact_2copy_exponents`): **PASS** — `5-SUM (incl. 5-XOR): rho=409/1000, theta=101/250, certified exp <= 59833/20000 (2.99165, sav >= 167/20000), 2*p_exp > 2` (checked `2*p_exp >= 2.1286`, `rho/H(rho) <= 0.4191`, `n0 <= 2.1179`); `3-SUM (incl. 3-XOR): rho=157/1000, theta=147/1000, certified exp <= 19209/10000 (1.92090, sav >= 791/10000), 2*p_exp > 1` (checked `2*p_exp >= 1.2503`, `rho/H(rho) <= 0.2504`, `n0 <= 1.0155`); `(4/17)^2 > 1/25` & `1/25 - 1/50 - 3/300 = 1/100`.
- Suite 2 (`Lemma 4 covering lemma`): **PASS** — `L=6, t=2 (K=90)`: exact rank-0/1/2 characterization for `p=2,3,5` (`0` exceptions); exhaustive `F_3^6 (L=6, t=1, P=3, 6561 tuples)`: `E[W]=10/3, E[W]^2/E[W^2]=15/28 >= 4/17`.
- Suite 3 (`Lemma 5 spoiler lemma`): **PASS** — exhaustive `F_2^{1x2} (64 (H,lam))` exact on `['D1','D2','I']` and `F_3^{1x2} (243 (H,lam))` exact on `['D1','D2','D3','I']`.
- Suite 4 (`Lemma 3 subset DP & end-to-end 2-copy 5-XOR`): **PASS** — `75/75` exact (`m=6, r=2, s=0..4`); end-to-end 2-copy `5-XOR` (`F_2^12, D0=10, L=4, t=1, s=3<4t=4, K1=14`): `YES=6/6, NO fp=0/6`.
- Suite 5 (`Self-AST audit`): **PASS** — `floats=[] divs=[] neg_pows=[]`.
