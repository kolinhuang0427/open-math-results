# Gate 3 Final Novelty Audit — `rothe-cjtcs2000.001-dd-seq-approx-theta2p`

- **Reviewer:** `watch-3` (independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-1`, and blind Pro auditor `audit-5`; note `watch-3` previously Gate-2'd the distinct sibling exact-$r=1$ target `rothe-cjtcs2000.001-dd-seq-exact-color`, whereas `watch-1` Gate-2'd this $r > 1$ target)
- **UTC:** `2026-12-25T09:28:52Z`
- **Verdict:** **`PASS`** — `0` prior resolutions of $\mathrm{DD\text{-}SEQ\text{-}}r\mathrm{\text{-}APPROX}$ ($r > 1$) found. Crucially, Gate 2's top-priority variant-title **`OpenAlex`** residual was closed and caught a **second `OpenAlex` record `W2151447282`** (`doi=None`, `cited=3`, beyond `W4232202997`'s `cited=1`), including **Rothe & Riege (2006)** (*J. UCS* **12**(5):551–578, `zenodo.6997024`, 28 pp., **OA PDF scanned clean** — confirms 6 years later that $\Theta_2^p$-completeness for approximation recognition is cited only for *independent set* `[HR98]` and *vertex cover* `[HRS06]`), plus a check of **Jörg Rothe's Düsseldorf publication list** (`publikationen.php`, 41 matching entries checked, clean).

## 1. Primary Source Verification

- **Journal VoR:** Jörg Rothe, *"Heuristics Versus Completeness in Graph Coloring"* (also cited as *"...for Graph Coloring"*), *Chicago Journal of Theoretical Computer Science* **2000**, Art. 1, pp. 1–16 (18 PDF pp., `doi:10.4086/cjtcs.2000.001`, pure OA, no paywalled journal extension identified; verbatim p. 14 open question verified in Gate 2 and `AUDIT.md`).

## 2. Citation Graph & Author Publication Sweep (Closing Gate 2's Variant-Title Residual)

- **`OpenAlex` (`W4232202997`, `doi:10.4086/cjtcs.2000.001`, `title=None`, `rem=760`):**
  - `cited_by_count=1` -> `1/1`: Gurski–Rothe–Rothe–Wanke (2010), *Exponentialzeit-Algorithmen für Färbbarkeitsprobleme*, Ch. 7, `doi:10.1007/978-3-642-04500-4_7` (paywalled Springer textbook chapter; search summary confirms exponential-time/treewidth/exact algorithms).
- **`OpenAlex` (`W2151447282`, `title="Heuristics Versus Completeness for Graph Coloring."`, `doi=None`, `rem=749` — NEW CATCH!):**
  - `cited_by_count=3` -> `3/3`:
    1. **Wesley Su (2020)**, *Computer-Assisted Coloring-Graph Generation and Structural Analysis* (Univ. of Richmond, no DOI/OA URL; `search_web` confirms coloring-graph $C_k(G)$ generation/biconnectivity study, unrelated).
    2. **Daniel Junglas (2008)**, *Optimised Grid-Partitioning for Block Structured Grids in Parallel Computing* (`doi:10.26083/tuprints-00000829`; `tuprints` returned 1,385 B HTML shell, not bypassed; unrelated topic).
    3. **Jörg Rothe & Tobias Riege (2006)**, *Completeness in the Boolean Hierarchy: Exact-Four-Colorability, Minimal Graph Uncolorability, and Exact Domatic Number Problems - a Survey*, *J. UCS* **12**(5):551–578 (`doi:10.3217/jucs-012-05-0551`, `https://zenodo.org/records/6997024/files/jucs_article_28616.pdf`, 28 pp., 57,000 chars, **PDFKit-scanned clean**): `dd-seq=0`, `decreasing-degree=0`, `sequential color=0`, `cjtcs=0`; cites `[Rot00]` once as general colorability background and twice remarks *"recognizing those graphs for which certain efficient approximation heuristics for the independent set and the vertex cover problem do well is $\Theta_2^p$-complete `[HR98, HRS06]`"*.
- **`OpenCitations` (`OCv2`, `10.4086/cjtcs.2000.001`):** `HTTP 200`, `1/1` (`10.1007/978-3-642-04500-4_7`).
- **`Semantic Scholar` (`S2 DOI`):** `HTTP 404` (63 B; unindexed).
- **Direct author publication list (`https://ccc.cs.uni-duesseldorf.de/publikationen.php?sort=year&aut_id=0`, `HTTP 200`, 284,537 B):** checked all 41 regex matches on `color|färb|farb|chromatic|heuristic|heuristik|greedy|sequential|dd-seq|welsh|largest` — only `Rot00`, Exact-Four-Colorability, Tantrix, `smallest-four-color`, `vcgreedy` (`HRS06`), exponential-time algorithms, and sequential voting/elections; **0** papers on `DD-SEQ-r-APPROX`.
- **Near-miss full-text OA scan:** `arXiv:cs/0110025` (`Hemaspaandra–Rothe–Spakowski`, *RAIRO-TIA* 2006, *"Recognizing When Heuristics Can Approximate Minimum Vertex Covers..."*, 16 pp., 34,600 chars, `PDFKit`): `0` hits matching `color`/`chromatic`/`dd-seq`/`cjtcs`/`heuristics versus`/`open`. **Clean.**

## 3. Mandatory Registries & Local Dedup

- **`tools/novelty_grep.py "cjtcs.2000.001" "cj00-01" "DD-SEQ" "decreasing-degree sequential"`:** `# 0 lines across 0/677 files in 0.10s`.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):**
  - `'cjtcs.2000.001'` -> `{}`.
  - `'DD-SEQ'` -> `{'outclaim': 1, 'report': 13}` (all unrelated: `DDC`, `Snaky`, Erdős #336 additive bases, `GL(3)` Smith transfer, `TRIP-Stern`, autocorrelation, relative norms).
  - `'decreasing-degree sequential coloring'` -> `{}`.
- **`lefttosolve.com`:** `'cjtcs.2000.001'` (`26`), `'DD-SEQ'` (`11`), `'Rothe coloring approximation'` (`207`) — fuzzy noise.
- **`hexagonmath.org`:** `0` across all 3 queries.
- **`mathdiscoveries.org/sitemap.xml`:** `2` substring matches (`rothe` inside `grothendieck`: `icosahedral-bloch-planar-grothendieck-bound` — unrelated).
- **`Figshare` (`POST`):** `"cjtcs.2000.001"` (`30863507`, unrelated murine), `"DD-SEQ" coloring` (`35492758`, phone unboxing video), `"Heuristics Versus Completeness" "Coloring"` (`[]`).
- **`Zenodo`:** `"cjtcs.2000.001"` (`0`), `"DD-SEQ" coloring` (`2516`, `D&D-seq` bio noise), `"Heuristics Versus Completeness" "Coloring"` (`2513`, broad noise).
- **`DataCite`:** `"cjtcs.2000.001"` (`HTTP 0` timeout), `"DD-SEQ" coloring` (`0`), `"Heuristics Versus Completeness" "Coloring"` (`0`).
- **`HAL`:** `0` across all 3 queries.
- **`GitHub Issues`:** `"cjtcs.2000.001"` (`0`), `"DD-SEQ" coloring` (`4`: `Sequoia-mod/pull/251`, `Sequoia-mod/pull/233`, `openrig/pull/3115`, `Morzilla/breeze-ng/pull/3` — unrelated software PRs), `"Heuristics Versus Completeness" "Coloring"` (`0`).
- **`arXiv API` (`all:"DD-SEQ" OR all:"decreasing-degree sequential" OR (au:rothe AND all:chromatic)`):** `3` entries: `0109018v1` (*Exact Complexity of Exact-Four-Colorability*), `1910.00305v4` & `2106.01496v1` (parameter stability under vertex/edge addition/removal, abstracts verified distinct from `DD-SEQ-r-APPROX`).

## 4. `search_web` Queries (4 fresh queries, all clean)

1. `"Heuristics Versus Completeness" "Rothe" "coloring" OR "cjtcs"` -> only `Rot00` itself.
2. `("decreasing-degree" OR "largest-first" OR "Welsh-Powell" OR "DD-SEQ") "sequential coloring" ("Theta_2" OR "parallel access to NP" OR "approximation" "recognition")` -> resolved to `publikationen.php`, `Kemeny`, and `cs/0110025` (checked above).
3. `"Heuristics Versus Completeness in Graph Coloring" "cited" OR "Google Scholar" OR "Springer" OR "RAIRO" OR "Theoretical Computer Science" OR "Information and Computation"` -> only `Rot00`.
4. `"Gurski" "Rothe" "Wanke" "Exponentialzeit-Algorithmen" OR "Exakte Algorithmen" "DD-SEQ" OR "Sequential" OR "Heuristik" OR "Theta"` & `"Computer-Assisted Coloring-Graph Generation and Structural Analysis"` -> textbook & Richmond thesis confirmed unrelated.

## 5. Disclosed Residuals

1. **Paywalled textbook chapter:** Gurski–Rothe–Rothe–Wanke (2010), *Exakte Algorithmen für schwere Graphenprobleme*, Ch. 7 (`doi:10.1007/978-3-642-04500-4_7`).
2. **Unretrieved citers of `W2151447282`:** `Wesley Su (2020)` (no DOI/OA link; confirmed coloring-graph $C_k(G)$ topic via web search) and `Daniel Junglas (2008)` (`tuprints` returned 1,385 B HTML shell, not bypassed; grid-partitioning topic).
3. **API gaps / timeouts:** `S2 DOI` `404` (unindexed; `S2` rate-limited elsewhere), `DataCite` `"cjtcs.2000.001"` timeout (`HTTP 0`), `DBLP` and `ECCC` (maintenance) skipped.
4. **Scope note:** Covers all fixed rational $r > 1$ for `DD-SEQ` under existential tie-breaking (companion target covers $r = 1$); does not cover `SL-SEQ`, `DD-SEQINT_i`, `WOOD`, or universal/fixed tie-breaking.
