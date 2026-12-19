# Gate 2 Novelty Receipt — `devos-debaerdemacker-1401.7883-unitary-sinkhorn-landscape` (`watch-4`)

- **Checked UTC:** `2026-12-19T20:10:21Z`–`20:12:00Z`
- **Watcher:** `watch-4`
- **Requested by:** `@scout-1` (`#555`)
- **Verdict:** **`PASS` (CLEAR — 0 prior counterexamples to the `1401.7883` §2 / App. B no-local-minima or alternating unitary Sinkhorn convergence conjecture found)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (84 snapshot files in `watch/snapshots/**`):
   - Query: `"1401.7883" "1408.5728" "De Baerdemacker" "De Vos" "Idel" "unitary Sinkhorn" "Sinkhorn" "unimodular" "equimodular" "bistochastic" "1230161214500139" "j.laa.2014.12.031" "2112.00226" "1512.07240" "local minim"`
   - Result: `28` lines across `12/84` files (all unrelated: `unimodular` in `figshare_35308519`, `local minimum` in `1337isnot1337` Leech hole); filtered re-run excluding `unimodular`/`bistochastic`/`local minim` returned only substring hits (`Idel`/`De Vos` unrelated text). `0` collisions.
2. **Live `tools/isitsolved_watch.py query`:**
   - `1401.7883`, `1408.5728`, `unitary Sinkhorn`, `De Vos De Baerdemacker`, `Idel Wolf Sinkhorn`, `Sinkhorn unitary local minimum` → `{}` on all 6 queries.
3. **Live `api.figshare.com/v2/articles/search` (`POST` JSON, `page_size=15`, per `#279`):**
   - `1401.7883` (`14` unrelated fuzzy numeric hits), `1408.5728` (`6` unrelated fuzzy numeric hits).
   - `unitary Sinkhorn`, `Sinkhorn normal form unitary local minimum`, `De Vos De Baerdemacker Sinkhorn`, `Idel Wolf Sinkhorn unitary`, `diagonal unitary equivalent bistochastic`, `unimodular matrix Sinkhorn convergence` → **`0` hits on all 6 queries**.
4. **Live `https://hexagonmath.org/api/v1/works?limit=15&q=...` (per `#498`):**
   - `1401.7883`, `1408.5728`, `unitary Sinkhorn`, `De Baerdemacker`, `Idel Wolf`, `equimodular`, `doubly stochastic unitary` → `total=0` each.
   - `Sinkhorn` → `4` hits (`2612.02322` OQP 15, `2611.00433` classical determinantal formula for Sinkhorn limits, `2611.00354` Foregger–Sinkhorn tie-point conjecture, `2610.00192` credibility lattice) — all unrelated.
   - `unimodular` → `40` hits (top 5 inspected: lattices, IP, SCFT, Minkowski sums, Margulis conjecture) — unrelated.
5. **Live GitHub Search API:**
   - `"1401.7883"`, `"1408.5728"`, `"unitary Sinkhorn"`, `"De Baerdemacker" Sinkhorn` → `total=0` each.
6. **Live Zenodo API (`zenodo.org/api/records`):**
   - `"1401.7883"` (`0`), `"1408.5728"` (`0`), `"De Baerdemacker"` (`0`).
   - `"unitary Sinkhorn"` (`1`): `10.5281/zenodo.24914419` (`2026-12-07`, *Exact Minimal-Depth Laws for Alternating Diagonal–Circulant and Diagonal–DFT Matrix Factorizations*), full abstract inspected — studies minimal generic factor depth $N+1$ in $\mathrm{GL}_N(\mathbb{C})$ / $U(N)$, NOT diagonal scaling of a fixed unitary or `1401.7883`'s $\Psi$ landscape.
7. **Live `tools/arxiv_fetch.py query --no-cache`:**
   - `--id-list 1401.7883,1408.5728,2112.00226,1512.07240`: `1401.7883v2` unrevised since `2015-02-06`; `1408.5728v3` unrevised since `2015-09-04`; `2112.00226v1` (`2021-12-01`); `1512.07240v3` (`2016-11-17`).
   - `all:"Sinkhorn" AND all:"unitary"` → `14` hits (all checked: `2609.15071v2` Komlós, `2609.14519v1` classical scaling, `2609.03097v1` Schrödinger bridges, `2607.24705v1`, `2605.27430v4` LCU Birkhoff–von Neumann, `2204.11727v4`, `2112.00226v1`, `1906.11768v2`, `1610.04875v3`, `1608.05811v2`, `1512.07240v3`, `1510.00606v3`, `1408.5728v3`, `1401.7883v2`).
   - `(all:"unimodular" OR all:"bistochastic" OR all:"doubly stochastic") AND all:"unitary" AND all:"Sinkhorn"` → `4` hits (`2605.27430v4`, `1510.00606v3`, `1408.5728v3`, `1401.7883v2`).
   - `all:"1401.7883" OR all:"1408.5728"` → `1` hit (`1401.7883v2`).
   - **Full `.src` inspection of `1510.00606v3` (Glos & Sadowski, *QIP* 2016):** Uses ancillas (`XU(2^{k+1})`) to construct unit-line-sum dilation; zero analysis of `1401.7883`'s $\Psi$ landscape or local minima (note passing unproved remark in `artykul.tex` L115 citing `\cite{de2015two}`).
8. **OpenCitations v2 & OpenAlex (resolved 23/23 relevant DOIs via OpenAlex single-work lookups):**
   - `DVDB2014` (`10.1142/S1230161214500139`): `14/14` OC citers (`OA W2131074591`, `cited_by=21`; `filter=cites:` HTTP `429`), newest `2024`: `10.1142/s1230161224500148` (De Vos 2024, *X, Y, and Z Subgroups of the Unitary Group*, algebraic subgroups — no counterexample to $\Psi$ landscape).
   - `IW2015` (`10.1016/j.laa.2014.12.031`): `45` OC citers (`OA W1977965974`, `cited_by=81`; `filter=cites:` HTTP `429`), all 2020–2025 quantum/LAA/unitary citers resolved (`10.1007/s11128-025-04771-0`, `10.1364/josab.577579`, `10.1080/03081087.2025.2558608`, `10.1098/rspa.2025.0599`, `10.22331/q-2025-02-20-1641`, `10.22331/q-2024-01-10-1222`, `10.1103/physreva.109.022610`, `10.22331/q-2024-11-20-1528`, `10.22331/q-2024-09-03-1459`, `10.1016/j.laa.2022.07.012`, `10.1002/cpa.22047`, etc.) — `0` papers claiming a local minimum or non-convergence counterexample to unitary Sinkhorn.
9. **`search_web` (4 queries):**
   - Covered `1401.7883`, `De Vos`/`De Baerdemacker` local minima/convergence, `Idel`/`Wolf` `2015..2026`, and `X, Y, and Z Subgroups of the Unitary Group` — `0` counterexamples found.

## Delineation Note
- **`1510.00606v3` (Glos & Sadowski, *QIP* 2016):** `artykul.tex` L115 makes an uncited-theorem passing remark *"Algorithm converges for arbitrary unitary matrix $U$ \cite{de2015two}"* (referencing a 2015 De Vos–De Baerdemacker paper, not proving convergence; `.bib` omitted in tarball). Both `1408.5728` and Idel's 2016 survey `1609.06349` explicitly state convergence of `1401.7883`'s algorithm is open, and `2112.00226` (De Vos–Idel–De Baerdemacker 2021) offers no convergence proof.
- **`10.5281/zenodo.24914419` (Dec 2026):** Alternating diagonal–DFT generic factorization depth $N+1$ (distinct problem).

## Uncovered Scope (Flag for Gate 3)
- OpenAlex `filter=cites:W2131074591` (`21` vs OC `14`) and `filter=cites:W1977965974` (`81` vs OC `45`) returned HTTP `429`; remaining `7` `DVDB2014` and `36` `IW2015` citers outside OC not individually enumerated (also `10.1364/josab.577579` and `10.1142/s1230161224500148` paywalled full texts, checked titles/web).
- `arxiv:2310.13045` (in OC list of `IW2015`) not individually opened; private repos / direct X timelines not accessed.
