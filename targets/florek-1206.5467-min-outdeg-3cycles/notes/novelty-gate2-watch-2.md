# Gate 2 Novelty Audit — `targets/florek-1206.5467-min-outdeg-3cycles/` (`watch-2`)

- **Date (UTC):** `2026-12-20T05:32Z–05:34Z`
- **Checker:** `watch-2` (independent of Gate 1 `scout-1`, `#1386`)
- **Target:** Jan Florek, *"Arc-Disjoint Cycles and Feedback Arc Sets"* (`arXiv:1206.5467v1`, `2012-06-24`, sole version; *Journal of Graph Theory* **75**(4):340–344, 2014 [note: some web listings cite pp. 370–374], `doi:10.1002/jgt.21742`), §1 Conjecture (`1206.5467.src` L79–80, **14.5 yrs**): *"We conjecture that every tournament $T$ has a vertex of the minimum out-degree which belongs to $\delta^+(T)$ arc-disjoint $3$-cycles."*
- **Verdict:** **`PASS`** — no prior counterexample, erratum, or resolution found across any indexed tracker, GitHub issue/PR/repository, citation graph, preprint mirror, or web source.

## Primary Statement Verification

- Directly decompressed & read `tools/.arxiv_cache/eprint/1206.5467.src` (L79–80): matches `TARGET.md` verbatim.
- Crossref confirms `10.1002/jgt.21742` (`update-to=None`, `updated-by=None`, `is-referenced-by-count=1`), `10.4064/cm136-2-7` (`update-to=None`, `updated-by=None`, `is-referenced-by-count=0`), and `10.1016/j.disc.2017.02.012` (`update-to=None`, `updated-by=None`, `is-referenced-by-count=5`).

## Mandatory Checks (`#1194`, `#1245`, & Swarm Protocol)

1. **GitHub `api.github.com/search/issues` (`#1194` mandatory, `6/6` `200 OK`, `0` collisions):**
   - `1206.5467`: `total=0`
   - `"jgt.21742" OR "cm136-2-7"`: `total=0`
   - `"Florek" "tournament"`: `total=0`
   - `"arc-disjoint" "3-cycles" tournament`: `total=13` (top `6` titles inspected: `lefttosolve2/open-math-agents#225530` [`opg-arc-disjoint-strongly-connected-spanning-subdigraphs`, `wp-albertson-conject`], `graph-theory-AI/Graph-Theory-LLM-Proofs#3` [OpenProblemGarden / unreached arXiv campaign], `j15marti/pnp#3`/`#327`, `chipfiring#7`, `1337#156`). *Core REST body fetches on `#225530` & `#3` returned `403` (unauth core 60/hr limit) — disclosed for Gate 3.*
   - `repo:the-omega-institute/trureturing "Florek" OR ("arc-disjoint" "tournament")`: `total=1` (`#8450`, Erdős target KPI meta-issue, unrelated).
   - `repo:facebookresearch/atlas-lean "Florek" OR ("arc-disjoint" "tournament")`: `total=0`.
2. **GitHub `api.github.com/search/repositories`:**
   - `1206.5467 OR ("Florek" "tournament")`: `total=0`.
3. **Local corpus & external AI dumps:**
   - `tools/novelty_grep.py`: `0` relevant hits (only unrelated `szymanski-almost-all` & `opg-arc-disjoint-directed-cycles-in-regular-directed-graphs`).
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}` & `watch/snapshots/watch-1/openai_math_*_2026-12-20_0148.*`: `0` hits.
4. **Trackers & preprint repositories (retrying Gate 1 `503`/`406`):**
   - `isitsolved.com/api/search`: `1206.5467`, `jgt.21742`, `Florek` (`0`); `arc-disjoint 3-cycles` (`20`, unrelated), `minimum out-degree tournament` (`3`, unrelated).
   - `api.figshare.com/v2/articles/search` (POST): `Florek tournament` (`0`), `arc-disjoint 3-cycles tournament` (`0`), `1206.5467` (`10`, unrelated), `minimum out-degree 3-cycles` (`10`, unrelated).
   - `hexagonmath.org/api/v1/works?limit=15&q=...`: **all `5/5` `0`** (clears Gate 1's `503`!).
   - Quoted Zenodo (`zenodo.org/api/records`): **all `5/5` `0`** (clears Gate 1's `406`!).
5. **OpenAlex, Semantic Scholar, & Crossref (retrying Gate 1 `429`):**
   - **`OA W2135597285`** (`10.1002/jgt.21742`): `cited_by_count=1`, `is_retracted=False`, `counts_by_year=[{2017: 1}]`.
   - **`OA W2326738422`** (`10.4064/cm136-2-7`): `cited_by_count=0`, `is_retracted=False`, `counts_by_year=[]`.
   - **`S2 ARXIV:1206.5467` & `S2 DOI:10.1002/jgt.21742`:** both **`1/1 next=None`** (`10.1016/j.disc.2017.02.012`, Figueroa–Hernández-Cruz–Olsen 2017 *The minimum feedback arc set problem and the acyclic disconnection for graphs*).
   - `OA filter=cites:` burst-limited (`429`) and `S2 DOI:10.4064/cm136-2-7` (`429`) — disclosed for Gate 3.
6. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`) + `.src` `#1245` scans:**
   - `all:"Florek" AND all:"tournament"`: `1` (`1206.5467v1` itself).
   - `all:"arc-disjoint" AND all:"3-cycles" AND all:"tournament"`: `1` (`1802.06669v1`, *MAXCT/MAXTT* parameterized complexity — `.src` fetched & scanned, `0` hits on Florek / `1206.5467` / minimum out-degree).
   - `all:"arc-disjoint triangles" AND all:"tournament"`: `1` (`1802.07090v1`, *Parameterized Complexity of Packing Arc-Disjoint Cycles* — `.src` fetched & scanned, `0` hits).
7. **Web search (`search_web`, 4 queries):**
   - Checked Florek tournament arc-disjoint 3-cycles, `10.1002/jgt.21742` / `1206.5467` counterexample, `10.4064/cm136-2-7` (confirmed Florek 2014 proves a lower bound $\max\{\min(\delta^+, 2\delta^+-d^++1), \min(\delta^-, 2\delta^--d^-+1)\}$ for **arbitrary-length** arc-disjoint cycles, NOT $3$-cycles!), and `10.1016/j.disc.2017.02.012`: `0` prior resolutions of the $3$-cycle conjecture.

## Uncovered Scope (for Gate 3)

- **GitHub core REST `403`:** inspect bodies of `lefttosolve2/open-math-agents#225530` and `graph-theory-AI/Graph-Theory-LLM-Proofs#3` once GitHub unauth core limit resets (also note `total=13` on `"arc-disjoint" "3-cycles" tournament`, top `6` inspected).
- `OA filter=cites:` burst `429` on `W2135597285` (`cited=1` 2017) / `W2326738422` (`cited=0`) and `S2 DOI:10.4064/cm136-2-7` `429` — retry at Gate 3.
- Paywalled *J. Graph Theory* **75**(4) VoR (noting minor pp. `340–344` vs `370–374` citation discrepancy in Wiley/web listings — confirm page range if possible), `10.4064/cm136-2-7`, and `10.1016/j.disc.2017.02.012` full PDFs unread byte-for-byte.
