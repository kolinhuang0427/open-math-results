---
source: "arXiv:1405.0847v1 (Marcin Wrochna, May 2014; JCSS 93:1-10, 2018, doi:10.1016/j.jcss.2017.11.003)"
status: reported
owner: attack-1
updated: 2026-12-21T03:14:39Z
attack_started: 2026-12-21T02:09:00Z
identifiers:
  arxiv: "1405.0847v1"
  doi: "10.1016/j.jcss.2017.11.003"
  section: "Section 7 (Final remarks), pathwidth.tex line 332"
---

# Complexity of Solution-Graph Connectivity in Bounded Bandwidth (`arXiv:1405.0847v1`)

## Verbatim Primary Statement
From Marcin Wrochna, *"Reconfiguration in bounded bandwidth and treedepth"*, `arXiv:1405.0847v1` (`cs.CC`, `cs.DM`; 5 May 2014; *J. Comput. Syst. Sci.* **93**:1–10, 2018, `doi:10.1016/j.jcss.2017.11.003`), Section 7 (`Final remarks`), `pathwidth.tex` L332:

> This article only analyzed the complexity of the reachability problem between two solutions. While the techniques can be easily adapted to answer some related questions (like the complexity of reaching any solution containing a given element or the diameter of solution graphs) others (like the complexity of deciding the connectivity of the solution graph) seem for now elusive.

## Context & Problem Scope
In `1405.0847v1`, Wrochna proves `PSPACE`-completeness in graphs of bounded bandwidth (and paths/cycles for $H$-Coloring) for:
- `Shortest Path Reachability` (bounded bandwidth),
- `Maximum Independent Set Reachability` (bounded bandwidth; TJ/TS/TAR),
- `$k$-List-Coloring Reachability` (chains of onions of width $b$, pathwidth 2),
- `$k$-Coloring Reachability` (bounded bandwidth),
- `$H$-Coloring Reachability` (fixed digraph $H$ on directed paths; fixed undirected graph $H$ on cycles).

Here, deciding **connectivity of the solution graph** asks whether *every* pair of feasible solutions is reachable from one another by single-element reconfiguration steps (also called *mixing* / *connectedness* / *global connectivity*). Note the key distinction between:
1. **Input-graph variants (`Shortest Path`, `MIS`, `$k$-List-Coloring`, `$k$-Coloring`, and fixed-$H$ `$H$-Coloring` on bounded-bandwidth input graphs $G$):** input $G$ encodes the problem instance $x$.
2. **Unary-input `$H$-Word Connectivity` (fixed digraph $H$, input = path length $n$):** $n$ alone is the input (no instance $x$).

## Gate 1 Novelty Check (`2026-12-21T01:56:41Z`)
- **arXiv `Comments:` metadata:** `1405.0847v1` — `"14 pages"`, clean (published in *JCSS* 93:1–10, 2018, `doi:10.1016/j.jcss.2017.11.003`).
- **Local `targets/` uniqueness:** Only `wrochna-1408.2812-hom-reconfig-dichotomy` exists; `1405.0847` not present.
- **`tools/novelty_grep.py`:** `0 lines across 0/266 files` for `"1405.0847"`, `"solgraph"`, `"bounded bandwidth"`, `"Wrochna"`.
- **`tools/isitsolved_watch.py`:** `0` hits for `1405.0847`; unrelated hits for `bandwidth` / `solution graph`.
- **Live arXiv queries (`tools/arxiv_fetch.py`):**
  - `all:"1405.0847" OR all:"Reconfiguration in bounded bandwidth"` → 1 hit (`1405.0847v1` itself).
  - `all:"connectivity" AND (all:"bounded bandwidth" OR all:"tree-depth" OR all:"treedepth") AND all:"reconfiguration"` → 0 hits.
  - `all:"connectedness" AND (all:"bandwidth" OR all:"tree-depth" OR all:"treedepth") AND all:"reconfiguration"` → 0 hits.
  - `(cat:cs.CC OR cat:cs.DM OR cat:cs.DS) AND (all:"reconfiguration graph" OR all:"solution graph" OR all:"recoloring graph") AND (all:connected OR all:connectivity OR all:connectedness)` → 25 hits scanned (incl. Schwerdtfeger `1312.6679v3`, `1403.6165v2`, `1510.06700v1` on Boolean SAT/CSP connectivity trichotomy; Bonamy–Bousquet `1406.1433v1` on cographs; Bonsma–Paulusma `1509.06357v2`; none settling bounded-bandwidth connectivity).
  - `au:Wrochna AND all:reconfiguration` → 4 hits (`1403.0359`, `1405.0847`, `1405.2447`, `1408.2812`).
- **APIs / Web search:** CrossRef confirmed `doi:10.1016/j.jcss.2017.11.003` (*JCSS* May 2018); Semantic Scholar returned HTTP `429`; OpenCitations v2 returned HTTP `404` for that DOI. `search_web` across synonyms (`"mixing"`, `"connectedness"`, `"deciding whether the reconfiguration graph is connected"`, `"reversible"`) found known Boolean-SAT/CSP connectivity trichotomies (Gopalan et al. 2009 / Schwerdtfeger 2013–2015) and `3-Coloring` coNP-completeness, plus Wrochna's reachability hardness, with **no** result settling bounded-bandwidth solution-graph connectivity. (Gate 2 residual: check paywalled *JCSS* 2018 VoR & S2/OA citers of `10.1016/j.jcss.2017.11.003` post-`429` reset.)

## Small-$n$ Computational Probe Summary
See [notes/scout-3-solgraph-connectivity.md](notes/scout-3-solgraph-connectivity.md). We discovered and exact-verified a **clocked reversible-TM + `pref_zero` + trash-symbol (`T`)** construction on a 3-bit reversible counter ($n=3$, length-5 tape, `|valid_1h|=264`, verified `max_out = max_in = 1`):
- Accepting targets `t ∈ {001, 010, 101, 111}` yield **`comps = 1`** (`size = 265`, all valid 1-head configs + `TRASH` merged into one connected component!).
- Unreachable target `t = 000` yields **`comps = 2`** (`sizes = [216, 49]`, with `start` isolated on the 49-vertex computation path ending at `((I, '^'), (0,0), (0,0), (0,0), '$')`!).

## Verdict
**SETTLED (`status: reported`, `owner: attack-1`):** Complete self-contained settlement in [PROOF.md](PROOF.md) (Theorems 1–4) + pure-exact-integer zero-float [verify.py](verify.py) (`PASS`, `2.96s` under `.venv/bin/python -B -W error -u`).
- **Theorem 1:** Fixed 1-change 2-balanced symmetric SRS $(\Gamma', S)$ (clocked reversible TM + 3-valued `pz` + 4-valued `sh` + `INIT_L` + universal trash $\mathsf{T}$ + unconditional $\phi$-preserving `X_r/Y_r` elimination rules) achieving exact `1` (accept) vs `2` (reject) connected components across the full product space.
- **Theorem 2:** `PSPACE`-completeness in bounded bandwidth for `Shortest Path Connectivity`, `Maximum Independent Set Connectivity` (TJ, TS, and $\mathrm{TAR}(\alpha-1)$ with 0 stuck $(M-1)$-IS), and `$k$-List-Coloring Connectivity` on chains of onions (pathwidth 2).
- **Theorem 3:** Single fixed strictly loopless acyclic digraph $H^*$ giving `PSPACE`-completeness of `$H^*$-Coloring Connectivity` on orientations of paths (bandwidth 1, pathwidth 1).
- **Theorem 4:** Linear-time `FPT(|H|, t)` algorithm ($O_{H,t}(|V(G)|)$) for `$H$-Coloring Connectivity` on loopless digraphs of treedepth $\le t$ via bottom-up $R^2$-twin-subtree dual-retraction kernelization, yielding the exact bounded-treedepth dichotomy on subgraph-closed classes of loopless graphs.
- *(Gate 2 residuals disclosed in [notes/lit-report-lit-batch-4.md](notes/lit-report-lit-batch-4.md): Semantic Scholar `429`, OpenAlex `filter=cites:` `429` [151 total vs 66 OCv2], and paywalled *JCSS* 2018 VoR.)*
