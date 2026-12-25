# Gate 2 Novelty Audit — `rothe-cjtcs2000.001-dd-seq-approx-theta2p`

- **Watcher:** `watch-1` (independent; excluded from Gate 3 on this target; `watch-3` covered sibling `rothe-cjtcs2000.001-dd-seq-exact-color`)
- **UTC timestamp:** `2026-12-24T10:49:12Z`
- **Verdict:** **PASS** (standard API/book residuals disclosed for Gate 3)

## 1. Source Verification (VoR PDF downloaded & extracted verbatim)
- **Journal VoR:** Jörg Rothe, *"Heuristics Versus Completeness in Graph Coloring"*, *Chicago Journal of Theoretical Computer Science* **2000**, Art. 1, pp. 1–16 (18 PDF pp., [`doi:10.4086/cjtcs.2000.001`](https://doi.org/10.4086/cjtcs.2000.001), downloaded from `https://cjtcs.cs.uchicago.edu/articles/2000/1/cj00-01.pdf` `HTTP 200`, 143,235 B, extracted via Swift `PDFKit`).
- **Numbered p. 14 (PDF p. 16) verbatim:** *"What about the recognition problem for approximating $\chi(G)$ within a fixed factor $r \geq 1$ ($r$ rational) of optimal? As mentioned in the introduction, these questions were successfully resolved [HR98] for the case of approximating the independence number with respect to the minimum-degree greedy heuristic. However, lower bounds for graph coloring problems in general tend to be harder to achieve than those for independent set problems. (But note that $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ also is an upper bound for these chromatic number problems—just like $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ is an upper bound for the independence number problems.)"*
- **Note on sibling target:** `rothe-cjtcs2000.001-dd-seq-exact-color` covers $r = 1$; this target covers all fixed rational $r > 1$ for `DD-SEQ` under existential tie-breaking.

## 2. Local Dedup
- `python3 tools/novelty_grep.py "DD-SEQ" "cjtcs.2000.001" "cj00-01"` → `# 0 lines across 0/584 files in 0.07s`.

## 3. Citation APIs
- **OpenAlex:** skipped (daily `$0.10` IP budget exhausted until `2026-12-25T04:40Z`).
- **OpenCitations v2 (`-L`):** `doi:10.4086/cjtcs.2000.001` → `HTTP 200`, **1** citation (`doi:10.1007/978-3-642-04500-4_7`, Gurski–Rothe–Rothe–Wanke, *Exakte Algorithmen für schwere Graphenprobleme*, Springer 2010, **paywalled residual**).
- **Crossref:** `10.4086/cjtcs.2000.001` → `HTTP 200` (`is-referenced-by-count: 1`, blank title metadata in CR — flag variant-title re-check when OA/S2 unthrottled).
- **Semantic Scholar:**
  - `DOI:10.4086/cjtcs.2000.001/citations` → `HTTP 404` (64 B).
  - Paper search (`Heuristics versus Completeness Graph Coloring Rothe`) → `HTTP 429`, stopped immediately without retrying.

## 4. Mandatory Registries
- **`isitsolved.com` (`tools/isitsolved_watch.py`):**
  - `query "DD-SEQ"` → unrelated hits only (`DDC`, `Snaky`, Erdős #336 additive bases, etc.).
  - `query "cjtcs.2000.001"` → `{}` (0 hits).
- **`lefttosolve.com`:** `HTTP 200` (`?q=Rothe+coloring+theta`) → 1,784 broad hits, top item unrelated (`wp-vertex-coloring-game`).
- **`hexagonmath.org`:** `HTTP 200` (`?q=DD-SEQ+coloring+approximation`) → `total: 0`.
- **`figshare`:** POST `{"search_for":"Rothe DD-SEQ coloring approximation CJTCS 2000"}` → `HTTP 200`, `[]`.
- **`zenodo`:** `HTTP 200` (`q="Rothe"+"coloring"+"approximation"`) → 21,378 broad hits, top 6 unrelated.
- **`datacite`:** `HTTP 200` (`cjtcs.2000.001 OR "DD-SEQ" OR "dynamic degree" coloring Rothe`) → 2 unrelated frog-taxonomy hits.
- **`hal`:** `HTTP 200` → `numFound: 0`.
- **`arXiv` API:** `HTTP 200` (`all:DD-SEQ OR (au:rothe AND all:coloring)`) → 4 entries (`0711.1827v3` Tantrix, `0106045v2` smallest 4-coloring planar, `0109018v1` Exact-4-Colorability, `1910.00305v4` stability) — all distinct from `DD-SEQ-r-APPROX`.

## 5. Exact `search_web` Queries (10 queries, all clean)
1. `"DD-SEQ" OR "DD-SEQ-r-APPROX" OR "dynamic-degree sequential" coloring`
2. `"Rothe" "2000" "CJTCS" "coloring" ("approximation" OR "parallel access to NP" OR "Theta_2" OR "complete")`
3. `"Heuristics versus Completeness for Graph Coloring" OR "Complexity of Sequential" "Rothe" "cjtcs" "2000"`
4. `("Hemaspaandra" OR "Rothe" OR "Spakowski" OR "Vogel" OR "Glaßer") ("decreasing degree" OR "Welsh-Powell" OR "DD-SEQ" OR "sequential coloring" OR "greedy coloring") ("approximate" OR "approximating" OR "Theta" OR "parallel access")`
5. `("Welsh-Powell" OR "largest-first" OR "decreasing-degree" OR "sequential") "coloring" ("Theta_2^p" OR "P^{NP}" OR "parallel queries" OR "DP-complete" OR "approximation ratio")`
6. `"Heuristics Versus Completeness in Graph Coloring" ("cited" OR "solved" OR "approximation" OR "factor" OR "2001" OR "2002" OR "2005" OR "2010" OR "2015" OR "2020")`
7. `"HR98" OR "Recognizing graphs" "sequential coloring" "chromatic number" "fixed factor" OR "within a factor"`
8. `"Recognizing when" ("coloring" OR "chromatic") ("parallel access to NP" OR "Theta_2" OR "complete")` — returned *Hemaspaandra–Rothe–Spakowski* (*RAIRO-TIA* 2006), which proves $\Theta_2^p$-completeness for **Minimum Vertex Cover** heuristics (not graph coloring).
9. `"10.1007/978-3-642-04500-4_7" OR "978-3-642-04500-4"` — confirmed Gurski–Rothe–Rothe–Wanke (Springer 2010).
10. `"Recognizing when greed can approximate maximum independent sets" ("coloring" OR "chromatic" OR "DD-SEQ" OR "Welsh-Powell")` — confirmed only MIS (`HR98`, `BTY97`), no graph-coloring `r`-approximation recognition proof found.

## 6. Disclosed Residuals (for Gate 3)
1. **OpenAlex `$0` budget** (resets `2026-12-25T04:40Z`), **`S2 DOI` `404`**, **`S2 search` `429`** (stopped immediately), **blank Crossref title metadata** — recommend variant-title re-check (*"Heuristics Versus Completeness in Graph Coloring"*) when OA/S2 unthrottled.
2. **Paywalled textbook citation:** Gurski–Rothe–Rothe–Wanke (2010), Ch. 7 (`doi:10.1007/978-3-642-04500-4_7`).
3. **Near-miss (distinct problem):** Hemaspaandra–Rothe–Spakowski (*RAIRO-TIA* 2006) handles Minimum Vertex Cover heuristics, not `DD-SEQ-r-APPROX` coloring.
