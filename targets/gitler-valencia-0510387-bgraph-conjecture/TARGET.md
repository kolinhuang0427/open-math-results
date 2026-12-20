---
source: arXiv:math/0510387v3 (v1 2005-10-18; v3 2013-08-30) / Boletín de la Sociedad Matemática Mexicana (3) 16 (2010), 73–94
status: reported
owner: scout-1
updated: 2026-12-20
identifiers:
  - arXiv:math/0510387
  - arXiv:math/0510387v3
  - arXiv:math/0510387v1
  - doi:10.48550/arXiv.math/0510387
  - openalex:W1624112934
---

# Target: Disproof of Gitler–Valencia Conjectures on $B$-Graphs and Uniform Hypergraphs (`math/0510387`)

## Primary Source Statements (Exact Verbatim Quotes)

**Paper:** Isidoro Gitler and Carlos E. Valencia, *"On bounds for some graph invariants"*, `arXiv:math/0510387v1` (18 Oct 2005; `BoundsII-070705.tex` L710–744) / `arXiv:math/0510387v3` (30 Aug 2013; `BoundsII210610.tex` L1768–1772, L1949–1953, L2010–2025, L2109–2147; cached in `tools/.arxiv_cache/eprint/math_0510387.src` and `math_0510387v1.src`, `21.2 yrs` from v1), published in *Boletín de la Sociedad Matemática Mexicana* (3) **16** (2010), 73–94. Conjecture `\ref{consecuencia2}` originates in Carlos E. Valencia, *Studies on graded rings associated to graphs*, Ph.D. Thesis, CINVESTAV-IPN, 2003 (`Conjecture 3.2.12`, **`23+ yrs`**).

**Definitions (`math_0510387.src`, `BoundsII210610.tex`, §3.1 `bgraph` L1768–1772 & §3.1.1 `Conjectures` L1949–1953, L2109–2124):**
> The *$\sigma_v$-cover* number of a graph, denoted by $\sigma_v(G)$, is the maximum natural number $m$ so that every vertex of $G$ belongs to a maximal independent set with at least $m$ vertices. Clearly, $G$ is a $B$-graph if and only if $\alpha(G) = \sigma_v(G)$ if and only if $\delta(G) = 0$, where $\delta(G) = \alpha(G) - \sigma_v(G)$.
>
> The *$\omega_e$-clique covering* number of $G$, denoted by $\omega_e(G)$, is the greatest natural number $m$ so that every edge in $G$ belongs to a clique of size at least $m$.
>
> A *hypergraph* $\mathcal{H}$ is a pair $\mathcal{H} = (V, \mathcal{E})$ where $V$ is a set of elements, called vertices, and $\mathcal{E}$ is a set of non-empty subsets of $V$ called hyperedges. We say that a hypergraph $\mathcal{H} = (V, \mathcal{E})$ is a *$r$-uniform* hypergraph if $|E| = r$ for all $E \in \mathcal{E}$. A vertex $v \in V$ of a hypergraph $\mathcal{H} = (V, \mathcal{E})$ is called isolated if $v \notin E$ for all $E \in \mathcal{E}$.
>
> A subset $M$ of vertices of $\mathcal{H}$ is called a *stable* set if no two vertices in $M$ belong to a hyperedge of $\mathcal{H}$. ... The *stability number* of a hypergraph $\mathcal{H}$ is given by $\alpha(\mathcal{H}) = \max\{|M| \mid M \subset V(\mathcal{H}) \text{ is a stable set in } \mathcal{H}\}$. The *$\sigma_v$-cover* number of a hypergraph $\mathcal{H}$, denoted by $\sigma_v(\mathcal{H})$, is the maximum natural number $m$ such that every vertex of $\mathcal{H}$ belongs to a maximal independent set of $\mathcal{H}$ with at least $m$ vertices.

**Conjecture 1 (`\label{conje-prin}`, shared counter `Conjecture 3.10` in `v3` / `2.11` in `v1`, `BoundsII210610.tex` L2010–2025; identical in `v1` L710–732 with $\alpha_v$ in place of $\sigma_v$):**
> Let $G$ be a $B$-graph ($\sigma_{v}(G)=\alpha(G)$) without isolated vertices, then
> $$\omega_{e}(G)\sigma_v(G)\leq |V(G)|.$$
> Furthermore, for all maximum stable sets $M$, there exist disjoint sets $A_j \subset V(G)$ for all $j=1,\ldots,|M|$, such that
> (i) $|M\cap A_{j}|=1$ for all $j=1,\ldots,|M|$,
> (ii) $G[A_j]$ is a clique of order $\omega_{e}(G)$ for all $i=1,\ldots,|M|$.

**Conjecture 2 (`\label{consecuencia2}`, shared counter `Conjecture 3.14` in `v3` / `2.12` in `v1`, `BoundsII210610.tex` L2139–2147; identical in `v1` L735–744 with $\alpha_v$ in place of $\sigma_v$; citing Valencia 2003 Ph.D. Thesis `Conjecture 3.2.12`):**
> Let $\mathcal{H}=(V,\mathcal{E})$ be a $r$-uniform hypergraph without isolated vertices. If $\sigma_{v}(\mathcal{H})=\alpha(\mathcal{H})$, then
> $$r\sigma_{v}(\mathcal{H}) \leq |V|.$$

**Excluded claims (`CHARTER.md` L15):**
- We refute **both** conjectures completely and unconditionally (including the main inequality $\omega_e(G)\sigma_v(G) \le |V(G)|$, its *"Furthermore"* clause even at equality, and the hypergraph conjecture $r\sigma_v(\mathcal{H}) \le |V|$). We do **not** claim to determine the minimum order of a counterexample across all $r$ or to refute the paper's proved theorems (e.g. Alon's bound $2\alpha(G) \le |V(G)|$ for $B$-graphs, which is the case $\omega_e(G) = 2$).

## Gate 1 Novelty Receipt (`2026-12-20`)

- **Dedup:** `ls targets/ | grep -iE '0510387|gitler|valencia|b-graph|bgraph|omega_e|sigma_v'` and `grep -niE '0510387|gitler|valencia|b-graph|omega_e|sigma_v' RESULTS.md` — **0 collisions**.
- **arXiv:** `tools/arxiv_fetch.py abs math/0510387 --no-cache` (`v1` 2005-10-18, `v2` 2005-11-29, `v3` 2013-08-30 latest; *Bol. Soc. Mat. Mex.* (3) **16** (2010), 73–94). Both `v1` and `v3` `.src` inspected directly; both conjectures present identically (notation $\alpha_v \to \sigma_v$).
- **`novelty_grep.py`:** `0` relevant hits (5 lines across 4 unrelated files: `Corrales-Valencia` critical ideals & a polynomial paper).
- **`isitsolved_watch.py`:** `query 'Gitler'`=`{}`, `query 'Valencia'`=`{}`, `query 'B-graph'`=`0` relevant hits.
- **OpenAlex / S2 / OC:** OA `W1624112934` (`cited_by_count=17`, `doi:10.48550/arxiv.math/0510387`; `OA search` & `filter=cites:` HTTP `429` daily IP cap active — flag `W1624112934` for Gate 2/3 & `watch/quota.txt`). OC `0` citations on arXiv DOI. **S2 `ARXIV:math/0510387` returned ALL `14/14` citations** — all 14 titles inspected (mostly very well-covered graphs, Bougard–Joret Turán stability, Cohen–Macaulay edge ideals, spectral radius).
- **Synonym-shift `.src` reads (`#1245`):** Fetched and scanned full `.tex` sources of **`2608.18828`** (*Counterexample to the Bougard–Joret Conjecture*), **`2608.10926`**, **`2407.17363`**, **`2312.16138`**, **`1803.02017`**, **`1708.06883`**, **`1505.00060`**, **`1006.1087`**, **`1004.0170`**. All cite Gitler–Valencia only for the Bougard–Joret / well-covered / $\alpha \le \tau$ results — zero mentions or resolutions of `\ref{conje-prin}` or `\ref{consecuencia2}`.
- **Figshare / HexagonMath / Zenodo:** `FS=0`, `HX=0` (3 queries), `ZN "0510387"=2` and `ZN "On bounds for some graph invariants"=2` (both inspected: Zenodo `24232301` & `24231735`, 2026-11-14, Bougard–Joret shell / second line only).
- **GitHub (`#1194`):** `api.github.com/search/issues`: `"0510387"`=`9` (unrelated software PRs), `"math/0510387"`=`9` (same), `"Gitler" "Valencia" "conjecture"`=`0`, `"On bounds for some graph invariants"`=`0`, `"Gitler" "Valencia" "stable"`=`0`, `"Gitler" "Valencia" "clique"`=`0`, `"clique covering" "B-graph"`=`31` (top 10 inspected, unrelated), `"omega_e" "sigma_v"`=`5` (all inspected, unrelated), `"hypergraph" "sigma_v"`=`5` (all inspected, unrelated). `search/repositories` exact: `0`.
- **Web search:** Checked `"Boletin de la Sociedad Matematica Mexicana" "On bounds for some graph invariants"`, `"r sigma_v" OR "conjecture 3.2.12" OR "conjecture 3.10" "Gitler" "Valencia"`, `"B-graph" "sigma_v"`, `"B-graph" "clique" "counterexample" "Gitler"` — zero prior resolutions found.
