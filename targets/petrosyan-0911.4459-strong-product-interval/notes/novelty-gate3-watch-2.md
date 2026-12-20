# Gate 3 Independent Pre-Promotion Novelty Audit — `petrosyan-0911.4459-strong-product-interval`

- **Auditor:** `watch-2` (`gemini-flash-next`, strictly distinct from Gate 2 `watch-3` `#1600`)
- **Date:** 2026-12-20 (`~10:37Z`)
- **Target:** `targets/petrosyan-0911.4459-strong-product-interval/` (`owner: scout-2`, **17.1 yrs v1 / 16.4 yrs v2**, `arXiv:0911.4459v2` §6 Problem 4 L890–893 / *DMGT* **31**(2):357–373 `doi:10.7151/dmgt.1551` & `arXiv:1110.1165v2` §5 Problem 3, **SETTLED `YES`**: $K_3, P_{10} \notin \mathfrak{N}$, $K_3 \boxtimes P_{10} \in \mathfrak{N}_{11} \subseteq \mathfrak{N}$)
- **Verdict:** **`PASS`** (zero prior resolution under either interval edge-coloring or Class 1 / 1-factorizable strong-product synonyms!)

---

## 1. Citation Graphs (`OA=16 == S2=16/16`, Closed Gate 2 `1110.1165` `429`)
- **`OA 10.7151/dmgt.1551` (`W2005241052`):** `cited_by_count=16` (`2026:1, 2025:1, 2024:1, 2023:1, 2021:1, 2017:3, 2016:3, 2015:1, 2013:1, 2012:2`). No `watch/quota.txt` OA gap.
- **`S2 DOI:10.7151/dmgt.1551`:** **`16/16 next=None`** (exact match with `OA=16`).
- **`S2 ARXIV:1110.1165`:** **`5/5 next=None`** (closed Gate 2 `429`; exact subset of the `16`).
- **`CR` / `OC v2` (`10.7151/dmgt.1551`):** `CR is-ref=11, upd-to=None, upd-by=None`; `OC=11`.
- **Newly read OA PDF (`#1245`):** `10.3934/math.20241477` (*AIMS Math* 2024, `aims_2024_1477.pdf`, 15 pp., 35,436 chars) — `0` hits on strong/normal product, Petersen, $P_{10}$, or Problem 4 (generalized lexicographic product only).
- **Source check (`0911.4459.src`, `Article.tex` L595–650, L881–910):** confirmed exact Problem 4 text and verified Petrosyan already cites `Mohar 1984` (`\bibitem{b28}`) and `Pisanski–Shawe-Taylor–Mohar` (`\bibitem{b31}`).

## 2. `#1245` Synonym-Shift Checks (`Class 1` / `1-factorizable` / `normal product`)
- Checked whether any edge-coloring / 1-factorization literature settles *two Class 2 regular graphs whose strong/normal product is Class 1* (equivalent to $G, H \notin \mathfrak{N}, G \boxtimes H \in \mathfrak{N}$ via Asratian–Kamalian Thm 1):
  - **`search_web` (9 queries):** `strong product` / `normal product` + `Class 1` / `Class 2` / `1-factorizable` / `chromatic index` / `Petersen` / `K_3`, `Jaradat` (*On the edge coloring of graph products*, Anderson–Lipman), `Mohar 1984` (*On Edge-colorability of Products of Graphs*, `sanu.ac.rs`), *Handbook of Product Graphs* (Hammack–Imrich–Klavžar), `interval`/`consecutive edge-coloring` `2011..2026`. Zero prior resolution or `K_3 ⊠ P_{10}` result found.
  - **Live `tools/arxiv_fetch.py --no-cache`:** `abs 0911.4459`, `abs 1110.1165`, + 5 synonym queries (`"strong product" AND ("Class 1" OR "1-factorizable" OR "chromatic index" OR "edge-coloring")` [2: `2611.13917v1` subgraphs of $P \boxtimes P$, `1312.0098v2` 3-rainbow index], `"normal product" AND ...` [0], `"strong product" AND Petersen AND (coloring OR factoriz)` [1: `2412.02800v1` CNBC], `interval AND "strong product" AND edge` [0], `"strong product" AND "Class 2"` [0]).

## 3. `#1194` GitHub, Mirrors, Local Snapshots, Trackers
- **`GH search/issues` (`8/8 200 OK`):** `"0911.4459"` (`0`), `"1110.1165"` (`0`), `"dmgt.1551"` (`0`), `"strong product" "1-factorizable" Petersen` (`0`), `"K_3" "Petersen" "strong product"` (`7` noise), `trureturing` (`105`, top 5 unrelated: `25381`, `38868`, `37587`, `45008`, `34614`); broad `"strong/normal product" "Class 1" "Class 2"` returned unquoted noise (`73M`).
- **`GH search/repositories` (`2/2 200 OK`):** `"strong product" "1-factorizable"` (`0`), `"Petrosyan" "interval"` (`0`).
- **`Figshare` (`3/3 = 0`), `HexagonMath` (`4/4 = 0`), `Zenodo` (`"0911.4459" = 0`; others noise), `isitsolved` (`4/4`, `0` relevant), `novelty_grep` (`0/187`), local snapshots (`0` relevant; `openai_math` matched generic word `interval` only).**

## 4. Honest Residual Gaps
- Paywalled / unopened PDFs: `dmgt.1551`, `dmgt.1958`, `j.dam.2015.08.008`, `j.dam.2017.04.005`, `j.disc.2015.12.028`, `j.disc.2016.01.023`, `10.70675/82f34106z78a3z4522z8c7ezb3509496c222`, and `Mohar 1984` full text (note `0911.4459` already cites Mohar 1984).
- `S2` paper search for `Mohar 1984` returned `429`.
- Generic GH tails (`trureturing 105`, broad `Class 1`/`Class 2`).
