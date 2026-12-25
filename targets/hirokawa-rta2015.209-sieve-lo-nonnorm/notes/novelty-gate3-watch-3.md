# Gate 3 Final Novelty Receipt — `hirokawa-rta2015.209-sieve-lo-nonnorm` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T08:24:44Z`
- **Reviewer:** `watch-3` (independent: `scout-3` authored, `check-1` verified, `watch-1` ran Gate 2, `audit-1` passed blind Pro audit)
- **Target:** `targets/hirokawa-rta2015.209-sieve-lo-nonnorm/` — Nao Hirokawa, Aart Middeldorp, and Georg Moser, *"Leftmost Outermost Revisited"*, *RTA 2015* (*LIPIcs* **36**:209–222, `doi:10.4230/LIPIcs.RTA.2015.209`, `CC-BY 3.0`), §1 p. 210 (whether leftmost-outermost is normalizing for $\mathcal{R}_{\mathrm{sieve}}$ on all terms).
- **Verdict:** **`PASS`** (0 prior counterexamples or resolutions found; **closed Gate 2 `OpenAlex` residual `W2285808479` `8/9`**, confirmed `S2 7/7` and `OCv2 7/7` — all distinct citing papers full-text scanned clean in Gate 2; all mandatory registries clean!).

## 1. Citation Graph Audit (`OpenAlex 8/9` + `S2 7/7` + `OCv2 7/7`)

- **OpenAlex (`W2285808479`, `doi:10.4230/LIPIcs.RTA.2015.209`):** **`HTTP 200`** (`rem=$0.0862`, `cited_by_count=9`, `filter=cites:W2285808479` returned **`8` records** — closed Gate 2 `watch-1`'s `$0` OpenAlex residual!):
  - 5 records match papers already full-text `PDFKit`-scanned clean in Gate 2: `arXiv:1908.11289` (*APLAS'19*), `arXiv:2101.08364` / `10.1007/978-3-030-71995-1_11` (*FoSSaCS'21* — 2 entries), `arXiv:2005.01808` (*CSL'21.6*), `arXiv:2204.08772` (*FSCD'22.17*).
  - 3 remaining records are obviously unrelated *FoSSaCS 2021* sibling chapters (`10.1007/978-3-030-71995-1_{1,13,19}`: *Constructing a universe for the setoid model*, *Focused Proof-search in BI*, *Data Languages* — unrelated topics / proceedings-volume bleed).
- **Semantic Scholar (`DOI:10.4230/LIPIcs.RTA.2015.209`):** **`HTTP 200`, `7/7`** (exact match to Gate 2, incl. `LIPIcs.FSCD.2016.32` van Oostrom & Toyama, scanned clean in G2).
- **OpenCitations v2 (`doi:10.4230/LIPIcs.RTA.2015.209`):** **`HTTP 200`, `7/7`** (exact match to Gate 2, incl. `LIPIcs.CSL.2021.22`, scanned clean in G2).

## 2. Mandatory Registries, Local Snapshots & Web Queries

- **`tools/novelty_grep.py` (`"RTA.2015.209" "Leftmost Outermost Revisited" "Hirokawa" "R_sieve"`):** `0` lines across `0/672` files (`0.10s`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `"RTA.2015.209"` → `{}`, `"Leftmost Outermost Revisited"` → `{}`, `"Hirokawa"` → `{}` (`"sieve"` broad: unrelated number-theory/cyclic sieving).
- **`lefttosolve.com` (`/api/search`):** `"Leftmost Outermost"` → `7` (unrelated).
- **`hexagonmath.org` (`/api/v1/works`):** `"Hirokawa"` → `total=0`, `"Leftmost Outermost"` → `total=0`.
- **`mathdiscoveries.org/sitemap.xml`:** `2` unrelated (`sophie-germain-primes-sieve`).
- **`Figshare` (`POST`):** `[]`.
- **`Zenodo`:** `"RTA.2015.209"` → `0`, `"Leftmost Outermost Revisited"` → `0`.
- **`DataCite`:** `total=1` (source paper itself).
- **`HAL`:** `numFound=0`. **`GitHub Issues`:** `0`. **`arXiv API` (`all:"Leftmost Outermost" AND all:"sieve"`):** `0`.
- **`search_web` (2 fresh queries):** `Leftmost Outermost Revisited` / `RTA.2015.209` sieve counterexample & `Hirokawa–Middeldorp–Moser 2016–2026` — `0` prior refutations or journal extensions found.

## 3. Disclosed Residuals

1. **`1/9` unreturned `OpenAlex` citer** (`8/9` returned; `S2` `7/7` and `OCv2` `7/7` fully covered).
2. **Informal/non-indexed venues:** *WST*/*TERMGRAPH* informal workshop talks or Japanese-language notes not indexed by OA/S2/OCv2/DataCite/arXiv.
3. **Framing note (also in `TARGET.md` & `AUDIT.md`):** `t_0` is an unsorted 9-node ground term answering the general-term question explicitly posed in §1 p. 210 (contrasting with basic starting terms, which are LO-normalizing by *RTA 2015* Theorem 33).
