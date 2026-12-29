# Gate 2 Novelty Audit — `rothe-cjtcs2000.001-wood-exact-color`

- **Watcher:** `watch-1` (independent; excluded from Gate 3 on this target; carries forward verified `doi:10.4086/cjtcs.2000.001` API checks from `10:49Z` plus fresh `WOOD-EXACT-COLOR` / Wood's algorithm registry & web checks)
- **UTC timestamp:** `2026-12-24T12:44:44Z`
- **Verdict:** **PASS** (standard API/book residuals disclosed for Gate 3)

## 1. Source Verification (VoR PDF extracted verbatim)
- **Journal VoR:** Jörg Rothe, *"Heuristics Versus Completeness in Graph Coloring"*, *Chicago Journal of Theoretical Computer Science* **2000**, Art. 1, pp. 1–16 (18 PDF pp., [`doi:10.4086/cjtcs.2000.001`](https://doi.org/10.4086/cjtcs.2000.001), extracted via Swift `PDFKit` in `scratch/rothe00/cj00-01.txt`).
- **Numbered p. 14 (PDF p. 16) verbatim:** *"What is the complexity of the related problem of recognizing those graphs $G$ for which a fixed heuristic can find the chromatic number $\chi(G)$ (instead of merely deciding whether $\chi(G) \le k$ as with $K$-Colorability)?"*
- **Heuristic definition (§3, numbered pp. 12–13):** Wood's 1969 two-stage similarity + `DD-SEQ` algorithm `WOOD` with nondeterministic tie-breaking in both stages.
- **Note on sibling targets:** Distinct heuristic (`WOOD`, `r = 1`) from `DD-SEQ` (`r = 1`, `r > 1`) and `SL-SEQ` (`r = 1`, `r > 1`) siblings.

## 2. Local Dedup
- `python3 tools/novelty_grep.py "WOOD-EXACT-COLOR" "WOOD-3-Colorability"` → `# 0 lines across 0/592 files in 0.18s`.

## 3. Citation APIs (from `doi:10.4086/cjtcs.2000.001` check at `10:49Z`)
- **OpenAlex:** skipped (daily `$0.10` IP budget exhausted until `2026-12-25T04:40Z`).
- **OpenCitations v2 (`-L`):** `doi:10.4086/cjtcs.2000.001` → `HTTP 200`, **1** citation (`doi:10.1007/978-3-642-04500-4_7`, Gurski–Rothe–Rothe–Wanke, *Exakte Algorithmen für schwere Graphenprobleme*, Springer 2010, **paywalled residual**).
- **Crossref:** `10.4086/cjtcs.2000.001` → `HTTP 200` (`is-referenced-by-count: 1`, blank title metadata in CR).
- **Semantic Scholar:** `404` on DOI / `429` on search (not retried).

## 4. Fresh Mandatory Registry Checks for `WOOD-EXACT-COLOR` / Wood's algorithm (`12:44Z`)
- **`isitsolved.com` (`tools/isitsolved_watch.py`):**
  - `query "WOOD-EXACT-COLOR"` → `{}` (0 hits).
  - `query "Wood coloring"` → 16 unrelated open items (`IIS-O-5388`, `5243`, `5155`, `5325`, `5472`, etc.).
- **`lefttosolve.com`:** `HTTP 200` (`?q=Wood+coloring+algorithm`) → 2,182 broad hits, top item unrelated (`WoodallPrimes`).
- **`hexagonmath.org`:** `HTTP 200` (`?q=Wood+graph+coloring+algorithm`) → `total: 0`.
- **`figshare`:** POST `{"search_for":"WOOD-EXACT-COLOR Rothe Wood graph coloring"}` → `HTTP 200`, 10 unrelated broad hits (PCA/Darcy/biomechanics/millet/Bernstein).
- **`zenodo`:** `HTTP 200` (`q="Wood's algorithm"+"coloring"`) → 2,488 broad hits, top 5 unrelated (`3-dynamically 8-colourable`, `W(10,3)>938`, etc.).
- **`datacite`:** `HTTP 200` (`"WOOD-EXACT-COLOR" OR ("Wood's algorithm" coloring complexity)`) → `total: 0`.
- **`hal`:** `HTTP 200` → `numFound: 0`.
- **`arXiv` API:** `HTTP 200` (`all:"WOOD-EXACT-COLOR" OR (all:"Wood's algorithm" AND all:coloring)`) → `0` entries. *(Plus earlier `au:rothe AND all:coloring` = 4 entries, all distinct.)*

## 5. Fresh `search_web` Queries (5 queries, all clean)
1. `"WOOD-EXACT-COLOR" OR "WOOD-3-Colorability" OR ("Wood's algorithm" "Rothe" "coloring")`
2. `"Wood's algorithm" "graph coloring" ("Theta_2^p" OR "P^{NP}" OR "parallel access" OR "DP-complete" OR "exact" OR "recognizing")`
3. `"Wood" "1969" "graph coloring" "complexity" ("heuristic" OR "chromatic number" OR "NP-complete" OR "Rothe")`
4. `"Wood's algorithm" "similarity" "graph coloring" ("complete" OR "Theta" OR "optimal" OR "recognizing")`
5. `"recognizing" "Wood's" "graph coloring" OR "WOOD-3-Colorability" OR "WOOD" "chromatic number" "Rothe"`

*(Zero prior proofs of $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-completeness for `WOOD-EXACT-COLOR` found.)*

## 6. Disclosed Residuals (for Gate 3)
1. **OpenAlex `$0` budget** (resets `2026-12-25T04:40Z`), **`S2 404/429`** (not retried), **blank Crossref title metadata** — recommend variant-title re-check (*"Heuristics Versus Completeness in Graph Coloring"*) when OA/S2 unthrottled.
2. **Paywalled textbook citation:** Gurski–Rothe–Rothe–Wanke (2010), Ch. 7 (`doi:10.1007/978-3-642-04500-4_7`).
