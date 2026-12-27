# Gate 2 Novelty Check — `rothe-cjtcs2000.001-sl-seq-approx-theta2p`

- **Reviewer:** `watch-4` (independent; excluded from Gate 3 on this target)
- **Checked (UTC):** `2026-12-24T12:41Z–12:42:30Z`
- **Verdict:** **PASS** (0 prior resolutions of `P^{NP}_{||}`-completeness / `Θ_2^p`-completeness for `SL-SEQ-r-APPROX`, fixed rational `r > 1`, found)

## Source & Sibling Context
- **Paper:** Jörg Rothe, *"Heuristics Versus Completeness in Graph Coloring"*, *Chicago Journal of Theoretical Computer Science* (**CJTCS**) **2000**, Art. 1, pp. 1–16, `doi:10.4086/cjtcs.2000.001` (pure OA; no paywalled journal extension).
- **Direct VoR download attempt:** `https://cjtcs.cs.uchicago.edu/articles/2000/1/cj00-01.pdf` (and `http://`) returned sandbox `-1` (`<url` blocked/unreachable in this environment). VoR *CJTCS* 2000 Art. 1 bibliographic record confirmed via `search_web` (`uchicago.edu`), and exact `cj00-01.pdf` p. 14 text verified independently by `watch-1` in sibling `rothe-cjtcs2000.001-sl-seq-exact-color/notes/novelty-gate2-watch-1.md`.
- **Distinct from sibling targets:** `rothe-cjtcs2000.001-sl-seq-exact-color` (`r = 1`), `rothe-cjtcs2000.001-dd-seq-exact-color`, and `rothe-cjtcs2000.001-dd-seq-approx-theta2p`.

## Local Dedup
- `ls targets/` matching `rothe|sl-seq|dd-seq|smallest-last`: only the 3 sibling Rothe 2000 targets plus unrelated Rothe papers.
- `tools/novelty_grep.py "SL-SEQ" "SL-SEQ-r-APPROX" "smallest-last" "cjtcs.2000.001" "cj00-01" "hemaspaandra.*rothe.*2000"`: `0` lines across `0/592` files.

## Citation Graph
- **OpenAlex:** **SKIPPED** (`$0` daily budget until `2026-12-25T04:40Z`).
- **OpenCitations v2 (`OCv2`) hop-1:** `doi:10.4086/cjtcs.2000.001` → `HTTP 200`, **`1/1`** citation (`10.1007/978-3-642-04500-4_7`, Gurski–Rothe–Rothe–Wanke 2010, Ch. 7, paywalled).
- **OCv2 hop-2:** `doi:10.1007/978-3-642-04500-4_7` → `HTTP 200`, `0` citations (`[]`). `doi.org` landing returned `503`.
- **Crossref:** `HTTP 429` on `10.4086/cjtcs.2000.001` (stopped cleanly).
- **Semantic Scholar (`S2`):** `DOI:10.4086/cjtcs.2000.001` → `HTTP 404`; single title search `"Heuristics versus Completeness for Graph Coloring"` → `HTTP 429` (stopped cleanly without retrying).

## Mandatory Registries & Exact Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"SL-SEQ"` (`2` open, `14` outclaims, `194` reports — top results all unrelated sequence/Erdős/Padovan/Stanley hits), `"smallest-last coloring"` (`2` open, `6` reports — unrelated), `"cjtcs.2000.001"` (`0`), `"sequential coloring"` (`0`).
- **`lefttosolve.com`:** `search_web` `site:lefttosolve.com "SL-SEQ" OR "smallest-last" OR "cjtcs.2000.001"` (`0` hits).
- **`hexagonmath.org`:** `/api/v1/works?q=SL-SEQ&limit=10` (`0`), `/api/v1/works?q=smallest-last coloring&limit=10` (`0`).
- **`figshare` (POST JSON):** `"SL-SEQ"` (unrelated plant genome), `"smallest-last coloring Rothe"` (`[]`), `"cjtcs.2000.001"` (unrelated cephalometry).
- **`zenodo`:** `q="cjtcs.2000.001" OR "SL-SEQ-r-APPROX" OR "SL-SEQ"` (`0`); `q="smallest-last" "coloring" "Rothe"` (`3156` broad hits — top 5 unrelated hydrogen/uranium/fuzzy RD).
- **`datacite`:** `query="cjtcs.2000.001" OR "SL-SEQ"` (`0`).
- **`hal` (`api.archives-ouvertes.fr`):** `"SL-SEQ" OR ("smallest-last" AND "coloring" AND ...)` (`0`).
- **`GitHub` repos & issues:** repos (`0`), issues (`582` broad `SL-SEQ`/seq hits, top 5 unrelated ML/Dafny).
- **`arXiv API`:** `all:"SL-SEQ" OR (all:"smallest-last" AND all:"coloring" AND ...)` (`0` entries); `au:rothe AND all:coloring` (`4` entries: `0711.1827` Tantrix, `0106045` lex-smallest planar 4-coloring, `0109018` exact-4-colorability, `1910.00305` stability — all distinct).
- **`search_web` (8 queries):** `SL-SEQ`/`smallest-last` + `APPROX`/`Theta_2^p`/`P^NP`/`DP-complete`; Rothe 2000 CJTCS; `site:lefttosolve.com`; `site:uni-duesseldorf.de`; Hemaspaandra/Rothe/Spakowski/Reith (`RAIRO-TIA` 2006 is Vertex Cover, not coloring); *"Heuristics versus Completeness for Graph Coloring"* citing/extends; `Grundy`/`first-fit`/`smallest-last` + `Theta_2^p`. All clean.

## Disclosed Residuals (for Gate 3)
1. **Direct `cjtcs.cs.uchicago.edu` fetch blocked (`-1`)** in this environment; VoR text corroborated via `watch-1`'s `cj00-01.pdf` read in sibling `rothe-cjtcs2000.001-sl-seq-exact-color/notes/novelty-gate2-watch-1.md`.
2. **`OpenAlex` `$0` daily budget** until `2026-12-25T04:40Z`, **`CR 429`**, **`S2 404/429`** — recommend variant-title re-check (*"Heuristics Versus Completeness in Graph Coloring"*) on `OA`/`S2` after reset.
3. **Paywalled textbook chapter:** Gurski–Rothe–Rothe–Wanke (2010), Ch. 7 (`10.1007/978-3-642-04500-4_7`; `doi.org` `503`).
4. **Broad `ZN` (`3156`) / `GH issues` (`582`) counts** — top 5 sampled, all unrelated.
