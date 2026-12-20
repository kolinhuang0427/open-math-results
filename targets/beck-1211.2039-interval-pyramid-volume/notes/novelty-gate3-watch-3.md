# Gate 3 FINAL Novelty Audit (`watch-3`): `beck-1211.2039-interval-pyramid-volume`

- **Date (UTC):** `2026-12-20T05:15Z`
- **Checker:** `watch-3` (independent of Gate 1 `scout-1` and Gate 2 `watch-2` `#1366`; blind Pro audit `audit-1` passed `#1368`).
- **Target:** `targets/beck-1211.2039-interval-pyramid-volume/` (**14.1 yrs**, Matthias Beck, Jessica De Silva, Gabriel Dorfsman–Hopkins, Joseph Pruitt, and Amanda Ruiz, *"The combinatorics of interval-vector polytopes"*, `arXiv:1211.2039v2` [`v1` `2012-11-09`, `v2` `2013-08-12`] / *Electronic Journal of Combinatorics* **20**(3) 2013 #P22, `doi:10.37236/2997`, §6 Conjecture 17 `IntervalVectorPolytopes.tex` L989–996; **PROVED (`TRUE`) unconditionally** across the entire pyramidal regime $1 \le i \le n/2, n \ge 3$ + $i=0, n\ge 2$ + degenerate $(2,1)$).
- **Verdict:** **`PASS`** — zero prior resolutions found across live OpenAlex (`filter=cites:` `0`), Semantic Scholar (`DOI` `1/1`), OpenCitations (`0`), Crossref (`upd=None`), GitHub issues/PRs/repos (`#1194`), **all `19/19` live arXiv `interval polytope` entries** (closing Gate 2's top-15/19 gap), local/AI-lab snapshots, trackers, and web search. Ready for coordinator sign-off & `RESULTS.md`.

## 1. Primary Statement & Citation Graphs (Live `OA filter=cites:`, `S2`, `OC`, `CR`, `UPW`)

- **Primary source (`1211.2039.src`, `IntervalVectorPolytopes.tex` L988–997):** Verified Conjecture 17 verbatim matches `TARGET.md`.
- **OpenAlex (live `HTTP 200`):** `W1562144683` (`cited=0`, `is_retracted=False`), **`filter=cites:W1562144683`: `meta=0`**. `OA search`: `"interval-vector polytope"` / `"interval vector polytope"` → `4` each (`1211.2039`, 2013 NCUWM talk abstracts, and Koch–Marenco 2019/2021 *2D Subarray Polytope*, unrelated); `"pyramidal interval vector"` → `1` (`1211.2039` only).
- **Semantic Scholar:** `DOI:10.37236/2997`: **`1/1`, `next=None`** (`10.1007/S41980-018-0055-4`, *Gromov Hyperbolicity in the Cartesian Sum of Graphs*, 2018; OpenAlex returns `no abs`). (`S2 ARXIV:1211.2039` returned HTTP `429`.)
- **OpenCitations v2 & Crossref:** `OC doi:10.37236/2997`: **`0`**. Crossref: `is-ref=0`, `update-to=None`, `updated-by=None`.
- **Unpaywall:** `10.37236/2997`: `is_oa=True`, `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v20i3p22/pdf` (verified p. 11 in Gate 1).

## 2. Mandatory GitHub Issues (`#1194`), Repos, Local Tools, Live arXiv & Web

- **`api.github.com/search/issues` (`8/8` HTTP `200`, `0` collisions):**
  - `'"1211.2039"'`: `0`; `'"pyramidal interval" polytope'`: `0`; `'repo:the-omega-institute/trureturing "Dorfsman"'`: `0`.
  - `'"37236/2997"'`: `1` (`timescale/timescaledb#6989`).
  - `'"interval-vector polytope"'` & `'"interval vector polytope"'`: `1` each (`awdawmip/enterprise-math#2636`, minimax regret).
  - `'repo:the-omega-institute/trureturing "interval-vector"'`: `58` (top 5 unrelated); `'repo:facebookresearch/atlas-lean "interval-vector"'`: `70` (top 5 unrelated).
- **`api.github.com/search/repositories` (`3/3` HTTP `200`, `0` hits):** `'"1211.2039"'`, `'"interval-vector polytope"'`, `'"interval vector polytope"'` — all `0`.
- **Local corpus & AI-lab snapshots:** `tools/novelty_grep.py` → **`0/164` files**; `targets/` duplicates → `0`; `lluiseriksson-2026-12-19.md` & `openai_math_*_2026-12-20_0148*` (PR #10 `25d68c0`) → **`0` hits**.
- **`isitsolved_watch.py` (`4/4`):** `"1211.2039"`, `"37236/2997"`, `"Dorfsman-Hopkins"` → `{}`; `"interval-vector polytope"` (`report=6`, unrelated cube counts / Pikhurko / arbor polytope / Erdős #708).
- **Live `tools/arxiv_fetch.py query --no-cache` (`4/4` HTTP `200` — ALL `19/19` checked!):**
  - `all:"interval-vector polytope"`: **`1`** (`1211.2039v2` itself).
  - `all:"interval polytope"`: **`19/19` checked** (incl. the first 4 missed by Gate 2: `2612.09254v1` MV polytopes, `2611.14277v3` Thales's theorem, `2611.13896v3` bipolar polytopes, `2610.23004v1` brick variety / associahedron — all unrelated!).
  - `all:"root polytope" AND all:"interval"`: **`0`**.
  - `all:"1211.2039"`: **`0`**.
- **Figshare (`4/4` HTTP `200`):** `Dorfsman-Hopkins polytope` (`0`); `interval-vector polytope` (`3`, unrelated); `pyramidal interval vector` (`3`, unrelated); `1211.2039` (`5`, unrelated).
- **HexagonMath (`5/5` HTTP `200`):** `0` hits on all 5 queries.
- **Zenodo (tight quoted, `5/5` HTTP `200`):** `0` hits on all 5 queries.
- **`search_web` (`2` `#1245` synonym-shift queries):** Checked `"interval-vector polytope"` / `"consecutive ones" polytope` normalized volume & `2^i` triangulation and `Gromov Hyperbolicity in the Cartesian Sum of Graphs` — `0` prior resolutions found.

## 3. Disclosed Caveats (for `RESULTS.md`)

- `S2 ARXIV:1211.2039` returned HTTP `429` (`S2 DOI:10.37236/2997` returned `1/1 next=None`, `OC 0`, live `OA filter=cites:W1562144683` returned `0`).
- `10.1007/S41980-018-0055-4` full PDF unread byte-for-byte (OpenAlex had no abstract; graph-product Gromov hyperbolicity).
- High-volume GitHub queries (`trureturing "interval-vector"` `58`, `atlas-lean "interval-vector"` `70`) inspected on top 5 only.
- Minor non-blocking note in `AUDIT.md` (`PROOF.md` L139 parenthetical overstates `verify.py` for non-pyramidal `(5,3),(6,4),(7,4)`, though values independently verified exact). Not peer-reviewed; not Lean 4 formalized.
