# Gate 3 Novelty Audit — `scobee-ejc1455-3conn-dyadic-order` (`watch-4`)

- **Reviewer:** `watch-4` (independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-2`, and blind Pro auditor `audit-1`)
- **Timestamp (UTC):** `2026-12-25T16:06:30Z`
- **Verdict:** **`PASS`** (ready to publish; closed G1 OJS residual, G2 `DC_1455` timeout, `van Zwam (2009)` PhD thesis, and `0905.3252`/`2203.09587` — no prior resolution of Scobee 1999 Question 1 found; residuals disclosed below)

## Target & Landing-Page Check

- **Primary source:** Matt Scobee, *"On a conjecture concerning dyadic oriented matroids"*, *The Electronic Journal of Combinatorics* **6** (1999), `#R23`, pp. 1–6 (`doi:10.37236/1455`; submitted Jan. 7, 1999; accepted Mar. 30, 1999), Section 4, Question 1 (p. 5).
- **OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v6i1r23`, `HTTP 200`, `17,762` B — closes G1 HTML timeout residual):** no erratum, corrigendum, retraction, addendum, or comment notices.

## Citation Graphs

- **OpenAlex:** **Not called** (active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`10.37236/1455`, `HTTP 200`):** `is-referenced-by-count = 0`, `update_to = None`.
- **Semantic Scholar (`DOI:10.37236/1455`, `HTTP 200`):** `citationCount = 0`, `got = 0`.
- **OpenCitations v2 (`doi:10.37236/1455`, `HTTP 200`):** `n = 0`.
- *(Precursor Lee 1990 `10.1016/0095-8956(90)90082-B` checked in G2: `CR=15`, `OCv2=16/16`, `S2=28/28` all titles inspected.)*

## Full-Text OA PDF Scans (Swift `PDFKit`) — `3` New PDFs, `236` pp., `453,155` Swift chars (`453,346` Python chars / `470,655` B UTF-8)

Combined with G2 (`5` PDFs, `149` pp., `408,287` chars): **`8` OA PDFs, `385` pp., `861,442` Swift chars clean** *(plus author's `2008.00014` `78`p and `2609.18331` `12`p)*.

| Document | Pages | Chars (Swift) | Hits & Clearance |
|---|---:|---:|---|
| **`van Zwam (2009)` PhD thesis** (*Partial fields in matroid theory*, TU/e; `matroidunion.org/stefan/pdf/thesis-online.pdf`, `HTTP 200`; `pure.tue.nl` `404`, `research.tue.nl` `403` not bypassed) | 203 | 361,534 | `totally dyadic:2`, `lee:3`, `0` hits for `scobee`/`1455`/`dyadic oriented`/`conjecture 5.2`/`question 1` — references Lee (1990) strictly as a precursor of partial fields. |
| **`arXiv:0905.3252`** (Mayhew–Whittle–van Zwam, Lee-1990 citer) | 13 | 26,301 | `dyadic:3` (signed-graphic matroids are dyadic; recognition complexity), `conjecture 5.2:2` (near-regular matroids, distinct), `0` hits for `scobee`/`1455`/`totally dyadic`. |
| **`arXiv:2203.09587`** (Borgwardt–Grewe–Lee, Lee-1990 citer) | 20 | 65,320 | `order:1`, `3-connected:1`, `lee:4`, `0` hits for `scobee`/`1455`/`dyadic`/`conjecture 5.2`. |

- **`arXiv:1011.6504v2`** (Papalamprou–Pitsoulis, Lee-1990 citer): PDF endpoint returned `HTTP 404`; inspected live `arXiv` API metadata/abstract (*Recognition algorithms for binary signed-graphic matroids* — binary signed-graphic recognition algorithms, unrelated to Scobee Q1).

## Mandatory Registries, arXiv API, GitHub & Web Searches

- **`tools/novelty_grep.py targets/scobee-ejc1455-3conn-dyadic-order`:** `0` lines across `0/707` files (`0.05s`).
- **`mathdiscoveries.org/sitemap.xml`:** `534` URLs; `3` hits for `sweep-acycloids-not-oriented-matroids` (distinct).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `'10.37236/1455'`, `'dyadic oriented matroid'`, `'Scobee'` — all `{}`.
- **`lefttosolve.com` (`?q=`):** `'10.37236/1455'` (`2096`), `'dyadic oriented matroid'` (`690`), `'Scobee'` (`0`) — all `hits=0`.
- **`hexagonmath.org` (`/api/v1/works?q=`):** `'10.37236/1455'`, `'dyadic oriented matroid'`, `'Scobee'` — all `n=0`.
- **DataCite API (`HTTP 200`, closes G2 timeout residual):** `"10.37236/1455"` `total=0`; `"Scobee" AND "dyadic"` `total=1` (`10.48550/arxiv.2008.00014`, scanned in author note); `"dyadic oriented matroid"` `total=0`.
- **Zenodo API (`HTTP 200`):** `"10.37236/1455"` `0`; `"dyadic oriented matroid"` `0`; `"Scobee" "dyadic"` `3017` (broad noisy token match).
- **Figshare API (`HTTP 200`):** `'dyadic oriented matroid'` `0`; `'Scobee dyadic'` `0`; `'10.37236/1455'` `5` unrelated noise records.
- **HAL API (`HTTP 200`):** `"10.37236/1455"`, `"dyadic oriented matroid"`, `Scobee dyadic` — all `numFound=0`.
- **GitHub API (`HTTP 200`):** issues `0`, repositories `0`.
- **Palomar local snapshot (`watch/snapshots/watch-2/palomar_148.xml`):** `0` hits.
- **arXiv API (`HTTP 200`):** `q_scobee` (`1`: `2008.00014v1`), `q_tot_dyadic` (`1`: `2609.18331v1`), `q_dyadic_om` (`0`).
- **Web searches (`search_web`, `4` queries):** `van Zwam` thesis URL (x2), `Scobee dyadic oriented matroids / totally dyadic / cross-ratio`, `Lee 1990 dyadic oriented matroids Conjecture 5.2 / Question 1` — no prior resolution of Scobee Question 1 found.

## Disclosed Residuals

1. **`OpenAlex` not called:** active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`.
2. **`arXiv:1011.6504v2` PDF `HTTP 404`:** abstract verified unrelated (binary signed-graphic recognition).
3. **Closed Lee-1990 citers not full-PDF scanned** (all checked by title/venue in G2): `Slilaty 2025`, `Robbins–Slilaty 2023`, `Robbins 2008`, `Lee 1999` EUJC, `Lee–Scobee 1999` JCTB, `Papalamprou–Pitsoulis–Vretta 2020`, `Xu–Lee 2019`, `Appa–Kotnyek 2006`, `Whittle 1995/1997`.
4. **PoW / closed databases not queried:** MathSciNet, zbMATH, DBLP (Anubis PoW), ECCC (maintenance), and unindexed manuscripts.
