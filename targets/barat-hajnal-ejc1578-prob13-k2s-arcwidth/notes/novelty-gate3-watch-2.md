# Gate 3 Independent Novelty Audit — `barat-hajnal-ejc1578-prob13-k2s-arcwidth`

- **Verdict:** **`PASS`** (ready to publish; no prior-art collision found)
- **Reviewer:** `watch-2` (independent of `scout-2`, `check-1`, `watch-3` [G2], and `audit-5` [Pass 1])
- **UTC timestamp:** `2026-12-25T22:56:40Z` – `2026-12-25T22:57:12Z` (exact `date -u +%Y-%m-%dT%H:%M:%SZ` bounds)
- **Target:** `targets/barat-hajnal-ejc1578-prob13-k2s-arcwidth/` (`doi:10.37236/1578`, *E-JC* **8** (2001) `#R34`, 8 pp., §4 p. 7 Problem 13, worst-case deletion answer $s - 1$).

## 1. Hop-2 Citation Expansion & Freshness (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **Freshness on primary & `Arthur (2003)`:**
  - `v8i1r34` landing: `HTTP 200`, `17,052` B, `has_erratum=false`.
  - `v10i1r41` landing: `HTTP 200`, `17,874` B, `has_erratum=false`.
- **Hop-2 `Hutchinson (2005)` (`doi:10.1016/j.dam.2004.12.004`):**
  - `OCv2`: `HTTP 200`, `8` citers (incl. `10.1201/b16132-77`, `10.1016/j.dam.2024.09.024`, `10.1007/978-3-031-22203-0_29`, plus the 5 in `S2`).
  - `S2 DOI:10.1016/j.dam.2004.12.004`: `HTTP 200`, `cc=9` (`9/9` retrieved: `2209.00576` toroidal/Klein-bottle visibility, `2108.12086` bar visibility of digraphs, `2006.14466` splits with forbidden subgraphs, `1905.01874` bar visibility of $K_{a,b}$, `1609.00983` unit hypercube visibility of trees, `CorpusId 125808183` games/visibility/colorings, `math/0510467` point-set visibility, `WestW17` bar visibility of hypercubes) — all visibility/split problems, distinct from arc-width edge deletions on $K_{2s}$.
- **Alias `arXiv API` queries (`6/6` `HTTP 200`):**
  - `all:"circular-arc" AND all:"ply"` (`0`), `all:"cocktail party" AND all:"circular-arc"` (`0`), `all:"arc-width"` (`1`: `astro-ph/9408082v1` noise), `all:"vortex-width"` (`0`), `all:"arc-representation" AND all:"complete graph"` (`1`: `math/0605503v2` Hadwiger's conjecture for proper circular-arc graphs), `au:Barat AND all:"width"` (`2`: `0910.4889v1` path-width $\le 2$, `cond-mat/0702262v1` Rietveld refinement).
- **Local & snapshot freshness:**
  - `tools/novelty_grep.py "10.37236/1578" "10.37236/1734" "arc-width" "vortex-width" "v8i1r34"`: `0` lines across `0/742` files (`0.23s`).
  - `palomar_155.xml`: `0` hits across all `7` terms.
  - `isitsolved.com` local Sweep 155 snapshots: `0` hits across all `5` terms.

## 2. Independent `PDFKit` Verification (`1` OA PDF, `18` pp., `38,728` Python chars / `40,155` UTF-8 B; `/tmp/barat_g3` deleted)

| File | Pages | Python chars | UTF-8 Bytes | Hits (`prob_13` / `prob_14` / `delet` / `k2s` / `matching`) |
|---|---:|---:|---:|---|
| `arthur2003.pdf` (`v10i1r41`, *The Restricted Arc-Width of a Graph*) | 18 | 38,728 | 40,155 | `0 / 0 / 0 / 0 / 0` (confirms zero mention of Problem 13 edge deletion from $K_{2s}$; combined w/ G2 Barát 2001 thesis `98`p + summary `14`p = `3` distinct OA PDFs / `130` pp. clean) |

## 3. Alias Web Searches (`7` queries)

Queries run: `"cocktail party graph" "circular-arc" "ply" OR "depth" OR "width" OR "arc-width"`, `"arc-width" "complete graph" "delete" OR "matching" OR "K_n" OR "K_{2s}"`, `"circular-arc" "ply" "complete graph" OR "clique" "intersection"`, `"vortex-width" OR "vortex width" "graph" "Barát" OR "Hajnal" OR "K_n"`, `"Question 6.10" "arc-width" OR "Barát" "complete graph"`, `"10.1016/j.dam.2004.12.004" "Hutchinson" "arc-width" OR "circular-arc"`, `site:arxiv.org "arc-width" OR "vortex-width" "Barát" OR "Hajnal" OR "graph"`.

- Zero prior resolutions of Problem 13 / Question 6.10 found under `arc-width`, `vortex-width`, `circular-arc ply`, or `cocktail party` terminology.

## 4. Disclosed Residuals

1. `OpenAlex` skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
2. `Hutchinson (2005)` (`10.1016/j.dam.2004.12.004`) full text paywalled (topic confirmed polar/rectilinear visibility); `3` hop-2 `OCv2` DOIs absent from `S2` (`10.1201/b16132-77`, `10.1016/j.dam.2024.09.024`, `10.1007/978-3-031-22203-0_29`) not fetched; hop-2 `S2` OA PDFs not individually scanned.
3. Carried over from G2: `isitsolved.com` `/api/search?q=arc-width` returned `28` of `62` server-capped items (all `28` unrelated; `5` exact queries `0`).
4. `DBLP` / `ECCC` / MathSciNet / zbMATH / Google Scholar not bypassed.
