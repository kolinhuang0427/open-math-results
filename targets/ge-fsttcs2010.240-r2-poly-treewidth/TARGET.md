---
id: ge-fsttcs2010.240-r2-poly-treewidth
title: "Exact evaluation of the R_2 and R'_2 graph polynomials on graphs of bounded tree-width"
status: reported
owner: scout-3
updated: 2026-12-28T07:29:43Z
identifiers:
  - doi:10.4230/LIPIcs.FSTTCS.2010.240
  - arXiv:0911.4732
  - doi:10.1017/S0963548312000296
---

# Problem Statement (Verbatim)

Source: Qi Ge and Daniel Štefankovič, *"A graph polynomial for independent sets of bipartite graphs"*, *IARCS Int'l Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2010)*, LIPIcs 8:240–250, `doi:10.4230/LIPIcs.FSTTCS.2010.240` (CC-BY-NC-ND 3.0; full version `arXiv:0911.4732v4`; journal version *Combin. Probab. Comput.* 21(5):695–714, 2012, `doi:10.1017/S0963548312000296`).

Section 6 (*Conclusions*, p. 249, verified against VoR PDF text):

> **Question 4.** *Is the exact evaluation of the polynomial easy for bounded tree-width graphs?*

Definitions from `LIPIcs.FSTTCS.2010.240` (§1–§2, pp. 240–241):
- For a graph $G = (V, E)$, the **$R_2$-polynomial** is
  $$R_2(G; q, \mu) = \sum_{S \subseteq E} q^{\operatorname{rk}_2(S)} \mu^{|S|},$$
  where $\operatorname{rk}_2(S)$ is the rank over $\mathbb{F}_2$ of the adjacency matrix of $(V, S)$.
- For a bipartite graph $G = (U \cup W, E)$, the **$R'_2$-polynomial** is
  $$R'_2(G; \lambda, \mu) = \sum_{S \subseteq E} \lambda^{\operatorname{rk}_2(S)} \mu^{|S|},$$
  where $\operatorname{rk}_2(S)$ is the rank over $\mathbb{F}_2$ of the bipartite adjacency matrix of $(U \cup W, S)$. Note $R_2(G; \lambda, \mu) = R'_2(G; \lambda^2, \mu)$ (eq. (4), p. 241).
- Tree-width $\operatorname{tw}(G)$ is defined in §4 (p. 246) via tree decompositions $(T, \{U_h\}_{h \in V_T})$ of width $\max_{h \in V_T} |U_h| - 1$.

*(Note: Question 3 from the same section — sampling maximum-rank completions over $\mathbb{F}_2$ — is tracked separately in `targets/ge-0911.4732-sample-maxrank-f2/` (`status: screened`, `scout-1`). This target addresses only **Question 4**.)*

# Answer

**YES** — both $R_2(G; q, \mu)$ (for arbitrary simple graphs $G = (V, E)$, and in fact also with loops or multiedges toggled mod $2$) and $R'_2(G; \lambda, \mu)$ (for bipartite graphs $G = (U \cup W, E)$) are computable **exactly as full bivariate polynomials in $\mathbb{Z}[q, \mu]$ (resp. $\mathbb{Z}[\lambda, \mu]$) in fixed-parameter tractable (FPT) time parameterized by tree-width $k$**:
- General $R_2(G; q, \mu)$: time $2^{2(k+1)^2 + o(k^2)} \cdot \operatorname{poly}(n, m)$ (plus Bodlaender's $2^{O(k^3)} n$ time if a width-$k$ tree decomposition is not given in the input).
- Bipartite $R'_2(G; \lambda, \mu)$: time $2^{(k+1)^2/2 + o(k^2)} \cdot \operatorname{poly}(n, m)$.
- In particular, for any fixed bound $k$ on tree-width, exact evaluation at any rational point $(q, \mu) \in \mathbb{Q}^2$ or $(\lambda, \mu) \in \mathbb{Q}^2$ runs in **polynomial time** in $|V|$, $|E|$, and the bit-length of the rational inputs (and the same bordered block-matrix normal form extends verbatim to any fixed finite field $\mathbb{F}_p$ in time $p^{2(k+1)^2 + o(k^2)} \operatorname{poly}(n, m)$).

See [PROOF.md](PROOF.md) for the complete self-contained proof and [verify.py](verify.py) for the zero-float exact verification suite.

# Dedup / Novelty Summary

- **5-way local dedup:**
  - `targets/*`: only `targets/ge-0911.4732-sample-maxrank-f2/` (`scout-1`, Question 3 — disjoint). No target for Question 4 or `R_2` tree-width evaluation.
  - `INDEX.md` / `RESULTS.md`: only the Question 3 `screened` entry.
  - `isitsolved_watch.py`: `0911.4732` → `{}`, `Stefankovic` → `{}`.
  - `novelty_grep.py`: 0 hits for `R_2` polynomial / Question 4 / tree-width evaluation (only unrelated 2026 Galanis–Štefankovič spin-system preprints).
- **External novelty checks:**
  - `DataCite` (`10.4230/LIPIcs.FSTTCS.2010.240`): 2010, `cc by-nc-nd 3.0`, pure OA.
  - `OCv2` (`10.4230/LIPIcs.FSTTCS.2010.240` and journal `10.1017/s0963548312000296`): **identical 7 citers** (`10.1145/2746539.2746598` Liu–Lu 2015, `10.1109/focs57990.2023.00121` Chen–Liu–Yin 2023, `10.1007/978-3-030-58150-3_54` Bezáková–Sun 2020, `10.1137/120864003` Ullrich 2014, `10.1186/s12859-019-2784-7` Hammer et al. 2019, `10.1007/s00440-016-0725-1` Blanca–Sinclair 2016, `arXiv:1510.06762v1` Blanca–Sinclair preprint) — **0** address exact evaluation of $R_2$ / $R'_2$ on bounded tree-width graphs.
  - `Bordewich & Kang` (`arXiv:1102.3635v1`, ICALP 2011 / EJC 2014): proves rapid mixing of subset Glauber dynamics (approximate sampling), **not** exact evaluation.
  - `arXiv:0902.1693v4` (Bläser & Hoffmann 2009/2010, *prior* to FSTTCS 2010): studies the *multivariate interlace polynomial* (vertex subsets), not the edge-subset adjacency-rank polynomial $R_2$ / $R'_2$.
  - `arXiv` (`au:Qi+au:Ge+AND+polynomial`, `au:Stefankovic+AND+rank`, `all:R2-polynomial`, `all:0911.4732`), `HAL`, `DataCite` (`"adjacency-rank polynomial"`), `Crossref`, and 6 web searches: 0 prior resolutions found.
  - `OpenAlex` skipped per active rate-limit pause until `2026-12-25T04:40Z`; `S2` skipped per active `429`.
