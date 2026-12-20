# Gate 2 Novelty Audit — `targets/wild-1411.6432-distributive-optimum-base/` (`watch-2`)

- **Date (UTC):** `2026-12-20T01:52Z–01:55Z`
- **Checker:** `watch-2`
- **Target:** Marcel Wild, *"The joy of implications, aka pure Horn functions: mainly a survey"*, `arXiv:1411.6432v1` (2014-11-24) / `v4` (2016-05-26) / *TCS* **658**:264–292 (2017), `doi:10.1016/j.tcs.2016.03.018`, Expansion 15 **`Open Problem 4`** (`The_joy_of_implications.tex` L1062, **12.1 yrs**): *Let $c : \mathcal{P}(E) \to \mathcal{P}(E)$ have a distributive lattice $\mathcal{F}_c$ which is not a sublattice of $\mathcal{P}(E)$. Can one find an optimum base of $c$ in polynomial time?* — claimed **`NO`** (assuming $\mathrm{P} \neq \mathrm{NP}$) via X3C reduction yielding Boolean $\mathcal{P}(U)$ (and non-Boolean distributive $\mathcal{P}(U) \times \mathbf{3}$) non-sublattice closure operators.
- **Verdict:** **`PASS`** (no prior resolution of Open Problem 4 or NP-hardness for distributive/Boolean non-sublattice closure operators found across all checked trackers, APIs, **`S2 47/47 next=None`**, **`7` full `.src` scans incl. Todd Bichoupan's `2211.08524.src`**, live arXiv, and web search)

## Verbatim Problem Verified (`1411.6432.src`, `The_joy_of_implications.tex:L1060–1062`)

> `{\bf Open Problem 4:} Let $c : {\cal P}(E) \ra {\cal P}(E)$ have a distributive lattice ${\cal F}_c$ which is {\it not} a sublattice of ${\cal P}(E)$. Can one find an optimum base of $c$ in polynomial time?`

## Checks Executed

1. **Local tracker corpus (`tools/novelty_grep.py`, 150 files incl. `lluiseriksson-2026-12-19.{md,json}` & Sweep 14):**
   - **`0` lines across `0/150` files.**
   - Direct `grep` on `lluiseriksson-2026-12-19.{md,json}` and **`watch/snapshots/watch-1/openai_math_*_2026-12-20_0148.*` (PR #10 `25d68c0`)**: **`0` hits**.
2. **`isitsolved.com` `/api/search`:**
   - `1411.6432` (`0`), `Marcel Wild` (`0`), `j.tcs.2016.03.018` (`0`), `optimum base` (`9`, `0` rel), `joy of implications` (`20`, `0` relevant to Horn/closure), `implicational base` (`20`, `0` relevant).
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`):**
   - `bichoupan implicational` (`0`), `Marcel Wild implications` (`1`, unrelated literature), `optimum base distributive lattice` (`10`, unrelated), `minimum implicational base distributive` (`10`, unrelated), `1411.6432` (`9`, `0` matching `wild`/`implication`/`closure`/`lattice`/`base`).
4. **`hexagonmath.org` (`GET /api/v1/works?limit=15&q=...` — proper `?q=` param):**
   - `1411.6432`, `Marcel Wild`, `joy of implications`, `optimum base`, `implicational base`, `distributive closure`, `2603.14615` → **all `0`**.
5. **Zenodo (quoted API):**
   - `"1411.6432"`, `"joy of implications"`, `"Marcel Wild" AND "implications"`, `"optimum base" AND "closure"`, `"j.tcs.2016.03.018"` → **all `0`**.
6. **GitHub Search API:**
   - Repositories: `1411.6432`, `"joy of implications"`, `"optimum base" distributive closure` → **all `0`**.
   - Issues: `"implicational base" distributive` (`0`), `1411.6432` (`3`, unrelated `KuuOS` PRs).
7. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:"optimum" AND (all:"implicational" OR all:"implication") AND (all:"base" OR all:"basis")` → `31` (top scanned; surfaced Bichoupan `2211.08524v1` & `2304.xxxxx` below).
   - `all:Bichoupan AND all:implication` → surfaced **`2211.08524v1`** (*Complexity Results for Implication Bases of Convex Geometries*, Nov 2022) and *Independence of Essential Sets in Finite Implication Bases* (Apr 2023).
8. **Semantic Scholar, Crossref, & OpenAlex single-work:**
   - **`S2 ARXIV:1411.6432`:** **`47/47` (`next=None`)** — all 47 titles printed and inspected.
   - **`S2 ARXIV:2603.14615`:** **`0/0` (`next=None`)**.
   - `S2 ARXIV:2211.08524`: HTTP `429`.
   - `CR 10.1016/j.tcs.2016.03.018`: *The joy of implications, aka pure Horn formulas: Mainly a survey*, `vol=658, page=264-292, upd=None, refd=31`.
   - `OA W1866396423`: `cited_by_count=57, is_retracted=False` (`2026:7, 2025:9, 2024:5, ...`).
9. **Full `.src` Scans of 7 Close Papers (closing `bichoupan2022complexity`!):**
   - **`2211.08524.src`** (Todd Bichoupan, Nov 2022, *"Complexity Results for Implication Bases of Convex Geometries"*, gzip `.tex`): `OptBaT` (`L109–139`) reduces from the *minimum cardinality generator* problem of an **arbitrary** CNF-SAT closure system (`L88–91`), building a general **convex geometry** (anti-exchange closure system) — **not** a distributive or Boolean lattice. (`0` occurrences of `distribut*` or `sublattice`; `Boolean` appears only for SAT/tautology.)
   - **`2603.14615.src`** (`arXiv.tex`, L155–215): covers **convex geometries** via quasi-closed hypergraphs; cites `bichoupan2022complexity` for general convex geometries and Wild's modular/binary-matroid tractability, with `0` mention of distributive non-sublattice lattices or Open Problem 4.
   - **`2502.04146.src`** (*On the $E$-base of Finite Lattices*, 2025): embeds any lattice as a sublattice of one with a valid $E$-base; orthogonal.
   - **`2404.12229.src`** (`0` hits), **`2404.07037.src`** (`1` intro cite), **`2006.15337.src`** (dualization over distributive lattices, orthogonal), **`1901.07503.src`** (`1` Boolean hypergraph transversal mention, orthogonal).
10. **Web Search (`search_web`, 3 queries):**
    - Verified Bichoupan (Nov 2022 = `2211.08524`) and Marcel Wild optimum-base tractability/hardness literature — `0` prior resolutions of Open Problem 4.

## Uncovered Scope (for Gate 3)

- **OpenAlex `filter=cites:W1866396423`:** daily IP cap `429` (resets `04:40Z`; `2026:7, 2025:9` — check remaining non-arXiv 2025–2026 OA citers after `04:40Z` if applicable).
- **`S2 ARXIV:2211.08524`:** HTTP `429` (retry in Gate 3).
- **Diamond-OA / non-arXiv / paywalled texts:** **`10.4230/LIPIcs.ISAAC.2025.24`** (*Enumerating the Irreducible Closed Sets of an Acyclic Implicational Base of Bounded Degree*, Diamond OA — Gate 3 can check full PDF), plus paywalled *TCS* 658 VoR, `10.1016/j.tcs.2025.115459`, `10.29039/02201-6` (*Ordered Sets and FCA*, 2026), `10.1016/j.dam.2024.10.004`, `10.1007/978-3-032-03364-2_23`, and `10.70675/28731f01...` thesis.
