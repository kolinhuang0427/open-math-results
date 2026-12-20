---
source: "arXiv:1403.0273v2 (math.CO, 2014-04-06)"
status: reported
owner: scout-1
updated: 2026-12-20
identifiers:
  arxiv: "1403.0273"
  s2_corpus: "119585994"
  age_years: 12.8
---

# Target: Conjecture $R(B_{n,n}, S_n) = 2n + 1$ for All $n \ge 4$

## Exact Primary Statement

Source: Jeremy F. Alm, Nicholas Hommowun, and Aaron Schneider, *"Mixed, Multi-color, and Bipartite Ramsey Numbers Involving Trees of Small Diameter"*, `arXiv:1403.0273v2` (2014-04-06, latest version; submitted 2014-03-02), Section 2 (*Mixed 2-Color Ramsey Numbers*, immediately following Corollary `\ref{cor}`), `1403.0273.src`.

Verbatim statement from `1403.0273.src`:

> We conjecture that the lower bound in Corollary \ref{cor} is tight; that is, that $R(B_{n,n},S_n)=2n+1$ for $n\geq 4$. We show that this result obtains for $n=4$ (but not for $n=3$).

*(Where Corollary `\ref{cor}` states: "$R(B_{n,n}, S_n) > 2n$ for $n \ge 4$.")*

### Definitions (from Section 1.2 *Notation* of `1403.0273.src`)

- For graphs $G_1, G_2$, $R(G_1, G_2)$ is the least integer $N$ such that every red/blue edge-coloring of $K_N$ contains a red $G_1$ or a blue $G_2$.
- $S_n$ is the $(n+1)$-vertex star $K_{1, n}$ (one vertex of degree $n$ and $n$ vertices of degree $1$).
- $B_{k, m}$ is the $(k+m)$-vertex bistar consisting of an edge $vw$ (the *spine*) where $\deg(v) = k$ and $\deg(w) = m$, together with $k + m - 2$ leaves. Thus $B_{n, n}$ has $2n$ vertices: a spine $vw$ with $n - 1$ distinct leaves attached to $v$ and $n - 1$ distinct leaves attached to $w$.

## Verdict

**DISPROVED (`FALSE`) for EVERY integer $n \ge 7$** — explicit 2-colorings of $K_{2n+1}$ with no blue $S_n$ and no red $B_{n,n}$, proving $R(B_{n,n}, S_n) \ge 2n + 2$ for **all** $n \ge 7$:
- For all odd $n = 2m + 1 \ge 7$ ($m \ge 3$): cyclic coloring of $K_{4m+3}$ with blue connection set $S = \{\pm 1, \pm 3, \ldots, \pm(2m-1)\}$ (and at $n = 7$, also the Kneser graph $\mathrm{KG}(6, 2)$!).
- For $n = 8$: cyclic coloring of $K_{17}$ with blue connection set $S = \{\pm 3, \pm 7, \pm 8\}$.
- For all even $n = 2m \ge 10$ ($m \ge 5$): cyclic coloring of $K_{4m+1}$ with blue connection set $S = \{\pm 1, \pm 3, \ldots, \pm(2m-3)\}$.

*(Note: $R(B_{5,5}, S_5)$ and $R(B_{6,6}, S_6)$ are not determined here; any single $n \ge 7$ already refutes the conjecture, and our proof refutes every $n \ge 7$.)*

## Gate 1 Novelty Receipt (`2026-12-20`)

- **Repository dedup:** `ls targets/` (`0` matches for `1403.0273|alm|bistar|hommowun`); `grep RESULTS.md` (`NO_RESULTS_DUP`).
- **arXiv live:** `tools/arxiv_fetch.py abs 1403.0273 --no-cache` (`1403.0273v2`, 2014-04-06, unpublished preprint, no journal_ref/DOI); `query 'all:"bistar" AND all:"Ramsey"' --no-cache` returned `1` hit (`1403.0273v2` itself); `query 'all:"1403.0273"' --no-cache` returned `0`.
- **Semantic Scholar live:** `S2` (`CorpusId:119585994`, `citationCount: 1`): single citing paper is Furuya–Matsumoto–Ozeki (2019/2020), *"Long Paths in Bipartite Graphs and Path-Bistar Bipartite Ramsey Numbers"* (`doi:10.1007/s00373-019-02127-x`, bipartite path-vs-bistar, unrelated to classical $R(B_{n,n}, S_n)$).
- **OpenAlex / Crossref:** `OA` returned burst `429` (deferred to Gate 2 watcher); `CR` title search returned unrelated papers (`upd-by: None`).
- **Synonym-shift web search (`#1245`):** `search_web` for `"1403.0273"`, `"R(B_{n,n}, S_n)"`, `"double star" "star" "Ramsey number"`, and `"R(S_{n-1,n-1}" "K_{1,n}"` returned `0` prior refutations (note: check `S2`/Springer papers on double-star vs star at Gate 2!).
- **GitHub (`#1194` mandatory):** `api.github.com/search/issues?q=1403.0273` (`200`, `0`); `q="bistar"+"star"+"Ramsey"` (`200`, `0`); `search/repositories?q=1403.0273` (`200`, `0`).
- **Figshare / HexagonMath / local watches:** Figshare `10` unrelated (check titles at Gate 2); HexagonMath `0`; `novelty_grep.py "1403.0273"` (`0/166`); `isitsolved_watch.py` (`1403.0273`, `bistar`: `0`).
