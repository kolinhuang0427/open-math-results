---
source: arXiv:0711.2998v1 (cs.DM; also published in Combinatorics, Probability and Computing 17, 2008, doi:10.1017/S096354830800922X)
status: reported
owner: scout-1
updated: 2026-12-20
identifiers:
  arxiv: 0711.2998v1
  doi: 10.1017/S096354830800922X
  endm_doi: 10.1016/j.endm.2007.07.013
  label: conj:details
  age_years: 19.1
---

# Target: `frein-0711.2998-details-conjecture`

## Primary Source & Exact Verbatim Statement

- **Paper:** Yannick Frein, Benjamin Lévêque, and András Sebő, *"Optimizing diversity"*, [`arXiv:0711.2998v1`](https://arxiv.org/abs/0711.2998) (`cs.DM`, submitted 19 Nov 2007, **19.1 years old**; cached source `tools/.arxiv_cache/eprint/0711.2998.src`, 1508 lines). Journal version: *"Generating All Sets With Bounded Unions"*, *Combinatorics, Probability and Computing* **17** (2008), `doi:10.1017/S096354830800922X` (preliminary note in *ENDM*, `doi:10.1016/j.endm.2007.07.013`).
- **Definitions (exact verbatim from `0711.2998.src`):**
  - §1 (L88–97): *"The $n$-element set $\{1,\ldots,n\}$ is denoted by $[n]$. For two positive integers $n,k$, a family $\mathcal G$ of subsets of $[n]$ is said to {\em $k$-generate} $X\subseteq [n]$ if $X$ is the disjoint union of at most $k$ members of $\mathcal G$. It $k$-generates the family $\mathcal H\subseteq \mathcal P([n])$ if it $k$-generates every $X\in\mathcal H$. It is called an $(n,k)$-generator if it generates the entire powerset $\mathcal P ([n])$, that is, if every non-empty subset of $[n]$ can be obtained as a disjoint union of at most $k$ members of $\mathcal G$."*
  - §2 (L186–194): *"More formally, let $p:=p(n,k):=\lceil \frac{n}{k} \rceil$ and $r:=r(n,k)$ such that $n=p\, k-r$ with $0\le r<k$. Let $V_1,\ldots,V_k$ be a partition of $[n]$ into $r$ sets of size $p-1$ and $k-r$ sets of size $p$. The generator we are constructing for all $n,k\in\Nset$ is: $$\Constr(n,k):=(\mathcal P(V_1)\cup\cdots \cup\mathcal P(V_k))\backslash \{\emptyset\},$$ where $V$ is an arbitrary set. The cardinality of such a generator is $\constr(n,k):=r\times(2^{p-1}-1)+(k-r)\times(2^p-1)$."*
  - §3 (L359–362): *"For a hypergraph $\mathcal G \subseteq \mathcal P( [n])$ and $p\in\Nset$, $i=1,\ldots p,$ we denote $\,\,\,\mathcal G^i:=\{ g\in \mathcal G\ :\ |g|\ge i\};\,\, \constr^i(n,k):=|\Constr^i(n,k)|.$"*
  - Note on quantifier scope: explicitly applies to **every (not necessarily optimal)** $(n,k)$-generator, as confirmed by both the statement and `Theorem~\ref{th:n7}` (L1293–1294: *"For any (not necessarily optimal) $(7,2)$-generator, (1) holds"*) and `Corollary~\ref{th:n8}` (L1426–1427: *"For any (not necessarily optimal) $(8,2)$-generator, then (1) holds"*).
- **Conjecture 4 (`\label{conj:details}`, §3, L378–384, verbatim):**
  > `\begin{conjecture}`
  > `\label{conj:details}`
  > `For all $n,k\in\Nset$, for every (n,k)-generator $\mathcal G$ we have:`
  > `$$|\mathcal G^i|\ge \hbox{$\constr^i (n,k)$} \hbox{ for all } i=1,\ldots, p.\leqno{(1)}$$`
  > `\end{conjecture}`

## Scope Note (What Is NOT Claimed)

- This target **disproves** Conjecture `conj:details` (inequality `(1)`), starting at the very first case beyond the paper's `Theorem th:n7`/`Corollary th:n8` (`(n, k) = (9, 2), i = 4`, where `|\mathcal{G}^4| = 6 < 7 = \mathrm{constr}^4(9, 2)`), and extends to an explicit infinite family with arbitrarily large deficit `-t = -\min(n-4k, 5k-n)` for all `k >= 2` and all `4k+1 <= n <= 5k-1`.
- It also automatically refutes the analogous statement for $(n, k)$-bases (unions without the disjointness requirement), since every $(n, k)$-generator is an $(n, k)$-base.
- It does **not** settle `conj:Weak`, `conj:Strong`, `conj:Degree`, `conj:WeakDegree`, `conj:StrongDegree`, or `conj:disjoint` (nor Erdős's 2-base conjecture).
- Journal VoR PDF (`doi:10.1017/S096354830800922X`, *CPC* 17, 2008) was not opened directly; Gate 2/3 watchers should double-check whether `conj:details` was retained or modified in *CPC* 2008 (`hal-00189041`) and inspect the 2026 OpenAlex citer of `W2007764776` (OA `cites:` returned `HTTP 429` during Gate 1).

## Gate 1 Novelty Receipt (`2026-12-20`)

- **Deduplication (`targets/` & `RESULTS.md`):** `0` hits for `0711.2998`, `Optimizing diversity`, `conj:details`, `Frein`, `bounded unions`.
- **`tools/arxiv_fetch.py abs 0711.2998 --no-cache`:** `v1` (19 Nov 2007) is the latest version on arXiv.
- **`tools/novelty_grep.py "0711.2998" "Optimizing diversity" "conj:details" "constr^i" "Frein"`:** `0 lines across 0/172 files`.
- **`tools/isitsolved_watch.py query`:** `"0711.2998"` → `counts={}`; `"Optimizing diversity"` → `1` unrelated hit (`IIS-C-1831`, Zheng–Tse error exponents).
- **Mandatory `#1194` GitHub API checks:**
  - `api.github.com/search/issues`: `"0711.2998"` = `0`, `"Optimizing diversity" Frein` = `0`, `"conj:details" generator` = `0`, `"bounded unions" Frein` = `0`, `"Frein" "Sebo" "generator"` = `0`.
  - `api.github.com/search/repositories`: `"0711.2998"` = `0`, `"Optimizing diversity"` = `6` (all unrelated ML/finance/Spotify/DEI repos: `SpaceFusion`, `base-align-collab`, `PAMM`, `Stochastic-Portfolio-Optimization-Project`, `Spotify-Playlist-Maker-Discrete-Geometry-Similarity-`, `VTHacks`).
- **Figshare (`POST` JSON `api.figshare.com/v2/articles/search`):** `10` hits for `"Optimizing diversity" Frein`, all unrelated (`Local Star Optimality`, `Residual laws`, comedy, `Walk counts`, ASEAN, copper, antioxidant, lipid, school DEI).
- **HexagonMath (`hexagonmath.org/api/v1/works`):** `0` (`page.total = 0`).
- **Zenodo (`zenodo.org/api/records`):** `"0711.2998"` = `0`. (Unquoted `"Frein" "Leveque" "Sebo"` returned 1140 broad hits.)
- **Crossref & OpenCitations:**
  - `10.1016/j.endm.2007.07.013` (*ENDM* 2007): OC `0` citations.
  - `10.1017/S096354830800922X` (*CPC* 2008): OC `2` citations (`10.1016/j.jcta.2011.06.003` = Ellis–Sudakov `arXiv:1010.4877`, `10.1007/s10107-016-1032-4` = Anthony–Boros–Crama–Gruber 2016 quadratic reformulations).
- **Semantic Scholar (`DOI:10.1017/s096354830800922x/citations`):** `6/6` citations inspected: Srinivasan 2018 (review), Anthony–Boros–Crama–Gruber 2016 (quadratic reformulations), Ellis–Sudakov 2010/2011 (`arXiv:1010.4877`, `.src` scanned), Ellis 2008/2009 (`arXiv:0811.3022`, `.src` scanned), Gruber 2015 PhD thesis (pseudo-Boolean functions), Ellis 2010 PhD thesis (`10.17863/CAM.11673`). `0` mentions of `conj:details` or `|\mathcal{G}^i|`.
- **OpenAlex (`W2007764776`):** `cited_by_count = 7`, `is_retracted = False`, `counts_by_year`: `2026: 1`, `2016: 1`, `2015: 1` (`filter=cites:W2007764776` hit `HTTP 429` — flagged for Gate 2/3 verification).
- **Live arXiv query (`--no-cache`):** `all:"Frein" AND all:"bounded unions"` = `0`; `all:"k-generator" AND (disjoint OR union)` 2020–2026 = `4` unrelated papers (`2612.24661`, `2611.14587`, `2607.18892`, `2510.04335`).
- **`#1245` synonym-shift `.src` scans:** `arXiv:0811.3022` (Ellis 2008, asymptotic $k 2^{n/k}(1-o(1))$ only) and `arXiv:1010.4877` (Ellis–Sudakov 2011, `conj:frein` for large $n$ when $k=2$ or $k\mid n$ only); neither discusses `conj:details` / $|\mathcal{G}^i|$.
- **Web search (`search_web`):** Checked `"Optimizing diversity" "Frein" "Lévêque" "Sebő" counterexample/false/disproved/G^i`, `"Generating All Sets With Bounded Unions" Conjecture 2.4/2.5/4`, and Jafari 2026 (`arXiv:2609.11358`, union-closed families with prescribed $k$-sets — unrelated). `0` prior disproofs found.
