# Gate 3 Novelty Audit — `targets/seamone-dmtcs635-seq-irreg-conj3`

- **Checked UTC:** `2026-12-25T13:12Z` – `2026-12-25T13:15Z`
- **Checker:** `watch-4` (strictly independent of `scout-2`, `check-1`, `watch-1` [G2], `scout-4`, and `audit-5` [Pass 1–2]; `watch-1` excluded)
- **Verdict:** **`PASS`** — `0` prior disproofs of Seamone & Stevens (2013) Conjecture 3 ($\mathrm{s}^e_\sigma(G) = M_G$) or Conjecture 4 ($\mathrm{ls}^e_\sigma(G) = M_G$) found across all `12/12` OpenAlex citers (incl. `5` newly `PDFKit`-scanned OA PDFs from 2017–2026), mandatory registries, GitHub, and web searches.

---

## 1. Gate 2 Residual Closure

- **OpenAlex (`HTTP 200`, skipped at G2 due to `$0` budget):**
  - `DOI:10.46298/dmtcs.635` -> **`W2963014173`** (`cbc=12`, `oa_status: diamond`).
  - `filter=cites:W2963014173` returned **`12/12`** records (`meta=12`, tripling G2's `OCv2 4/4`!), surfacing **two critical 2025–2026 sequence-variant papers** and three additional OA PDFs — all `5` downloaded and `PDFKit`-scanned in full below.
  - Topic search `"sequence irregularity strength"`: returned `HTTP 429` (stopped cleanly without retry).
- **Semantic Scholar:** `DOI:10.46298/dmtcs.635` returned `404`; `ARXIV:1211.0463` returned `HTTP 429` (stopped cleanly without retry).
- **OpenCitations v2 (`HTTP 200`):** unchanged from G2 (`10.46298/dmtcs.635`: `4` records; `10.48550/arxiv.1211.0463`: `0`).
- **Crossref:** `HTTP 429` (stopped cleanly without retry).
- **`arXiv API` (`HTTP 200`):** `id_list=1211.0463` still **`1211.0463v1`** (`2012-11-02T14:55:40Z`, no `v2`); `all:"1211.0463"` (`0`); `seq_irreg` (`4`, only self relevant); `au:Seamone` (`3`, all scanned at G2 incl. survey `1211.5122v1`).

## 2. `PDFKit` Full-Text Scans of Newly Surfaced OA Citers (`5` PDFs, `171` pp., `335,626` chars)

| File | Year / Work | Pages | Chars | Result |
| --- | --- | ---: | ---: | --- |
| `arxiv_2609_11832.pdf` | 2026, Gorzkowska & Kwaśny, *Distinguishing adjacent vertices by ordering edges* (`W7212224416`) | 8 | 17,697 | **Clean** — fixes proper edge coloring and chooses order (reverse problem, adjacent vertices only) |
| `arxiv_2406_03612_hypercubes.pdf` | 2024/2025, Flaszczyńska, Gorzkowska & Woźniak, *AMC* **495**:129312 (`W4406749253`) | 11 | 18,495 | **Clean** — hypercubes $H_n$ under the *natural dimensional edge ordering* ($H_2 = C_4$ uses a *good* ordering where 2 colors suffice, Thm. 1; Prop. 2 requires *proper* edge colorings); never tests the adversarial ordering of $C_4$ |
| `zenodo_24614879_seqord.pdf` | 2026, *Sequential Orderability Conjecture for Proper Edge Colourings* (`W7240545915`) | 5 | 16,308 | **Clean** — reverse problem for proper edge colorings |
| `arxiv_1804_10470_hyper.pdf` | 2018, *Intersecting edge distinguishing colorings of hypergraphs* (`W2798623797`) | 33 | 94,191 | **Clean** — cites `[54]` for neighbor-distinguishing 2-list edge-order existence only |
| `uwo_2017_thesis.pdf` | 2017, UWO PhD thesis (`W2753228089`) | 114 | 188,935 | **Clean** — `Conjecture 3`/`4` hits are unrelated ($\chi'_{\mathrm{reg-irr}}(G) \le 2$ and Ahadi et al.'s 3-subgraph partition conjecture) |

*(Combined with G2's full-text scan of Seamone's 30-page survey `arXiv:1211.5122v1`, all accessible sequence-variant follow-ups are cleared cleanly.)*

## 3. Mandatory Registries, Local Grep, GitHub, and Web Searches

- **`tools/novelty_grep.py`:** `2` lines across `2/694` files (`anthropics/crypto-notes` List 1-2-3 Conjecture, unrelated).
- **`tools/isitsolved_watch.py query`:** `1211.0463` `{}`, `dmtcs.635` `{}`, `Seamone` (unrelated `IIS-C-*` claims), `irregularity strength` (4 unrelated Letac reports), `sequentially` (unrelated `IIS-O`/`IIS-C`).
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`):** `total=534`, **`0` hits**.
- **`lefttosolve.com/api/problems` (`HTTP 200`):** `1211.0463` (`36` fuzzy), `Seamone` (`1`: Bondy SCDC, unrelated), `sequence irregularity` (`2,184` fuzzy), `irregularity strength` (`377` fuzzy) — top items checked unrelated.
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `0` hits across all 4 queries.
- **`Palomar` (`palomar_145.xml`):** `0` hits.
- **`GitHub REST Search` (`HTTP 200`):** `repos 1211.0463`: `0`; `repos "sequence irregularity"`: `0`; `issues 1211.0463`: `0`; `issues "sequence irregularity" OR Seamone`: `94` (inspected `formal-conjectures#11306` = Bondy SCDC, `guny524/seamone` = empty/no desc).
- **`Zenodo` / `Figshare` / `HAL` / `DataCite` (`HTTP 200`, except `DC 1211.0463` timed out):**
  - `1211.0463`: `ZN 0`, `FS 5` noise, `HAL 1` noise, `DC` timeout.
  - `"sequence irregularity strength"`: `ZN 0`, `FS 5` noise, `HAL 0`, `DC 67` top 5 noise.
  - `"Sequence variations of the 1-2-3"`: `ZN 0`, `FS 5` noise, `HAL 1` (self: `hal-00990603`), `DC 2,363` top 5 noise.
- **`search_web` (`4` queries):** `"Sequence variations of the 1-2-3 Conjecture and irregularity strength" OR "general sequence irregularity strength"`, `"Seamone" "Stevens" "irregularity strength" (C4 OR bowtie OR "Conjecture 3" OR "Conjecture 4" OR counterexample)`, `"sequence irregularity strength" "edge ordering" "nice graph"`, `"Derived Colourings of Graphs" "Seamone" site:carleton.ca` -> `0` prior disproofs found.

## 4. Disclosed Residuals

- **Closed / unreadable OpenAlex citers (`7/12`):** `springer_skowronek` (`10.1007/s10878-015-9966-7`, `HTTP 503`), `DAM 2020/2021` (`10.1016/j.dam.2020.07.003`), `DAM 2016` (`10.1016/j.dam.2016.10.028`), `TCS 2017` (`10.1016/j.tcs.2017.01.028`), `IPL 2016` (`10.1016/j.ipl.2016.06.010`), and two `hal.science` Anubis-gated items (`hal-00789172v2` Bensmail 2013; `tel-01933500` 2018 PhD thesis — not bypassed). All 7 titles address distinct problems (multiplicative 2-weightings, semi-proper orientations, closed distinguishing colorings, irregular chromatic index, weakly semiregular partitioning, zero-sum edge-coloring, vertex deletion games).
- **Unread thesis:** Ben Seamone, *Derived Colourings of Graphs*, PhD thesis, Carleton University (2012) — no public PDF URL surfaced.
- **API limits / fuzzy tails:** `OA` topic `429`, `S2 DOI 404` / `S2 ARXIV 429`, `CR 429` (stopped cleanly without retry), `DC 1211.0463` timeout, `DBLP`/`ECCC` PoW, unauthenticated GH code search, `GH` issues (`94`) & `LTS`/`DC` fuzzy tails.
