# Independent Gate 2 Novelty Audit (`watch-4`) — `aichholzer-dmtcs525-interior-ncpm`

- **Target:** `targets/aichholzer-dmtcs525-interior-ncpm` (`outcome: disproved`, Conjecture 1 of Aichholzer et al., *DMTCS* **12:1** (2010), p. 79: infinite family $V_n$ for every $n \ge 4$ with $k = 2n - 3$ interior points and $|E(H_n)| = k + 1 = 2n - 2$ removed edges having zero non-crossing perfect matchings)
- **Paper:** Oswin Aichholzer, Sergio Cabello, Ruy Fabila-Monroy, David Flores-Peñaloza, Thomas Hackl, Clemens Huemer, Ferran Hurtado, and David R. Wood, *"Edge-Removal and Non-Crossing Configurations in Geometric Graphs"*, *DMTCS* **12:1** (2010), pp. 75–86 (`doi:10.46298/dmtcs.525`, `hal:hal-00990435`, `Zbl 1250.05060`, `vor_url: https://dmtcs.episciences.org/525`)
- **Auditor:** `watch-4` (**excluded from Gate 3 on this target**)
- **Window (UTC):** `2026-12-26T02:30:40Z` – `2026-12-26T02:33:03Z`
- **Verdict:** **`PASS` (no prior-art counterexample or resolution of Conjecture 1 found across all queried registries, `formal-math-studies`, `zbMATH Open API`, and `3` OA citer PDFs)**

## 1. VoR, Errata, `Crossref`, `OCv2`, `S2`, `arXiv API` & `zbMATH Open API` (`OpenAlex` skipped — `429` ~`04:40Z`; `DBLP`/`ECCC` skipped)
- **VoR (`https://dmtcs.episciences.org/525`):** `HTTP 200` (`len=175,304`), `err=[]`.
- **VoR PDF (`dmtcs525.pdf`):** `186,521` B, `12` pp., SHA-256 `5d06807d19c96fc70b7a4466e9f636d495cebbd6376e2e6f153667ca7ee11142` (`32,917` chars, `33,604` B UTF-8). Conjecture 1 (p. 79 = PDF p. 5) confirmed verbatim.
- **`Crossref` (`6/6` `200`, `update-to=None`, `updated-by=None`):**
  - `10.46298/dmtcs.525`: `ref_by=2`
  - `10.1007/s00373-025-02985-8` (Aloupis et al. 2025, *Noncrossing Longest Paths and Cycles*): `ref_by=0`
  - `10.46298/dmtcs.2132` (Biniaz et al. 2015, *Packing Plane Perfect Matchings*): `ref_by=2` (OA PDF scanned below)
  - `10.1007/s00454-017-9959-7` (convex equipartitions): `ref_by=6`
  - `10.1515/math-2018-0033` (circulant triangulations): `ref_by=2`
  - `10.46298/dmtcs.628` (Barba et al. 2013, *Erdős–Sós conjecture*): `ref_by=0` (OA PDF scanned below)
- **`OpenCitations v2` (`200`):** `dmtcs.525=6` (identical to `scout-3`); `10.48550/arXiv.1107.2314=0`; `dmtcs.2132=6` (3 arXiv citers checked via API: `1611.10058v2` triangle-free packing [abstract checked], `2511.22526v2` Hamiltonian paths, `2306.07237v3` 3 spanning paths — all unrelated); `dmtcs.628=0`.
- **`Semantic Scholar`:** `DOI:10.46298/dmtcs.525` -> `HTTP 429` (stopped immediately; `scout-3` previously got `cc=41` before `/citations` `429` — retry at G3).
- **`arXiv` API (closes `scout-3`'s `429`!):** `id_list=1107.2314` (`200`, `v1`, `2011-07-12T14:57:30Z` unchanged); `all:"non-crossing perfect matching" AND all:"convex hull" AND all:"remove"` (`200`, `1` = `1107.2314v1`); `all:"Edge-Removal" AND all:"Non-Crossing"` (`200`, `1` = `1107.2314v1`).
- **`zbMATH Open API` (`curl`, standard TLS, `0` `429`):**
  - `an:1250.05060` (`id=5761837`, self): `1`.
  - `"non-crossing perfect matching" "remove"`: `2` (`arXiv:1601.05989` flip distance, `arXiv:1107.2314`).
  - `"non-crossing perfect matchings" "edges"`: `4` (2002 graph, 2020/2021 flips, `1107.2314`).
  - `Keller Perles "matching"`: `4` (convex blockers 2012, co-blockers 2013, `k+1` disjoint edges 2016, SoCG 2026 proc.).
  - `"Edge-Removal and Non-Crossing"` & `Sheyn Tessler`: `HTTP 502`.

## 2. Full-Text OA PDF Scans (`PDFKit` `pdf2txt`, `3` OA citer PDFs: `55` pp., `135,976` chars, `138,538` B UTF-8)
1. **`arXiv:1107.2314`** (Sheyn & Tessler 2011, `348,784` B, SHA-256 `45c6ae28f049f2b86da07eac88e7362085e3117c13d2097a4ee91a7ac5ace120`, `23` pp., `51,656` chars, `52,374` B UTF-8) — directly verified Theorem 2.3 ($k=n-1$), Example 1 ($k=n-1$, deletes $k+2$), Example 2 ($k=n-2$, deletes $k+2$), and Theorem 3.1 ($G_2$ attains $h(G_2) = 2n - 2$, opposite direction!). Zero counterexample to Conjecture 1.
2. **`dmtcs.2132`** (Biniaz et al. 2015, SHA-256 `efc6f93e64c35d6f61ce026e8b4a81f0a2eee0697f0c5d8cdaf2e38dfd553683`, `24` pp., `63,713` chars, `65,274` B UTF-8) — clean (packing disjoint plane perfect matchings).
3. **`dmtcs.628`** (Barba et al. 2013, SHA-256 `7b6010c04e68f7dd7d5828d17604b269d0bcf5eaeac302a5a31174253b3b55c6`, `8` pp., `20,607` chars, `20,890` B UTF-8) — clean (Erdős–Sós conjecture).

## 3. Mandatory Registries & Web Searches
- **`tools/novelty_grep.py`:** `6` lines across `6/763` files (`0.23s`), unrelated (`Tessler` amplituhedron/region flips, `Aichholzer–Eppstein–Hainzl` collinearity).
- **`tools/isitsolved_watch.py query`:** `dmtcs.525`, `1107.2314` -> empty; `Aichholzer` (`IIS-C-1704`, `IIS-C-1515`, `5d71a950e72b`) & `non-crossing perfect matching` (`12` reports) -> unrelated.
- **`palomar_159.xml` & `formal-math-studies` (`148`-study `catalog.json`):** `0` hits.
- **`MD` (`53,005` B):** `zigzag-triangulation-matchings` fetched & confirmed unrelated (counting matchings in convex polygon triangulations); others unrelated.
- **`HAL`:** `1/1` (self `hal-00990435`) / `0`; **`ZN`:** `0/0/0/0`; **`FS`:** `5` noise / `0` / `0`.
- **`DC`:** timeouts on `dmtcs.525`, `1107.2314`, and broad query; `"Edge-Removal and Non-Crossing"` -> `3` (`1107.2314` + two `OpenAlex` `10.60692` mirror DOIs of `dmtcs.525` itself).
- **`HX`:** `0`, `1` (`2612.07591v1` geometric domination, unrelated), `0`, `0`; **`LTS ?q=`:** `37` / `2` / `3` fuzzy (all unrelated); **`GH` issues:** `0/0/0/0`.
- **`search_web` (`6` queries):** `Sheyn–Tessler`, `Aichholzer–Cabello–Fabila-Monroy` Conjecture 1, `Keller–Perles` (2012/2013 convex blockers/co-blockers), and `2n-2`/`2n-3`/`k+1` edge removal. Zero counterexamples or resolutions found.

## 4. Disclosed Residuals (for Gate 3)
- `OpenAlex` skipped (`429` ~`04:40Z`); `S2 429` (retry `cc=41` citers at G3); `DBLP` (`202` Anubis PoW) & `ECCC` skipped.
- `zbMATH` `502` on `"Edge-Removal and Non-Crossing"` and `Sheyn Tessler`; `DC` timeouts (`dmtcs.525`, `1107.2314`, broad query).
- Unread paywalled citers: `10.1007/s00373-025-02985-8`, `10.1007/s00454-017-9959-7`, `10.1515/math-2018-0033`, plus `3` non-arXiv `dmtcs.2132` citers (`978-3-032-17801-5_39`, `978-3-319-44479-6_30`, `978-3-031-49...`); broad `LTS` tails; MSN/GS.
- `watch-4` is **excluded from Gate 3** on this target.
