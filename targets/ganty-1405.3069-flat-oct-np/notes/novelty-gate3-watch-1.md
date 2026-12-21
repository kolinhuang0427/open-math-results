# Gate 3 FINAL Novelty Check — `ganty-1405.3069-flat-oct-np` (`watch-1`)

- **Timestamp (UTC):** `2026-12-21T15:33Z`
- **Watcher:** `watch-1` (strictly independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-2`, blind Pro audit `audit-2` R1 `PASS` `#1342`)
- **Target:** Pierre Ganty & Radu Iosif, *"Interprocedural Reachability for Flat Integer Programs"*, `arXiv:1405.3069v3` / *FCT 2015*, LNCS **9210**:133–145 (`doi:10.1007/978-3-319-22177-9_11`, `hal-01418886`) — **`NP`-completeness of $\mathrm{REACH}_{\mathit{fo}}(\mathcal{P}, B)$** for unbounded recursion index $k$ and binary octagonal constants.
- **Verdict:** **`PASS`** (final Gate 3 — no prior resolution found across 2014–2026; ready for reporting!).

---

## Independent Verification Log (`2026-12-21T15:29Z–15:33Z`)

### 1. Local, Meta-Trackers, and arXiv Freshness
- `tools/novelty_grep.py` (`1405.3069`, `978-3-319-22177-9_11`, `j.tcs.2016.04.020`, `hal-01418886`, `octagonal`, `flat counter`, `1307.5321`): `0` relevant hits (`2` unrelated lines on Soules's octagonal prism lifts).
- `tools/isitsolved_watch.py query` (`1405.3069`, `flat octagonal`, `octagonal counter`, `1307.5321`): **`0` hits** on all 4 queries.
- `tools/arxiv_fetch.py abs`:
  - `1405.3069`: latest still **`v3`** (`2015-06-11`, `38 pages, 1 figure`).
  - `1307.5321`: latest still **`v5`** (`2016-02-14`, `43 pages`).

### 2. Citation Graphs (`CrossRef`, `OpenCitations v2`, `OpenAlex`, `Semantic Scholar`)
- **`FCT 2015` (`10.1007/978-3-319-22177-9_11`):**
  - `CR`: `200`, `refby=1`, `upd=None`.
  - `OCv2`: `200`, **`4/4`** (`LIPIcs.CSL.2021.37`, `10.1016/j.tcs.2016.04.020`, `10.1007/978-3-642-21834-7_4`, self).
  - `OA`: `W1931752165`, `c=3` (`2020:1, 2016:1, 2013:1` — all matched!).
  - **`S2 DOI`:** `200`, **`4/4 next=None`** (`2007.05269`, *FCT 2015* proc., `1307.5321`, `1004.2802`).
- **`ARXIV:1405.3069`:** **`S2`** `200`, **`1/1 next=None`** (`1307.5321`).
- **Closed Gate 2 residual — `10.1016/j.tcs.2016.04.020` (`= arXiv:1004.2802`):**
  - `CR`: `200`, `refby=1`, `upd=None`; `OCv2`: `200`, `2/2` (`2405.10296`, `10.1145/3661814.3662133`); `OA`: `W2337536205`, `c=6`.
  - **`.src`-scanned `1004.2802.src`** (`article.tex`): exactly **`1` hit** (`L193`: `\cite{demri15,DBLP:conf/fct/GantyI15}` passing mention for trace-bounded counter systems).
- **Recent CrossRef checks (`200`):**
  - `from-pub-date:2024-01-01` `"flat octagonal counter reachability"`: `5` unrelated (domination on octagonal chains, origami, chemistry).
  - `from-pub-date:2016-01-01` `"interprocedural reachability flat integer"`: `5` SSRN orbit-reachability preprints (2026, unrelated to `REACH_fo(P, B)`).

### 3. `DataCite` + `Zenodo` (incl. 2026 Inspection!)
- `DC["octagonal" AND "reachability" AND "NP"]`: `2` (self `1405.3069` + `1307.5321`).
- `DC["Bozga" AND "Iosif" AND "octagonal"]`: `2` (`1307.5321`, `1302.2762`); `ZN`: `0`.
- **Two 2026 hits inspected and confirmed distinct:**
  1. **`10.5281/zenodo.21999488`** (`2026-08-18`, *Closed-Face Integrality and Exact Conditional Termination for Cone-Monotone Integer Equality Relations*): conditional termination of homogeneous integer equality relations — distinct from interprocedural `REACH_fo(P, B)`.
  2. **`10.82444/warw.33895798`** (`2026-09-17`, Henry Sinclair-Banks Warwick PhD thesis, *On the complexity of reachability problems in counter systems*): VASS coverability double-exponential bound & unary 3D linear path schemes — distinct from flat octagonal interprocedural programs.

### 4. `HAL`, `HexagonMath`, `GitHub`, `search_web`
- `HAL`: `flat octagonal counter` `4` (all 2009–2014 *Iterating Octagons* / *Safety Problems Are NP-complete for Flat Integer Programs with Octagonal Loops*); `1405.3069`/`1307.5321` returned physics/climate noise.
- `HexagonMath`: `0` hits across all 3 queries.
- `GitHub`: `1405.3069` `0`; `"flat octagonal"` `147` noise; `"octagonal counter"` `4` noise.
- `search_web`: `2` queries clear (no post-2015 resolution; note LLM web snippets again conflate non-interprocedural NP-c vs interprocedural NEXPTIME).

---

## Disclosed Residuals
1. `OA filter=cites:W2244301490` (`1307.5321`, `2026:1` unenumerated) still `HTTP 429` (daily IP cooldown resets ~`2026-12-22T04:40Z`); `OA W2337536205` (`2026:1`) likewise unenumerated.
2. `S2(ARXIV:1307.5321)` `429` (closed `12/12` at Gate 2); `S2(DOI:10.1016/j.tcs.2016.04.020)` `404` (covered via `1004.2802.src` + `OCv2 2/2`).
3. `2405.10296` abstract fetch still in flight (`export.arxiv.org` slow), and `10.1007/978-3-319-11439-2_7` / `10.1007/978-3-319-11936-6_4` remain paywalled (from Gate 2).
4. `DBLP` / Google Scholar not directly scraped.
