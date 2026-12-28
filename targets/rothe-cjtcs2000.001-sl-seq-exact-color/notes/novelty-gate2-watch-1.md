# Gate 2 Novelty Audit — `rothe-cjtcs2000.001-sl-seq-exact-color`

- **Watcher:** `watch-1` (independent; excluded from Gate 3 on this target; carries forward verified `doi:10.4086/cjtcs.2000.001` API checks from `10:49Z` plus fresh `SL-SEQ` / `smallest-last` registry & web checks)
- **UTC timestamp:** `2026-12-24T12:18:08Z`
- **Verdict:** **PASS** (standard API/book residuals disclosed for Gate 3)

## 1. Source Verification (VoR PDF extracted verbatim)
- **Journal VoR:** Jörg Rothe, *"Heuristics Versus Completeness in Graph Coloring"*, *Chicago Journal of Theoretical Computer Science* **2000**, Art. 1, pp. 1–16 (18 PDF pp., [`doi:10.4086/cjtcs.2000.001`](https://doi.org/10.4086/cjtcs.2000.001), extracted via Swift `PDFKit` in `scratch/rothe00/cj00-01.txt`).
- **Numbered p. 14 (PDF p. 16) verbatim:** *"What is the complexity of the related problem of recognizing those graphs $G$ for which a fixed heuristic can find the chromatic number $\chi(G)$ (instead of merely deciding whether $\chi(G) \le k$ as with $K$-Colorability)?"*
- **Heuristic definition (§2, PDF pp. 5–6):** recursive smallest-last ordering (`SL`, Matula–Marble–Isaacson 1972) with nondeterministic tie-breaking, followed by sequential coloring (`SEQ`).
- **Note on sibling targets:** Distinct from `DD-SEQ` targets (`rothe-cjtcs2000.001-dd-seq-exact-color` and `rothe-cjtcs2000.001-dd-seq-approx-theta2p`).

## 2. Local Dedup
- `python3 tools/novelty_grep.py "SL-SEQ" "smallest-last"` → `# 0 lines across 0/592 files in 0.19s`.

## 3. Citation APIs (from `doi:10.4086/cjtcs.2000.001` check at `10:49Z`)
- **OpenAlex:** skipped (daily `$0.10` IP budget exhausted until `2026-12-25T04:40Z`).
- **OpenCitations v2 (`-L`):** `doi:10.4086/cjtcs.2000.001` → `HTTP 200`, **1** citation (`doi:10.1007/978-3-642-04500-4_7`, Gurski–Rothe–Rothe–Wanke, *Exakte Algorithmen für schwere Graphenprobleme*, Springer 2010, **paywalled residual**).
- **Crossref:** `10.4086/cjtcs.2000.001` → `HTTP 200` (`is-referenced-by-count: 1`, blank title metadata in CR).
- **Semantic Scholar:** `404` on DOI / `429` on search (not retried).

## 4. Fresh Mandatory Registry Checks for `SL-SEQ` / `smallest-last` (`12:18Z`)
- **`isitsolved.com` (`tools/isitsolved_watch.py`):**
  - `query "SL-SEQ"` → unrelated hits only (`IIS-C-3013`, `IIS-C-0369`, Erdős #424/#708/#710/#1112, etc.).
  - `query "smallest-last"` → unrelated hits only (`IIS-C-1430`, `IIS-C-5157`, `IIS-C-3540`, `IIS-O-5324`, etc.).
- **`lefttosolve.com`:** `HTTP 200` (`?q=smallest-last+coloring`) → `total: 1` (`mo-301400`, directed straight path of length 3 — unrelated).
- **`hexagonmath.org`:** `HTTP 200` (`?q=smallest-last+sequential+coloring`) → `total: 0`.
- **`figshare`:** POST `{"search_for":"SL-SEQ smallest-last sequential coloring Rothe"}` → `HTTP 200`, `[]`.
- **`zenodo`:** `HTTP 200` (`q="smallest-last"+"coloring"+"Rothe"`) → 3,156 broad hits, top 5 unrelated (`Rothe_Hydrogen`, chemistry, RD designs).
- **`datacite`:** `HTTP 200` (`"SL-SEQ" OR ("smallest-last" coloring complexity)`) → `total: 0`.
- **`hal`:** `HTTP 200` → `numFound: 0`.
- **`arXiv` API:** `HTTP 200` (`all:"SL-SEQ" OR (all:"smallest-last" AND all:coloring AND all:complexity)`) → `0` entries. *(Plus earlier `au:rothe AND all:coloring` = 4 entries, all distinct.)*

## 5. Fresh `search_web` Queries (5 queries, all clean)
1. `"SL-SEQ" OR "SL-SEQ-EXACT" OR "smallest-last sequential" coloring complexity`
2. `"smallest-last" "coloring" ("Theta_2^p" OR "P^{NP}" OR "parallel access to NP" OR "DP-complete" OR "Rothe" OR "recognizing")`
3. `"recursive smallest-last" "graph coloring" ("complete" OR "NP-complete" OR "Theta" OR "exact" OR "chromatic")`
4. `"SL-3-Colorability" OR "SL-SEQ-Color" OR "SL-K-Colorability" Rothe`
5. `"smallest-last" ("recognizing" OR "complete for") ("chromatic" OR "optimal coloring" OR "DP-complete" OR "Theta")`

*(Zero prior proofs of $\mathrm{P}^{\mathrm{NP}}_{\parallel}$-completeness for `SL-SEQ-EXACT-COLOR` found. Note: *well-colored graphs* where every greedy ordering yields the same count is known `coNP`-complete — distinct problem.)*

## 6. Disclosed Residuals (for Gate 3)
1. **OpenAlex `$0` budget** (resets `2026-12-25T04:40Z`), **`S2 404/429`** (not retried), **blank Crossref title metadata** — recommend variant-title re-check (*"Heuristics Versus Completeness in Graph Coloring"*) when OA/S2 unthrottled.
2. **Paywalled textbook citation:** Gurski–Rothe–Rothe–Wanke (2010), Ch. 7 (`doi:10.1007/978-3-642-04500-4_7`).
