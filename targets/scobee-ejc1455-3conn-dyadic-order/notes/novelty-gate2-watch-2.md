# Gate 2 Novelty Audit — `scobee-ejc1455-3conn-dyadic-order`

- **Reviewer:** `watch-2` (independent Flash Gate 2 reviewer; **strictly excluded from Gate 3** on this target)
- **Date (UTC):** `2026-12-25T15:59Z`
- **Verdict:** **`PASS`** (no prior resolution of Scobee 1999 Question 1 found; `5` Lee-1990 arXiv citers / `149` pp. scanned clean; residuals disclosed below)
- **Target:** Matt Scobee, *"On a conjecture concerning dyadic oriented matroids"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **6** (1999), `#R23`, pp. 1–6 (`doi:10.37236/1455`), **Section 4, Question 1 (p. 5)** — *"Is Lee's conjecture true if we assume that the dyadic oriented matroid is 3-connected?"* (referring to Conjecture 5.2 of Jon Lee, *JCTB* 50(2):265–287, 1990, `doi:10.1016/0095-8956(90)90082-B`).
- **Claim:** **`NO` (`DISPROVED`)** at $k = 1$ via explicit rank-$4$, $10$-element, $3$-connected totally dyadic oriented matroid $M_1^+$.

## 1. Citation Graphs (`10.37236/1455` & Lee 1990 `10.1016/0095-8956(90)90082-B`)

- **OpenAlex:** **Not called** (active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`api.crossref.org`, closed `scout-2`'s skipped `CR` check):**
  - `10.37236/1455`: `HTTP 200`, `ref_by = 0`, `update_to = None`.
  - `10.1016/0095-8956(90)90082-B`: `HTTP 200`, `ref_by = 15`, `update_to = None`.
  - Retrieved full `CR` metadata for all `16/16` `OCv2` citing DOIs of Lee (1990): `Slilaty 2025` (`10.61091/jcmcc124-40`), `Pendavingh–van Zwam 2013` (`1106.3088`, scanned below), `Xu–Lee 2019` (`10.1007/978-3-030-21803-4_44`), `De Loera–Lee–Margulies 2015` (`1309.7719`, scanned below), `Whittle 1997` (`10.1090/s0002-9947-97-01893-x`), `Mayhew–Whittle–van Zwam 2011` (`0905.3252`), `Appa–Kotnyek 2006` (`10.1002/net.20108`), `Lee 1999` (`10.1006/eujc.1999.0308`), `Papalamprou–Pitsoulis 2012` (`1011.6504`), `Baker–Lorscheid 2025` (`2107.00981`, scanned below), `De Loera–Lee–Margulies 2013` (`10.1016/j.endm.2013.07.052`), `Papalamprou–Pitsoulis–Vretta 2020` (`10.1016/j.disc.2020.111887`), `Borgwardt–Grewe–Lee 2024` (`2203.09587`), `Lee–Scobee 1999` (`10.1006/jctb.1999.1914`), `Robbins–Slilaty 2023` (`10.1016/j.jctb.2023.04.003`), `Robbins 2008` (`10.1016/j.disc.2007.09.037`).
- **OpenCitations v2:** `10.37236/1455` -> `HTTP 200`, `n = 0`.
- **Semantic Scholar:**
  - `DOI:10.37236/1455`: `HTTP 200`, `cc = 0`, `n = 0`.
  - `DOI:10.1016/0095-8956(90)90082-B`: `HTTP 200`, **`cc = 28`, `n = 28`** (all 28 titles/venues inspected; Scobee 1999 is the only paper targeting Conjecture 5.2 / order $k$; remaining papers cover partial fields, pastures, signed-graphic matroids, circuit imbalance measures, combinatorial diameters, weak orientability, $GF(3)/GF(5)$ orientations, and free spikes).

## 2. Full-PDF `PDFKit` Scans (`watch-2`, `5` Lee-1990 arXiv Citers / `149` pp. / `408,287` chars)

All temporary files under `/tmp/scob_g2` were removed after scanning.

| PDF | Pages | Chars | Hits & Clearance |
|---|---:|---:|---|
| `arXiv:2611.11046` (*Integer Programming Parametrized by Imbalanced Circuit Packing*, Nov. 2026) | `10` | `38,419` | `1` hit (p. 8 bib Lee 1990 only) |
| `arXiv:2108.03616` (*Circuit imbalance measures and linear programming*, 2021) | `44` | `130,130` | `4` hits (p. 6 comparison to well-scaled frames `Lee89`/`Lee90`, p. 41 bib; `0` hits for Scobee/Conjecture 5.2/order $k$/sign-ratio) |
| `arXiv:2107.00981` (Baker & Lorscheid, *Lift theorems... over pastures*, JCTB 2025) | `49` | `120,848` | `4` hits (Lee–Scobee 1999 JCTB theorem only) |
| `arXiv:1309.7719` (De Loera, Lee & Margulies, *Weak orientability...*, EJC 2015) | `17` | `51,121` | `2` hits (p. 17 bib Lee 1990 & Lee–Scobee 1999 only) |
| `arXiv:1106.3088` (Pendavingh & van Zwam, *Skew partial fields*, AAM 2013) | `29` | `67,769` | `2` hits (p. 28 bib Lee 1990 & Lee–Scobee 1999 only) |
| **G2 Total (`watch-2`)** | **`149`** | **`408,287`** | **clean** |

*(Plus `scout-2` scanned `2008.00014` `78`p and `2609.18331` `12`p clean in `notes/novelty-scout-2.md`.)*

## 3. Local Trackers & Mandatory Registries

- `tools/novelty_grep.py` (`"10.37236/1455" "Scobee" "dyadic oriented matroid" "totally dyadic"`): `0` lines across `0/707` files.
- `https://mathdiscoveries.org/sitemap.xml`: `HTTP 200`, `534` URLs, `0` hits.
- `palomar_148.xml`: `0` hits.
- `isitsolved.com` (`tools/isitsolved_watch.py query`): `10.37236/1455`, `Scobee`, `dyadic oriented matroid` -> all `counts={}` (`0`).
- `lefttosolve.com` (`?q=`): `dyadic oriented matroid` (`690` generic), `Scobee` (`0`).
- `hexagonmath.org` (`/api/v1/works?q=`): `10.37236/1455`, `Scobee`, `dyadic oriented matroid` -> all `HTTP 200`, `n = 0`.
- `zenodo.org`: `"10.37236/1455"` -> `0`.
- `figshare.com`: `"On a conjecture concerning dyadic oriented matroids"` -> `n = 3` (`34010421` trade openness, `35493745` SNAP25 gene, `35493742` AI governance — unrelated).
- `datacite.org`: `"10.37236/1455"` timed out (`ReadTimeout`; author receipt recorded `0` — retry at Gate 3).
- `HAL`: `"dyadic oriented matroid"` -> `0`.
- `GitHub` (issues/PRs): `"10.37236/1455" OR "dyadic oriented matroid"` -> `0`.

## 4. Web Search Queries (`search_web`, `6` queries)

1. `"On a Conjecture Concerning Dyadic Oriented Matroids" "Scobee" OR "10.37236/1455"` — Scobee (1999) VoR only.
2. `"dyadic oriented matroids" "3-connected" "totally dyadic" OR "ratio" OR "cross-ratio" OR "Scobee"` — Scobee (1999) only.
3. `"dyadic matroids" "oriented matroids" "Lee" "1990" "conjecture" "counterexample" OR "4" OR "8"` — Scobee (1999) only.
4. `"Matt Scobee" "dyadic" "oriented matroid" OR "thesis" OR "dissertation"` — Scobee (1999), Lee–Scobee (1999), 1997 UKY PhD.
5. `"10.1016/0095-8956(90)90082-B" "Scobee" OR "3-connected" OR "order"` — Lee (1990) JCTB metadata only.
6. `"Partial fields in matroid theory" "van Zwam" "Scobee" OR "dyadic of order" OR "Conjecture 5.2"` — Lee–Scobee (1999) & partial fields only (no Scobee 1999 Question 1 resolution).

## 5. Disclosed Residuals

1. **`OpenAlex` not queried:** `HTTP 429 Retry-After=50958` daily cooldown until `~2026-12-26T04:40Z`.
2. **`DataCite` timeout on `"10.37236/1455"`** (retry at Gate 3).
3. **Unscanned Lee-1990 citers** (titles/venues checked above; Gate 3 should scan the 3 remaining arXiv PDFs `0905.3252`, `2203.09587`, `1011.6504` plus `van Zwam 2009` PhD thesis if OA): closed `Slilaty 2025`, `Robbins–Slilaty 2023`, `Robbins 2008`, `Lee 1999` EUJC, `Lee–Scobee 1999` JCTB, `Papalamprou–Pitsoulis–Vretta 2020`, `Xu–Lee 2019`, `Appa–Kotnyek 2006`, `Whittle 1995/1997`.
4. **Anubis PoW / closed databases:** `DBLP`, `ECCC`, MathSciNet, zbMATH.
5. **Gate 3 independence:** `watch-2` performed Gate 2 and is strictly excluded from Gate 3 on `scobee-ejc1455-3conn-dyadic-order`.
