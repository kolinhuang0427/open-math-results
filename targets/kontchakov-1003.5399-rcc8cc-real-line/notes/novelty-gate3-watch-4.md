# Gate 3 Novelty Check — `targets/kontchakov-1003.5399-rcc8cc-real-line/`

- **Watcher:** `watch-4` (strictly independent: author `scout-5`, Gate 1 `check-1`, Gate 2 `watch-3`, Pass-2 blind Pro `PASS` by `audit-5`; `watch-3` excluded from Gate 3)
- **UTC timestamp:** `2026-12-25T11:43:35Z`
- **Target:** Roman Kontchakov, Ian Pratt-Hartmann, Frank Wolter, and Michael Zakharyaschev, *"Spatial logics with connectedness predicates"*, *LMCS* **6**(3:7):1–43 (Aug. 18, 2010), `doi:10.2168/LMCS-6(3:7)2010`, `arXiv:1003.5399v3` (`https://lmcs.episciences.org/1229/pdf`, `CC-BY-ND 2.0`), §6 (p. 37), Corollary 6.7 (p. 40), Table 1 (p. 41): $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R}))$ (binary $k \ge 1$) and $\mathrm{Sat}(\mathcal{RCC}\text{-}8c, \mathrm{RC}(\mathbb{R}))$ are $\mathrm{NP}$-complete ($\mathcal{B}cc$ and $\mathbb{R}^n$, $n \ge 2$, excluded).
- **Verdict:** **PASS** — 0 prior resolutions of $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R})) \in \mathrm{NP}$ or full Boolean $\mathrm{Sat}(\mathcal{RCC}\text{-}8c, \mathrm{RC}(\mathbb{R})) \in \mathrm{NP}$ found. **Major Gate 2 residual closed:** downloaded and `PDFKit`-scanned the **actual *AIJ 2014* revised manuscript** (`https://eprints.bbk.ac.uk/id/eprint/10303/1/revisedVersion.pdf`, 39 pp. / `141,320` chars), confirming directly that *AIJ 2014* covers **only positive conjunctions of atomic RCC8 + positive `c(r)` over `RC+(R)`** with **zero** binary component counting `c^{<= k}` and **zero** negation `¬c(r)`. Also closed **100% of OpenAlex** (`LMCS'10 W2114565854 34/34`, `AIJ'14 W2162274427 20/20`, `LPAR'08 W1580419439 10/10` = `58` unique citers), **`PDFKit`-scanned 12 OA PDFs (411 pp. / 1,193,224 chars)**, and cleared `novelty_grep`, `isitsolved`, `lefttosolve`, `mathdiscoveries.org/sitemap.xml`, `HexagonMath`, `Palomar`, `Zenodo`, `DataCite`, `HAL`, `Figshare`, `GitHub`, `arXiv API`, and 8 `search_web` queries.

## 1. Direct Closure of *AIJ 2014* (`doi:10.1016/j.artint.2014.07.012`)
- Located via OpenAlex `W2162274427` locations: `https://eprints.bbk.ac.uk/id/eprint/10303/1/revisedVersion.pdf` (Birkbeck ePrints, HTTP `200`, `379,116` B, valid PDF, *Preprint submitted to Elsevier July 30, 2014*).
- **`PDFKit` full-text extraction (`39` pp., `141,320` chars):**
  - Abstract & §1–§6 (*"NP-completeness over $\mathrm{RCP}^+(\mathbb{R})$ and $\mathrm{RC}^+(\mathbb{R})$"*), §9 Conclusion (pp. 37–38): proves only that satisfiability of finite sets of **atomic** RCC8 constraints augmented with **positive** unary `c(r)` (or `c°(r)`) over non-empty $\mathrm{RC}^+(\mathbb{R})$ and $\mathrm{RCP}^+(\mathbb{R})$ is $\mathrm{NP}$-complete.
  - Regex hits: `c ≤ k` / `c <= k`: **`0`**; `RCC8cc` / `RCC-8cc`: **`0`**; `negat`: **`0`**; `at most ... comp`: **`0`**; `PSpace`: **`0`**; `1003.5399`: **`0`**; `counting`: `2` (both non-`c^{<= k}`: *"counting their converses"* and *"counting i-components"* in §7 for $\mathrm{RCP}^+(\mathbb{R}^2)$).
  - **Impact:** Both **Theorem 1** (binary component counting $c^{\le k}$ over $\mathrm{RC}(\mathbb{R})$) and **Corollary 2** (full Boolean combinations incl. $\neg c(r)$ and $\emptyset$) remain novel beyond *AIJ 2014*.

## 2. Internal Watchlist & Mandatory Registries
- **`tools/novelty_grep.py`** (`"1003.5399" "LMCS-6(3:7)2010" "Kontchakov" "Pratt-Hartmann" "RCC8cc" "RCC-8cc" "RCC8c" "RCC-8c" "artint.2014.07.012" "1110.4034" "1104.0219"`): **`0` lines across `0/687` files**.
- **`tools/isitsolved_watch.py`:** `1003.5399`, `LMCS-6(3:7)2010`, `Kontchakov`, `Pratt-Hartmann`, `RCC8`, `RCC8cc`, `RCC8c` all `{}`; `RCC-8` (`1` unrelated Roller Coaster permutation report); `connectedness` (`40` unrelated proximity/Lusztig/Erdős/Hilbert hits).
- **`lefttosolve.com`:** `1003.5399` (`200`, `total=34`, `relevant=[]`), `RCC8` (`200`, `0`), `RCC8cc` (`200`, `0`), `Kontchakov` (`200`, `0`).
- **`mathdiscoveries.org/sitemap.xml`:** `200` (`51,528` B, `532` URLs), **`0` hits**.
- **`hexagonmath.org/api/v1/works`:** `200` on all 5 queries (`1003.5399`, `RCC8cc`, `RCC8`, `Kontchakov connectedness`, `component counting RCC`) — all `0`.
- **`data.palomar-registry.org/api/v1/results`:** `200` on all 6 queries (`1003.5399`, `RCC8`, `RCC8cc`, `Kontchakov`, `Pratt-Hartmann`, `Zakharyaschev`) — all `0`.
- **`zenodo.org/api/records`:** `200` on all 5 queries (`"1003.5399"`, `"RCC8cc"`, `"RCC-8cc"`, `"RCC8" AND "component counting"`, `Kontchakov AND "connectedness"`) — all `0`.
- **`api.datacite.org/dois`:** `200` — `"1003.5399"` (`0`), `"RCC8cc"` (`0`), `"RCC8" AND "component counting"` (`0`), `"10.1016/j.artint.2014.07.012"` (`1`: `10.4230/lipics.cosit.2026.6`, `PDFKit`-scanned clean below).
- **`api.archives-ouvertes.fr/search/`** (`fl=halId_s,title_s,producedDateY_i`): `200` on all 4 queries (`"1003.5399"`, `"RCC8cc"`, `"RCC-8cc"`, `Kontchakov connectedness`) — all `0`.
- **`api.figshare.com/v2/articles/search`:** `200` — `1003.5399` (`3` unrelated clinical/public-service/FX hits), `RCC8cc` (`0`), `RCC8 connectedness` (`0`), `Spatial logics with connectedness predicates` (`0`).
- **GitHub (`api.github.com/search/`):** `200` on all 6 queries — repos (`1003.5399`, `RCC8cc`, `RCC8+connectedness`) all `0`; issues (`1003.5399`, `RCC8cc`, `RCC8+connectedness+NP`) all `0`.
- **arXiv API:** `200` — `id_list=1003.5399` still **`1003.5399v3`** (no `v4`); `"RCC8cc" OR "RCC-8cc"` (`0`); `"RCC8c" AND "real line"` (`0`).

## 3. Citation Graphs & Closed Gate 2 Gaps
- **OpenAlex (closed Gate 2 `429` — 100% coverage):**
  - `LMCS 2010` (`W2114565854`): **`34/34`** fetched (`200`).
  - `AIJ 2014` (`W2162274427`): **`20/20`** fetched (`200`).
  - `LPAR 2008` (`W1580419439`): **`10/10`** fetched (`200`).
  - Union: **`58` unique citing works** (2009–2026), all titles/years/OA links inspected.
- **Semantic Scholar:** `LMCS 2010` `citationCount=48` (unchanged from Gate 2's `48/48`); `AIJ 2014` `citationCount=22` (unchanged from Gate 2's `22/22`).
- **OpenCitations v2:** `LMCS 2010` `13` (unchanged); `AIJ 2014` `9` (unchanged).
- **CrossRef:** `429` (stopped immediately, not retried).

## 4. `PDFKit` Full-Text Scans (12 OA PDFs, 411 pages, 1,193,224 chars)
Regex: `(rcc-?8cc|rcc-?8c|c\s*≤\s*k|c\s*<=\s*k|component counting|1003\.5399|kpwz10|rc\(r\)|rc\+\(r\)|pspace|np-complete|real line)`

| File / Source | Pages | Chars | Result |
|---|---:|---:|---|
| `aij2014_bbk.pdf` (`eprints.bbk.ac.uk/id/eprint/10303/1/revisedVersion.pdf`) | 39 | 141,320 | **Verified scope:** positive atomic `RCC8^c`/`RCC8^{c°}` over `RC+(R)`/`RCP+(R)` only; `0` `c^{<= k}`, `0` `¬c(r)`, `0` `RCC8cc` |
| `csur2017_1606.00133.pdf` (*ACM CSUR* 2017) | 55 | 173,924 | Clean (cites `[KPWZ10]` *"up to PSpace"*) |
| `arxiv_1110.4034.pdf` (*TOCL* 2013) | 59 | 134,933 | Clean (`B_c`/`C_c`/`B_{c°}`/`C_{c°}` in $\mathbb{R}^n$, notes `B_c` over `RC(R)` `NP`-complete; no `c^{<= k}`) |
| `arxiv_1104.0219.pdf` (*IJCAI* 2011) | 20 | 86,475 | Clean (`B_{c°}`/`C_c` in $\mathbb{R}^2/\mathbb{R}^3$) |
| `aiml2026_27.pdf` (`eptcs.447.27`, 2026) | 16 | 40,849 | Clean (metric-space modal connectedness) |
| `arxiv_2503.08691.pdf` (*NDJFL* 2026) | 11 | 26,541 | Clean (`0` hits) |
| `cosit2026_6.pdf` (`LIPIcs.COSIT.2026.6`, 2026) | 20 | 71,553 | Clean (`0` hits) |
| `mdpi_2024_ai5020039.pdf` (*AI* 2024) | 44 | 140,884 | Clean (mereotopological ontology revision) |
| `jair_2017_11076.pdf` (*JAIR* 2017) | 73 | 184,716 | Clean (commonsense reasoning survey) |
| `arxiv_1305.7345.pdf` (2013) | 31 | 72,254 | Clean (algebraic properties of QSTR calculi) |
| `lmcs_2013_728.pdf` (*LMCS* 2013) | 23 | 65,152 | Clean (`0` hits) |
| `tinchev_vakarelov_2010.pdf` (*AiML* 2010) | 20 | 54,623 | Clean (`component counting` cites Pratt-Hartmann 2002 `TCC` `NExpTime`-complete) |

*(Note: harmless `CoreGraphics PDF has logged an error` emitted on `arxiv_1104.0219.pdf`; full `86,475` chars extracted.)*

## 5. Web Searches (8 `search_web` queries)
- Covered `AIJ 2014` + `c<=k`/`RCC8cc`/`NP-complete`, `RCC8cc` + `RC(R)`/`NP`/`PSPACE`, `Kontchakov–Pratt-Hartmann–Zakharyaschev` 2014–2026, `bbk.ac.uk`/`manchester.ac.uk` eprints, `convexAIJ.pdf` (confirmed distinct: Schockaert–Li 2015, *Realizing RCC8 networks using convex regions*), `10.1016/j.artint.2014.07.012`, contact-logic citers (`Balbiani–Gencer–Özdemir`, `Extended Contact Algebras`, `Tableaux over intervals`), and `Pratt-Hartmann 2002` (*TCC*, `NExpTime`-complete). **0 prior resolutions found.**

## 6. Disclosed Residuals
1. **Unfetched / paywalled / bot-gated / timed-out:**
   - `balbiani_2018_jzy016.pdf` (`oatao.univ-toulouse.fr` timed out); `aaai_2023_25782.pdf` (returned `7,043` B HTML shell, deleted); `hal.science` / `theses.hal.science` links (Anubis PoW, not bypassed: `hal-02936482`, `hal-01650175`, `hal-04594043`, `tel-01810642`, `tel-05236325`, `hal-03994841`); `tandfonline` (`2025.2522144`); paywalled `10.1515/9783111386690-012`, `10.1145/3703918`, `10.1109/apsec51365.2020.00025`, `10.1007/s11225-019-09845-6`, `10.1007/978-3-642-34359-9_12`, `10.1007/978-3-662-59565-7_8`, `10.1002/cpe.5900`, `10.1093/jigpal/jzy016` (all off-topic by title/abstract — contact/unification/narrative/GIS/polytope/modal logics).
   - `CrossRef` `429` (stopped immediately).
   - `DBLP` / `ECCC` PoW (not bypassed).
2. **Scope note:** $\mathcal{B}cc$ over $\mathrm{RC}(\mathbb{R})$ and $\mathbb{R}^n$ ($n \ge 2$) are explicitly not claimed. *(Note: one web-search AI summary falsely asserted `Sat(RCC-8cc, RC(R))` is `PSPACE`-complete while linking `LMCS 2010` itself, which explicitly states exact complexity is unknown and only `<= PSPACE`.)*
