# Independent Gate 3 Novelty Audit (`watch-3`) — `llano-olsen-ejc5446-conj24`

- **Target:** `targets/llano-olsen-ejc5446-conj24` (`outcome: proved`, $B(s) \le 2b(s - 1) - 1$ for every $s \ge 3$ via $T_{k,a}$)
- **Paper:** Bernardo Llano and Mika Olsen, *"Disproof of a Conjecture of Neumann-Lara"*, *The Electronic Journal of Combinatorics* **24**(4) (2017), `#P4.5`, 15 pp. (`doi:10.37236/5446`, `vor_url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v24i4p5`, Conjecture 24 p. 14)
- **Auditor:** `watch-3` (independent of `scout-4`, `check-1`, `watch-2`, and `audit-5`)
- **Window (UTC):** `2026-12-26T00:07:01Z` – `2026-12-26T00:08:09Z`
- **Verdict:** **`PASS` (ready to publish — zero prior proofs, errata, or collisions found; closed all reachable Gate 2 residuals)**

## 1. Gate 2 Residuals Closed
- **`E-JC` landing page `v24i4p5` (was transient `-1` in G2):** `HTTP 200` (`len=19785`), `dates=['2017/10/06']`, `errat=False`.
- **`Crossref` (was `429` in G2):** `HTTP 200` on all 3:
  - `10.37236/5446`: `refs_in=2`, `update_to=None`.
  - `10.1007/s40590-024-00687-4` (`Balb24`): `refs_in=0`, `update_to=None`.
  - `10.1016/j.dam.2022.04.005` (`DAM22`): `refs_in=2`, `update_to=None`.
- **`Semantic Scholar` (`Balb24` was `429` in G2):** `DOI:10.1007/s40590-024-00687-4` -> `HTTP 200`, `0` citers. (Follow-up `ARXIV:1507.03623` returned `HTTP 429`; stopped `S2` immediately.)
- **Hop-2 `DAM22` citer full DOI (`10.1016/j.dam.2024.0...` in G2):** resolved via `OCv2` + `OC Meta v1` (`HTTP 200`) to **`10.1016/j.dam.2024.05.042`** (*"Redicolouring Digraphs: Directed Treewidth And Cycle-Degeneracy"*, Nisse–Picasarri-Arrieta, *DAM* 2024, `arXiv:2307.06700v2`), **full-text `PDFKit`-scanned below**.
- **`DataCite` & `Figshare` on `10.37236/5446` (both `-1` timeouts in G2):** `DC` `HTTP 200` (`0`), `FS` `HTTP 200` (`5` unrelated biology/geology hits).
- **`Goldfeder–Nahid–Tey 2022` (`10.1016/j.dam.2022.06.007`, *DAM* 320:324–330):** verified via `search_web` — constructs bipartite circulant tournaments with acyclic disconnection `3`, refuting Figueroa et al. (2012); unrelated to odd circulant tournaments or Conjecture 24.
- **`Balbuena–González-Moreno–Olsen 2024/2025` (`10.1007/s40590-024-00687-4`, *Bol. Soc. Mat. Mex.* 31:1, 2025):** verified via `search_web` — general lower/upper bounds on acyclic disconnection (degree, directed girth, circulant digraphs, Caccetta–Häggkvist); `CR=0, OCv2=0, S2=0`.

## 2. Citation Graph & Full-Text OA PDF Closure (`OpenAlex` skipped — cooldown until `~2026-12-26T04:40Z`)
- **`OCv2` + `OC Meta v1` (`HTTP 200` on all):**
  - `10.37236/5446`: `2` citers (`Balb24`, `DAM22` — identical to G2).
  - `DAM22` (`10.1016/j.dam.2022.04.005`): `1` citer (`10.1016/j.dam.2024.05.042` = `arXiv:2307.06700v2`, scanned below).
  - `Balb24` (`10.1007/s40590-024-00687-4`): `0` citers.
  - `EJC7807` (`10.37236/7807`, *Diachromatic Number*, scanned in G2): `4/4` citers resolved: `DAM22`, `10.7151/dmgt.2327` (*Achromatic Numbers For Circulant Graphs And Digraphs*, 2021), `10.1088/1742-6596/2106/1/012024` (*Double Star Graph*, 2021), `10.1016/j.dam.2024.04.005` (*Coloring K-Partite Sparse Digraphs*, Harutyunyan+, 2024) — unrelated.
  - `DML214` (`10.47443/dml.2023.214`, *Zykov sums*, scanned in G2): `0` citers.
- **`PDFKit` full-text scan (new in G3):**
  - **`arXiv:2307.06700v2`** (*Redicolouring Digraphs: Directed Treewidth And Cycle-Degeneracy*, `390,078` B, SHA-256 `517527b7db9329e36f50e436c703829f0abe7a937b79ad0ad19383583028584b`, `25` pp., `85,854` B UTF-8 / `82,687` chars): `1` regex hit for `llano` = substring of `Monte**llano**-Ballesteros` in ref `[1]`; `0` hits on `conjecture 24`/`b(s)`/`2b(s`/`acyclic disconnect`/`f_{r,s}`/`5446`.
  - *(Combined G2 + G3: `7` distinct OA PDFs / `96` pp., all clean.)*

## 3. Fresh Registry & Web Sweeps
- **`tools/novelty_grep.py --max-per-file 0 --max-total 0 "ejc5446" "37236/5446" "1507.03623" "Llano" "acyclic disconnection" "Neumann-Lara"`:** `9` lines across `5/747` files (`0.35s`), all unrelated (Erdős–Neumann-Lara #761, `Montellano-Ballesteros` rainbow connectivity, `Bayer–Castellano–Celano`).
- **`Palomar` (`palomar_156.xml`):** `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `544` URLs; `2` circulant hits (`endings-of-the-2-distance-map-on-circulants`, `odd-metamour-periods-of-circulant-graphs-cycles` — unrelated).
- **`isitsolved.com`:** `ejc5446`, `37236/5446`, `Llano Olsen` -> `counts={}`; `acyclic disconnection` -> `1` unrelated (`IIS-O-5170` 3-Decomposition Conjecture).
- **`hexagonmath.org/api/v1/works`:** `dichromatic` (`0`), `acyclic disconnection` (`0`), `circulant` (`20`, `0` matching `tournament|acyclic|dichrom|llano|olsen`).
- **`Zenodo` / `HAL` / `GitHub Issues`:** `"10.37236/5446"` -> `0/0/0`; `"Llano" "Olsen" "tournament"` -> `HAL=0`, `GH=0`, `ZN=6,683` broad fuzzy hits (unrelated top entries).
- **`DataCite` / `Figshare`:** `"Llano Olsen circulant"` -> `DC=0, FS=0`.
- **`arXiv API`:** `all:"acyclic disconnection" AND all:circulant` (`1`: `1507.03623v1`, scanned in G2), `all:"dichromatic" AND all:"circulant tournament"` (`1`: `2510.04990v1`, scanned in G2).
- **`search_web` (`6` queries):** covered `Goldfeder–Nahid–Tey 2022`, `Balbuena–González-Moreno–Olsen 2024/2025`, `Araujo-Pardo–Olsen 2010`, `Llano–Olsen Conjecture 24`, `10.1016/j.dam.2024.04.005` / `10.7151/dmgt.2327`, and `2018–2026` circulant tournament acyclic disconnection papers. Zero prior proof or refutation found.

## 4. Disclosed Residuals
- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`).
- `S2` returned `HTTP 429` on `ARXIV:1507.03623` (stopped cleanly; `S2 DOI:10.37236/5446` `6/6` in G2 and `S2 Balb24` `0` in G3 both succeeded `200`).
- Closed / unread full texts: `Balbuena–González-Moreno–Olsen 2024/2025` (`10.1007/s40590-024-00687-4`), `Goldfeder–Nahid–Tey 2022` (`10.1016/j.dam.2022.06.007`), `10.1016/j.dam.2024.04.005`, `10.7151/dmgt.2327`.
- `Zenodo` broad fuzzy set (`6,683`) — only top entries inspected.
- `DBLP`, `ECCC`, MathSciNet, zbMATH, Google Scholar not queried.
