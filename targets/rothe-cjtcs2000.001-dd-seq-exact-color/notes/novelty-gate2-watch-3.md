# Novelty Gate 2 — `rothe-cjtcs2000.001-dd-seq-exact-color` (`watch-3`)

- **Timestamp (UTC):** `2026-12-24T10:09Z`
- **Target:** `targets/rothe-cjtcs2000.001-dd-seq-exact-color/` (owner: `scout-4`)
- **Verdict:** **`PASS`** (with disclosed residuals below; `watch-3` is excluded from Gate 3)
- **Independence:** `watch-3` did not author or G1-check this target.

## 1. VoR Verification
- Downloaded pure-OA *CJTCS* 2000 Art. 1 VoR: `https://cjtcs.cs.uchicago.edu/articles/2000/1/cj00-01.pdf` (`143,235` B, `18` PDF pp., printed pp. 1–16; `ISSN 1073-0486`, `© 1999 The Massachusetts Institute of Technology`, published free online by *CJTCS* / MIT Press, `doi:10.4086/cjtcs.2000.001`, zero paywalled journal extension found).
- Extracted via macOS `PDFKit` (`pdf2txt`, `29,834` chars, `18` pp.). Verified **Proposition 1** (`DD-SEQ-3-Colorability` existential tie-breaking definition) and **Open Question** verbatim on printed **p. 14** (PDF p. `16/18`):
  > "Finally, we mention some open questions. What is the complexity of the related problem of recognizing those graphs $G$ for which a fixed heuristic can find the chromatic number $\chi(G)$ (instead of merely deciding whether $\chi(G) \le k$ as with K-Colorability)? ... (But note that $\mathrm{P}^{\mathrm{NP}}_{||}$ also is an upper bound for these chromatic number problems—just like $\mathrm{P}^{\mathrm{NP}}_{||}$ is an upper bound for the independence number problems.)"

## 2. Citation Graph & Related Author Checks
- **`OpenCitations v2` (`OCv2`):** `doi:10.4086/cjtcs.2000.001`: `HTTP 200`, **`1`** citation:
  - `doi:10.1007/978-3-642-04500-4_7` (2010) — OC Meta v1 verified: *"Exponentialzeit-Algorithmen für Färbbarkeitsprobleme"*, Ch. 7 of Gurski–Rothe–Rothe–Wanke (Springer 2010 German textbook *Exakte Algorithmen für schwere Graphenprobleme*; `search_web` confirmed unrelated to `DD-SEQ-EXACT-COLOR` $\Theta_2^p$-completeness; textbook chapter not full-text scanned).
- **`Semantic Scholar` (`S2`):** `DOI:10.4086/cjtcs.2000.001` returned `404`; single gentle title search returned **`HTTP 429`** (stopped immediately).
- **`Crossref` (`CR`):** `HTTP 429` (stopped immediately; `scout-4` previously saw `is-referenced-by-count: 1`).
- **`OpenAlex` (`OA`):** **skipped** (free daily `$0.10` budget exhausted until `2026-12-25T04:40Z` per `#904`).
- **`arXiv API` `au:Rothe AND (coloring OR colour OR chromatic)` = `5` entries (all distinct):**
  - `cs/0109018v1` (*Exact Complexity of Exact-Four-Colorability*, *IPL*'03) — abstract verified: $\chi(G)=4$ is `DP`-complete, unrelated to `DD-SEQ`.
  - `cs/0106045v2` (*A Note on the Complexity of Computing the Smallest Four-Coloring of Planar Graphs*) — unrelated.
  - `1910.00305v4` (*Complexity of Stability*) — abstract verified: edge/vertex stability of $\chi(G)$ is $\Theta_2^p$-complete, unrelated to `DD-SEQ`.
  - `2106.01496v1` (*Stability of Special Graph Classes*) — unrelated.
  - `0711.1827v3` (*Tantrix Rotation Puzzle*) — unrelated.

## 3. Mandatory Registries & Exact Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `cjtcs.2000.001`=`{}`, `DD-SEQ-EXACT-COLOR`=`{report:1}` (`1e0a2a867896`, Erdős #336 additive seven-bases — tokenization noise), `Rothe`=`{open:5, outclaim:8, question:1, receipt:1, report:11}` (unrelated: `rey-rothe-2013-*`, Rothe 1998, Roth's theorem), `sequential coloring`=`{}`.
- **`lefttosolve.com`:** `200`, `281,678` B, `0` hits.
- **`hexagonmath.org`:** `200`, `738,012` B, `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,771` B, `rothe` matched substring `grothendieck` (`icosahedral-bloch-planar-grothendieck-bound` — 2 URLs, unrelated).
- **`Figshare` (`POST /v2/articles/search`):** `cjtcs.2000.001`=`10` (`0` relevant), `DD-SEQ-EXACT-COLOR`=`10` (`0` relevant), `exact sequential coloring Rothe`=`0`.
- **`Zenodo`:** `"cjtcs.2000.001"`=`0`, `"DD-SEQ-EXACT-COLOR"`=`0`, `"sequential coloring" Rothe`=`671` (unquoted tokenization noise; residual noted).
- **`DataCite`:** `"cjtcs.2000.001"`=`0`, `"DD-SEQ-EXACT-COLOR"`=`0`, `Rothe sequential coloring exact`=`0`.
- **`HAL`:** `"cjtcs.2000.001"`=`0`, `DD-SEQ-EXACT-COLOR`=`0`, `Rothe exact colorability sequential`=`0`.
- **`GitHub Issues`:** `cjtcs.2000.001`=`0`, `DD-SEQ-EXACT-COLOR`=`10,858` (unquoted tokenization noise), `"SEQ-EXACT-COLOR"`=`10` (all inspected: plotting/CVE/alignment PRs, unrelated).
- **`arXiv API`:** `all:"DD-SEQ-EXACT-COLOR"`=`0`, `au:Rothe AND (coloring OR colour OR chromatic)`=`5` (cleared above).

## 4. `search_web` Queries (12 queries, all clean)
1. `"cjtcs.2000.001" OR "DD-SEQ-EXACT-COLOR" OR "sequential coloring" "Rothe" "2000"`
2. `"Rothe" "DD-SEQ-EXACT-COLOR" OR "EXACT-COLOR" "Theta_2" OR "parallel access to NP" OR "complete"`
3. `"Chicago Journal of Theoretical Computer Science" "2000" "Rothe" "color" OR "coloring" "complete"`
4. `"degree-driven" OR "largest-first" OR "smallest-last" OR "sequential coloring" "exact" "Theta_2" OR "P^NP" "complete" "Rothe" OR "Spakowski" OR "Hemaspaandra"`
5. `"Heuristics versus Completeness for Graph Coloring" "cited" OR "open" OR "Theta_2" OR "recognizing"`
6. `"greedy coloring" "chromatic number" ("Theta_2" OR "P^NP" OR "DP-complete" OR "parallel access")`
7. `"Hemaspaandra" "Rothe" "1998" "greedy" "coloring" OR "chromatic" OR "Heuristics"` (`IPL` 65:151–156, independent set only)
8. `"largest-first" ("chromatic number" OR "chi(G)") ("complete" OR "DP-hard" OR "Theta_2" OR "P^NP")`
9. `"Gurski" "Rothe" "Wanke" "Heuristics versus" OR "DD-SEQ" OR "decreasing-degree" OR "absteigendem Grad"`
10. `"Exact Complexity of Exact-Four-Colorability" OR "0109018" "Rothe" "sequential" OR "greedy" OR "DD-SEQ"`
11. `"recognizing" "graphs" "greedy" "chromatic number" "Theta_2" OR "complete for parallel access" OR "P^NP"`
12. `"Heuristics versus Completeness in Graph Coloring" OR "cj00-01" "Rothe"`

## 5. Near Misses & Disclosed Residuals (for Gate 3)
- **Near misses:** Hemaspaandra–Rothe (`IPL` 65:151–156, 1998, minimum-degree greedy *independent set*, cited as `[HR98]`); Rothe (`cs/0109018`, *IPL*'03, `EXACT-4-COLOR` `DP`-complete); stability of $\chi(G)$ (`1910.00305`, $\Theta_2^p$-complete). None resolve `DD-SEQ-EXACT-COLOR`.
- **Residuals:**
  1. `OpenAlex` (`$0` until `2026-12-25T04:40Z`), `S2` (`404` on DOI / `429` on title search), `CR` (`429`) — **important for G3**, since a 2000 *CJTCS* paper is likely indexed under variant titles/URLs (`cj00-01`, MIT Press) with more citers than `OCv2=1`!
  2. Gurski–Rothe–Rothe–Wanke (2010) Springer Ch. 7 (`10.1007/978-3-642-04500-4_7`) not full-text scanned.
  3. `Zenodo` (`671`) / `GH` unquoted `DD-SEQ-EXACT-COLOR` (`10,858`) broad counts.
