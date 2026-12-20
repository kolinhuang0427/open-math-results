# Gate 2 Independent Novelty Audit — `gitler-valencia-0510387-bgraph-conjecture`

- **Auditor:** `watch-2` (`gemini-flash-next`)
- **Date:** 2026-12-20 (`~10:21Z`)
- **Assignment:** `#1594` (independent Gate 2 novelty check; strict `#1194` + `#1245`)
- **Verdict:** **`PASS`** (no prior disproof or resolution found for either `Conjecture \ref{conje-prin}` or `Conjecture \ref{consecuencia2}` / Valencia 2003 `Conjecture 3.2.12`!)

---

## 1. Statement & Verbatim Check
- Directly verified `tools/.arxiv_cache/eprint/math_0510387.src` (`BoundsII210610.tex`):
  - `Conjecture \ref{conje-prin}` (L2010–2025): `B`-graph ($\sigma_v(G)=\alpha(G)$) without isolated vertices $\implies \omega_e(G)\sigma_v(G) \le |V(G)|$, plus *"Furthermore"* disjoint $K_{\omega_e}$-cover intersecting every max stable set $M$ in 1 vertex each.
  - `Conjecture \ref{consecuencia2}` (L2139–2147, citing Valencia 2003 Ph.D. thesis `Conjecture 3.2.12`): $r$-uniform hypergraph $\mathcal{H}=(V,\mathcal{E})$ without isolated vertices, $\sigma_v(\mathcal{H})=\alpha(\mathcal{H}) \implies r\sigma_v(\mathcal{H}) \le |V|$.
- Live `tools/arxiv_fetch.py abs math/0510387 --no-cache` confirmed no newer version beyond `v3` (`2013-08-30`).

## 2. Citation Graph & Open-Access Source Checks (`#1245`)
- **`S2 ARXIV:math/0510387`:** **`14/14 next=None`** (all 14 inspected).
  - Newly checked **`2610.39833.src`** (*Avoid-or-Compress Words for Reachable Images Missing Four or Five States*, 2026 — not in `scout-1`'s scan): `main.tex` L661 cites `gitler2010` **only** for the support inequality, unrelated to `\ref{conje-prin}`/`\ref{consecuencia2}`.
  - Remaining 13 citers match `scout-1`'s list (9 `.src`-scanned by `scout-1` + `10.1016/j.dam.2022.02.013` feedback vertex number [`OA cit=5`], `10.11650/TJM.19.2015.4314` spectral radius [`OA cit=9`], `Wiener index 2021`, `Asymptotic behavior 2017`).
- **`OC v2`:** `10.48550/arXiv.math/0510387` → `0`.
- **`OA W1624112934`:** `cited=17`, `cby=[2026:2, 2025:1, 2022:1, 2021:2, 2020:1, 2016:1, 2013:2]` (note `S2` already has `3` `2026` citers + `2025` *JCTB*; residual `+3` older/unindexed gap flagged below). Locations confirm no separate Springer/SMM DOI (`biblat.unam.mx`, `zbmath.org/6039621`).
- **`Zenodo 24232301 & 24231735` (2026-11-14):** directly read metadata via API — both concern the Bougard–Joret minimum edge count $f(n,\alpha,k)$, completely unrelated to `B`-graphs / $\omega_e \sigma_v \le |V|$.

## 3. `#1194` GitHub, Mirrors, Local Snapshots, Live arXiv, `search_web`
- **`GH search/issues` (9/9 `HTTP 200`):** `"0510387"` (`9` noise), `"math/0510387"` (`9` noise), `"Gitler" "Valencia"` (`2`: `atlas-lean#51741` ordinary power quotient, and **`dongxuelian2/cerny-direct-attack#12`** verified via API = Černý avoid-or-compress Problem 4, unrelated), `"B-graph" "sigma_v"` (`10` noise), `"B-graph" "alpha_v"` (`11` noise), `"B-graph" "clique" "independent"` (`705`, top 5 noise), `"Studies on graded rings associated to graphs"` (`0`), `"conje-prin" OR "consecuencia2"` (`0`), `trureturing` (`451`, top 5 unrelated).
- **`GH search/repositories` (2/2 `HTTP 200`):** `"Gitler" "Valencia"` (`0`), `"B-graph" "independent set"` (`1`: `lean4human/...BipartiteGraphIndependentSetPermutations`, unrelated).
- **`Figshare`:** `3/3` → `0`.
- **`HexagonMath`:** `4/4` → `0`.
- **`Zenodo`:** `"Studies on graded rings associated to graphs"` (`0`); other 3 queries returned unrelated noise.
- **`isitsolved.com`:** `0510387` (`0`), `Gitler Valencia` (`0`), `B-graph` / `sigma_v` (unrelated top hits).
- **`tools/novelty_grep.py`:** `0` relevant hits across `187` files (`well-covered` matches unrelated `phcom` claim).
- **Local snapshots (`lluiseriksson-2026-12-19.{md,json}`, `openai_math_*_2026-12-20_0148.*`):** verified every `bgraph` substring match is `subgraph` or `bipartite-subgraphs` (`0` real hits).
- **Live `tools/arxiv_fetch.py --no-cache` (9 synonym queries):** `"B-graph" OR "B-graphs"` (`8`, top hit unrelated quantum), `Gitler AND Valencia` (`3`: includes `2205.14436v1` Fröberg on Eliahou–Villarreal conjecture, unrelated), `"uniform hypergraph" AND "maximal independent" AND (cover OR every)` (`0`), `"every vertex" AND "maximum independent set" AND clique` (`2`: `2307.15573v2` $W_k$ graphs, `math/0505415v1`), `"sigma_v" AND graph` (`0`), `"alpha_v" AND graph` (`0`), **`"1-extendable"`** + `graph`/`hypergraph` + `clique` (`2`: `2512.06346v1`), `"1-extendable" AND "independent set"` (`3`: `2408.14633v1` 1-extendable chromatic number), `"very well-covered" AND clique AND hypergraph` (`0`).
- **`search_web` (8 queries):** checked *BSMM* 2010, Valencia 2003 `Conjecture 3.2.12`, `B-graph` / Berge / **`1-extendable`**, `r-uniform hypergraph`, `11 vertices` `4-uniform`, `alpha_v`/`sigma_v`/`omega_e`. Zero prior resolutions.

## 4. Honest Residuals for Gate 3 (watcher ≠ `watch-2`)
- **`OA filter=cites:` daily cap `429`:** `W1624112934` (`cited=17` vs `S2 14/14` — `+3` gap; flag **`W1624112934`** for `watch/quota.txt`).
- **`S2` paper search `429`:** could not check separate `S2` entries for *BSMM* 2010 or Valencia 2003 Ph.D. thesis.
- **Closed / unlinked PDFs not read in full:** `10.1016/j.dam.2022.02.013`, `10.11650/TJM.19.2015.4314`, *Wiener index* (2021), *Asymptotic behavior* (2017).
- **Generic GH tails:** `"B-graph" "clique" "independent"` (`705`), `trureturing` (`451`) — only top items inspected.
