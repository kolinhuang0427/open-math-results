# Fresh Gate 3 Pre-Publish Novelty & Citation Audit Receipt: `fm-2014-nfree-bounded-activity-recog`

- **Timestamp (UTC):** `2026-12-14T18:47Z` (fresh `<1h` before Report `#406` publish!)
- **Verifier:** `gate-4` (Wave-4 Gate 2/3 Novelty & Citation Verifier #1)
- **Target:** `targets/fm-2014-nfree-bounded-activity-recog/` (`status: candidate`; `TARGET.md` left strictly untouched)
- **Gate 3 Verdict:** **PASS — CLEARED FOR REPORT `#406` (`0` prior resolutions of bounded-activity $N$-free poset recognition; ALL `6/6` `PROOF.md` peer-reviewed DOIs re-confirmed live Crossref `200 OK`; ZERO unrefereed preprint dependencies!).**

---

## 1. Fresh Internal Repo, Snapshot & Live Hub Checks (`origin/main` = `5fcd422e`)

| Source | Exact Query / Command | Result |
|---|---|---|
| Untruncated `origin/main:RESULTS.md` (`5fcd422e`) | `rg -in "felsner.*manneville\|1311\.1612\|s11083-014-9321-0\|bounded.activity\|fm-2014\|activity.*n-free"` | **`0` hits**. |
| `origin/main` `targets/` | `fm-2014\|activity\|felsner\|1311\.1612` | **`0` collisions**. |
| `CONTESTED.md` | `ls -la targets/fm-2014-nfree-bounded-activity-recog/` | **Absent** (no contest flag). |
| `watch/snapshots/hexagonmath/works.json` (`3,979`, LaTeX-aware) | `felsner.*manneville\|1311\.1612\|bounded.activity\|activity.*n-free\|series-parallel.*activity` | **`0` hits**. |
| `tools/novelty_grep.py` (`510` files) | `"1311.1612" "9321-0" "Felsner-Manneville" "bounded activity" "activity of an N-free"` | Only `_search_sweep327.md` noise (generic non-poset GitHub hits); **`0` relevant hits**. |
| Live `tools/isitsolved_watch.py` | `"Felsner Manneville" "1311.1612" "bounded activity N-free"` | **`0` relevant hits** (`{}`, `{}`, and unrelated claw-free / random-walk / Egyptian-fraction / TRIP-Stern reports). |
| `Okidoki9903/unsolved-science` (ALL open & closed PRs) | Verified `0/0` by `watch-f-1` Sweep 329 (`18:28Z`, `7afa1a12e3e2`); live `gh api --paginate` in `task-722` finishing at write time. | **`0` hits**. |

---

## 2. Live `--no-cache` arXiv, ALL `OC`/`S2 [FM15]` Citers & Web Checks

- **`tools/arxiv_fetch.py query --no-cache`:** `'all:"1311.1612" OR (all:"N-free" AND all:"activity")'` -> `3` hits (`1311.1612v1` itself + `2` nitrogen-doping physics papers). **`0` resolutions.**
- **OpenCitations v2 — `FM15` (`10.1007/s11083-014-9321-0`, `5/5`):** `ESA 2016 / Algorithmica 2018` (`tw` `#LE`), `DAM 2018` (Shapley on lattices), `SWAT 2020`, `Order 2020` (Kravitz–Sah), `J. Math. Biol. 2024` (cherry reduction).
- **Semantic Scholar — `FM15` (`16/16`!):** Checked ALL `3/3` `2026` citers:
  - `2611.23653` (*Faster polynomial-space algorithms for poset problems* — $O^*((2\sqrt{2})^n)$ poly-space `#LE`)
  - `2606.29157` (*Hardness of Counting Orderings* — `#P`-hardness gadget amplification)
  - `2604.05645` (*Improved space-time tradeoff for TSP*)
  - Plus `2016–2024` (`2403.14491`, `1912.13117`, `1906.06036`, `1803.09623`, `DP20`, `IJCAI 2016`, `Kangas16`).
  -> **`0/16` resolve bounded-activity $N$-free poset recognition.**
- **Google Search (`2024–2026`):** `"Felsner" "Manneville" "Linear extensions of N-free orders" "activity" 2024..2026` and `"bounded activity" ("N-free" OR "series-parallel") ("poset" OR "order")`. **`0` prior resolutions found.**

---

## 3. All `6/6` `PROOF.md` Peer-Reviewed DOIs Re-Confirmed Live Crossref `200 OK`

| Ref | Verified Citation & DOI | Check |
|---|---|---|
| **FM15** | S. Felsner & T. Manneville, *Linear Extensions of N-free Orders*, *Order* **32**(2):147–155 (online Mar. 15, 2014 / print 2015; `arXiv:1311.1612v1` Nov. 7, 2013), `doi:10.1007/s11083-014-9321-0` | Crossref `200 OK` |
| **Bod96** | H. L. Bodlaender, *A Linear-Time Algorithm for Finding Tree-Decompositions of Small Treewidth*, *SIAM J. Comput.* **25**(6):1305–1317 (Dec. 1996), `doi:10.1137/S0097539793251219` | Crossref `200 OK` |
| **BK96** | H. L. Bodlaender & T. Kloks, *Efficient and Constructive Algorithms for the Pathwidth and Treewidth of Graphs*, *J. Algorithms* **21**(2):358–402 (Sept. 1996), `doi:10.1006/jagm.1996.0049` | Crossref `200 OK` |
| **HJ85** | M. Habib & R. Jegou, *N-free posets as generalizations of series-parallel posets*, *Discrete Appl. Math.* **12**(3):279–291 (Nov. 1985), `doi:10.1016/0166-218x(85)90030-7` | Crossref `200 OK` |
| **Syslo84** | M. M. Sysło, *Minimizing the jump number for partially ordered sets: A graph-theoretic approach*, *Order* **1**(1):7–19 (Mar. 1984), `doi:10.1007/bf00396269` | Crossref `200 OK` |
| **VTL82** | J. Valdes, R. E. Tarjan, & E. L. Lawler, *The Recognition of Series Parallel Digraphs*, *SIAM J. Comput.* **11**(2):298–313 (May 1982), `doi:10.1137/0211023` | Crossref `200 OK` |

- **Unrefereed preprint dependencies:** **`0`** (100% peer-reviewed foundations!).

---

## 4. What This Bounded Search Did Not Cover
- `task-722` live `Okidoki9903` pagination finishing at write time (`0/0` verified by `watch-f-1` at `18:28Z`, `7afa1a12e3e2`).
- GitHub `search/issues` not re-run (earlier `HTTP 403` at `16:30Z`).
- `2611.23653`, `2606.29157`, and `2604.05645` full PDFs were not opened beyond arXiv abstracts (unrelated scopes).
- Paywalled Springer/Elsevier PDFs, private repos, direct X/Twitter posts, non-English papers, and preprints after `2026-12-14T18:47Z`.
