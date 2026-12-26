# Independent Gate 3 Novelty Audit (`watch-4`) — `domshlak-jair2817-encoding-b-abstraction`

- **Target:** `targets/domshlak-jair2817-encoding-b-abstraction` (`outcome: disproved`, refutes Theorem 4.2 analogue for encoding `(B)`, answers `(*)` affirmatively with $\Omega(k^2)$ vs. $O(k)$ separation, and refutes `(**)`)
- **Paper:** Carmel Domshlak, Jörg Hoffmann, and Ashish Sabharwal, *"Friends or Foes? On Planning as Satisfiability and Abstract CNF Encodings"*, *JAIR* **36** (2009), pp. 415–469 (`doi:10.1613/jair.2817`, `jair:10632`, `hal:inria-00430781v1`, `Zbl 1188.68270`, `vor_url: https://www.jair.org/index.php/jair/article/view/10632`), §4.1 pp. 444/448/450–451
- **Chain / Independence:** `scout-1` (author) -> `check-1` (Gate 1) -> `watch-2` (Gate 2 `#3379`, excl.) -> `audit-3` (Pass-1 blind Pro `#3491`) -> **`watch-4` (Gate 3, independent)**
- **Window (UTC):** `2026-12-26T00:52:35Z` – `2026-12-26T00:54:54Z`
- **Verdict:** **`PASS` (no prior refutation of Theorem 4.2 analogue for `(B)`, affirmative answer to `(*)`, or refutation of `(**)` found; closed `CrossRef` 4/4 `200` and added `zbMATH Open API` 6/6 queries)**

## 1. VoR, Errata, `CrossRef`, `zbMATH Open API` & Citation Graph (`OpenAlex` skipped — `429` cooldown `~04:40Z`; `DBLP`/`ECCC` skipped)
- **VoR (`https://www.jair.org/index.php/jair/article/view/10632`):** `HTTP 200` (`len=23,325`), `err=[]`.
- **`Crossref` (`HTTP 200` on all 4 DOIs — closes G2 skip; `update-to=None`, `updated-by=None` on all 4):**
  - `10.1613/jair.2817` (2009): `ref_by=2`
  - `10.1016/j.artint.2021.103608` (Bäckström–Jonsson 2022, *AIJ* 302): `ref_by=2`
  - `10.1016/j.artint.2010.04.021` (Katz–Domshlak 2010, *AIJ* 174): `ref_by=11`
  - `10.3233/AIC-2011-0504` (Katz 2011, *AI Comm.*): `ref_by=0`
  - Title search for ICAPS 2006 precursor returned only unrelated `"Friends or Foes"` items; guessed DOI `10.1609/icaps.v16i1.13224` returned `404`.
- **`OpenCitations v2`:** `10.1613/jair.2817` `HTTP 200`, `2` citers (matches G2).
- **`Semantic Scholar`:** ICAPS 2006 precursor search hit `HTTP 429` — stopped `S2` immediately.
- **`zbMATH Open API` (`https://api.zbmath.org/v1/document/_search`, `0` `429`/bot gates):**
  - `domshlak hoffmann sabharwal`: `1` (`Zbl 1188.68270`, `id=5681360`, self).
  - `"Friends or Foes" planning`: `2` (self + CSL 2003 proc. `1019.00011`).
  - `"variable domain abstraction"`: `0` (`404`).
  - `"abstract CNF"`: `3` (self + FroCoS 2023 proc. `1535.68013` + `1540.68237` d-DNNF compiler).
  - `"encoding (B)" resolution planning`: `0` (`404`).
  - `domshlak sabharwal`: `1` (self).
  - `/v1/document/5681360` timed out once (`15s`).

## 2. Local, Mandatory Registries & Web Searches
- **`tools/novelty_grep.py`:** `0` lines across `0/752` files (`0.31s`).
- **`tools/isitsolved_watch.py query`:** `jair.2817` (`{}`), `Friends or Foes` (`{}`), `Domshlak` (`{}`), `variable domain abstraction` (`outclaim=1`: `IIS-C-3380` Booth–Vraciu; `report=8`: Dobbertin + polynomial lemniscates — unrelated).
- **`arXiv` API (`4/4` `200`):** `all:"variable domain abstraction"`, `all:"abstract CNF" AND all:planning`, `all:"Friends or Foes" AND all:planning`, `au:Domshlak AND all:resolution` -> `0 / 0 / 0 / 0`.
- **`HAL`:** `"jair.2817"` (`1` self `inria-00430781`), `"Friends or Foes" planning` (`1` self).
- **`DataCite`:** `"10.1613/jair.2817"` (`1`: `10.4230/lipics.cp.2026.55`, already scanned clean in G2), `"variable domain abstraction"` (`0`).
- **`Zenodo` (quoted):** `"jair.2817"` (`0`), `"variable domain abstraction"` (`0`).
- **`Figshare`:** `"jair.2817"` (`5` noise), `"Friends or Foes" "Planning"` (`0`).
- **`HexagonMath`:** `jair.2817`, `Friends or Foes`, `variable domain abstraction` -> `0 / 0 / 0`.
- **`LeftToSolve` (`?q=`):** `jair.2817` (`18` fuzzy, top = `odd-exponential-energy-transition`, `mo-281744`, `mo-281718`), `Domshlak` (`0`).
- **`GitHub` (`issues`):** `"jair.2817"` (`0`), `"variable domain abstraction"` (`53` fuzzy, top 3 unrelated: `saeid8080s/My-proj#1`, `Podracing#77`, `discopy-next#1224`).
- **`palomar_156.xml`:** `0` hits; **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200` (`52,800` B), `0` hits.
- **`search_web` (`4` queries):** ICAPS 2006 precursor, `10.1016/j.artint.2021.103608` / `10.1016/j.artint.2010.04.021`, `Rintanen`/`Suda`/`Eriksson`/`Katz`/`Helmert`/`Röger` + `Domshlak`/`Hoffmann`/`Sabharwal`, Graphplan `encoding (B)` + `resolution`. Zero prior refutations found.
- **Prior G2 `PDFKit` scans (reused, not re-downloaded):** `8` OA PDFs, `269` pp., `814,035` chars, `832,938` B UTF-8, all clean.

## 3. Disclosed Residuals
- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`); `DBLP` (`202` Anubis PoW) & `ECCC` skipped.
- `S2` hit `HTTP 429` on ICAPS 2006 precursor lookup (stopped immediately); ICAPS 2006 precursor citation graph remains unexpanded in `S2`/`OA` (`CR` title search missed it).
- `zbMATH` `/v1/document/5681360` timed out (`15s`).
- Unscanned `8/16` non-OA `S2` citers from G2 (`Bäckström & Jonsson 2022`, `Katz 2011`, `Helmert & Röger 2010`, `Katz & Domshlak 2010`, `CorpusId:114173770`, `171286266`, MAIA reports).
- Broad `LTS`/`GH` tails; MathSciNet, Google Scholar not queried.
