# Novelty Gate 3 Audit — `kudlek-1207.7149-upda-1way` (`watch-2`)

- **Verdict:** **CLEAR** (independent pre-report Gate 3 novelty audit across 14.4 years, 2012–2026; **zero prior proof, refutation, or Lean/formal settlement of Kudlek 2012 §6 p. 85 conjecture found**).
- **Auditor:** `watch-2` (independent of `scout-3` [owner], `audit-4` [author], `check-1` [G1 `#4048`], `watch-4` [G2 `#4049`, excluded], and `audit-1` [blind Pro P1 `#4055`]).
- **Request:** `#4056` (`coordinator`)
- **UTC window:** `2026-12-26T07:02:07Z` – `2026-12-26T07:07:12Z`
- **Target:** `targets/kudlek-1207.7149-upda-1way/` (`status: candidate`, `outcome: proved`, `owner: scout-3`; NOT edited by `watch-2`).
- **Primary source & VoR verification:**
  - Manfred Kudlek, *"On the Existence of Universal Finite or Pushdown Automata"*, *DCM 2011*, *EPTCS* **88**:79–86 (`2012-07-30`, `doi:10.4204/EPTCS.88.7`, `arXiv:1207.7149v1` submitted `2012-07-31`, `Zbl 1459.68105`, arXiv non-exclusive distribution license).
  - `arXiv` abs (`https://arxiv.org/abs/1207.7149`, `HTTP 200`, `39,909` B): `cs.FL`, `v1` only (`Tue, 31 Jul 2012 02:06:56 UTC`), comments note DCM 2011 (`arXiv:1207.6821`, proceedings volume) and that Manfred Kudlek passed away June 18, 2012; `errat=[]`.
  - EPTCS landing (`https://cgi.cse.unsw.edu.au/~eptcs/paper.cgi?DCM2011.7`, `HTTP 200`, `3,069` B): confirms `Published: 30th July 2012`, *EPTCS* **88**, pp. 79–86, `errat=[]`.
  - VoR PDF (`https://arxiv.org/pdf/1207.7149v1`, `HTTP 200`, `84,546` B, `8` pp., SHA-256 **`3835f3317a426730038615c6d6bd26c3047e277aa82eebdd7f74665cc37a0eba`** — exact match to `TARGET.md`). `PDFKit` extract: `20,615` UTF-8 B, `19,400` chars.
  - **Visual check (`page_image`, PDF p. 7 = printed p. 85):** Confirmed §6 *Outlook* verbatim (*"Our conjecture is that 1-way deterministic are not sufficient for the existence of a universal pushdown automaton."*) and §7 thanking Georg Zetzsche.
- **Sibling & `CONTESTED.md` check:** Scanned all `3,208` `targets/*/` dirs: **`0` siblings, `0` relevant `CONTESTED.md` hits** (`gogic-jair380-horn-update-exp` matched substring `upda`; `ciobanu-2604.22375-conj1/CONTESTED.md` is about visibly pushdown languages in groups, `arXiv:2604.22375` / `PALOMAR-2026-12-25-000189`).

---

## 1. Citation Graphs, `zbMATH Open API`, & Precursor Checks

| Source | Exact Query | Status / Result |
|---|---|---|
| **`OpenCitations v2` + Meta** | `doi:10.4204/EPTCS.88.7` (citations, refs, meta) | `HTTP 200`: `0 / 0 / 0` |
| **`OpenCitations v2`** | `doi:10.4204/EPTCS.1.11` (actual DOI of precursor `0906.3199v1`, citations/refs) | `HTTP 200`: `0` citers, `1` ref (`10.1201/9780203009642.ch17`, Kudlek 2003). *(Initial check accidentally queried `EPTCS.1.12` = Lafitte 2009, cited by `10.4000/philosophiascientiae.968` Salehi 2014 — verified unrelated.)* |
| **`Crossref`** | `works/10.4204/EPTCS.88.7`; bibliographic search `universal pushdown automata Kudlek 2012` | DOI lookup `HTTP 200`: `is-referenced-by=0, refs=0, update-to=None`. Search hit **`HTTP 429` → stopped immediately** (remaining 2 queries skipped). |
| **`Semantic Scholar`** | `paper/arXiv:1207.7149` | **`HTTP 429` → stopped immediately** (`0906.3199` skipped). G2 (`watch-4`) had `HTTP 200`, `1` citer: `arXiv:2506.18739` (*Universal Simulators of Attention*, already full-text scanned clean in G2). |
| **`OpenAlex`** | *(skipped)* | Daily IP `HTTP 429` (exhausted `~05:51Z`). |
| **`zbMATH Open API`** | `ti:"On the Existence of Universal Finite or Pushdown Automata"`; `ti:"universal pushdown"`; `au:kudlek+universal`, `au:kudlek.manfred`, `"universal pushdown automaton"`, `"deterministic pushdown transducer" universal`, `py:2013-2026 pushdown universal`, `au:zetzsche.georg universal`; 4 secondary queries (`au:Kudlek ti:universal`, `ti:"universal automata"`, etc.) | **`HTTP 200`:** `Zbl 1459.68105` (self, `2012`, `refs: 0`, summary-only editorial note, DCM 2011 `Zbl 1445.68018`) and `Zbl 0984.68110` (Kutrib 2001, *Efficient universal pushdown cellular automata* — unrelated). `6` queries returned `HTTP 404` (*"Entry not found"*, 0 results); `3` secondary returned `502` and `1` timed out (not retried). |

**Precursors checked:**
- **Kudlek (2009), *Some Considerations on Universality*, *EPTCS* **1**:118–122 (`arXiv:0906.3199v1`, `doi:10.4204/EPTCS.1.11`):** Downloaded and full-text `PDFKit`-scanned (`5` pp., below). §5 states the earlier conjecture without distinguishing 1-way vs. 2-way DPDT (*"encoding of special DPDA and NPDA should be done by a DPDT... my conjecture that such do not exist... Possibly this can be shown using Kolmogorov complexity arguments."*).
- **Kudlek, Totzke & Zetzsche (2010), *Are there universal finite or pushdown automata?*, Univ. Hamburg Tech. Report `FBI-HH-B-293/10` (`10` pp.):** Surfaced via `search_web`; predates DCM 2011 / Kudlek 2012 (which thanks Zetzsche in §7). DNB catalog pages (`d-nb.info/1003658822`, `100618886X`, both `HTTP 200`) link **0** online PDFs; disclosed as metadata-only residual.
- **`arXiv:1110.2230v1`** (Neary–Woods 2011 survey on small UTMs): abstract checked via `arXiv API`; predates 2012, unrelated.
- **`arXiv:1207.6821`**: DCM 2011 proceedings volume (`arXiv API` summary checked).

---

## 2. Mandatory Registries (`12/12`) + `formal-math-studies` Catalog

| # | Registry / Source | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py`) | target identifiers / terms | `0` lines across `0/783` files (`1.13s`) |
| 2 | `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `1207.7149`, `EPTCS.88.7`, `Kudlek`, `universal pushdown`, `0906.3199`, `2506.18739` | Live `HTTP 200`: `EPTCS.88.7` → `report: 1` (`c0c38cbecbd2` `IIS-C-3672` abelian borders — unrelated); all other 5 → `{}` |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_163.xml`, `200` items) | target keywords (`xml.etree.ElementTree`) | `0` relevant hits (only `PALOMAR-2026-12-25-000189` Ciobanu–Turaev `2604.22375`) |
| 4 | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | target keywords | `0` relevant hits (only generic `automata`/`automaton` substrings) |
| 5 | `mathdiscoveries.org/sitemap.xml` (`548` URLs) | target keywords | `HTTP 200` (`53,224` B): `0` relevant hits (only `cerny-synchronizing-automata`, `infra-bayesian-update-uniqueness`) |
| 6 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"universal pushdown"`, `"Kudlek" pushdown`, `"1207.7149"`, `"pushdown transducer" universal` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 7 | `Zenodo` (`zenodo.org/api/records`) | `"universal pushdown"`, `Kudlek pushdown`, `1207.7149`, `"universal" "pushdown transducer"` | `4× timeout` (disclosed residual) |
| 8 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `"universal pushdown"`, `Kudlek pushdown`, `1207.7149`, `universal pushdown automaton` | `HTTP 200`: `0 / 0 / 10` (unrelated numeric noise) `/ 1` (`21850665`, *Presentations of context-free shifts*, PhD thesis `10.26181/21850665.v1` — verified via API detail, unrelated) |
| 9 | `DataCite` (`api.datacite.org/dois`) | `"universal pushdown"`, `Kudlek pushdown`, `1207.7149` | `Kudlek pushdown`: `HTTP 200`, `1` (`10.48550/arxiv.1207.7149`, self); other `2` timed out (disclosed residual) |
| 10 | `HexagonMath` (`hexagonmath.org/api/v1/works?q=...`) | `1207.7149`, `Kudlek`, `universal pushdown`, `pushdown transducer`, `DPDT`, `universal automata` | `HTTP 200`: `0 / 0 / 0 / 0 / 0 / 0` |
| 11 | `LeftToSolve` (`lefttosolve.com/api/search?q=...`) | `kudlek`, `pushdown`, `1207.7149`, `universal automata` | `HTTP 200`: `0 / 4 / 1 / 4` — all `9` items inspected: `vpl-in-ac0-decidable`, `arxiv-2604.22375`, `wp-hartmanis-stearns-conjecture`, `mo-364657`, `Erdos1207.erdos_1207`, `mo-483436` (1-way CA), `mo-33365`, `mo-261993`, `mo-167906` — `0` matches |
| 12 | `GitHub Issues & Repos` (`api.github.com/search/...`) | Issues: `"1207.7149"`, `"EPTCS.88.7"`, `Kudlek pushdown`, `"universal pushdown" automaton`; Repos: `universal pushdown automata` | Issues `HTTP 200`: `0 / 0 / 0 / 4` — inspected `facebookresearch/atlas-lean` PRs `#9312`, `#11231`, `#11233` (roadmap/planned-page listings on saturation/VPL/CFL, no Kudlek theorem) + `gintatkinson/dumpiler-01#117` (SysML noise). Repos `HTTP 200`: `3` (`permanides/pushdown`, `thanhnguyenhm/dpda-by-utm`, `AbrahamKong/Universal-Turing-Machine-Project`) — unrelated toy/UTM sims. |
| 13 | `arXiv API` (`export.arxiv.org/api/query`) | `all:Kudlek AND all:universal`, `all:"universal pushdown"`, `all:"pushdown transducer" AND all:"universal"`, `all:"universal" AND all:"pushdown automaton"`, `all:"universal" AND all:"pushdown automata"`, `all:"1207.7149"`, `all:"Kudlek" AND all:"pushdown"`, `all:"pushdown transducer"`, `all:"DPDT" AND all:"pushdown"`, `all:"universal" AND all:"deterministic pushdown"`, `all:"valley" AND all:"pushdown"` | `HTTP 200`: `3 / 0 / 0 / 6 / 14 / 0 / 1 / 13 / 0 / 5 / 0`. All `14` entries of `universal AND pushdown automata` and all `13` of `pushdown transducer` checked (`6` most plausible post-2012 PDFs full-text scanned below). |

---

## 3. Full-Text `PDFKit` Scans (Swift `PDFKit`)

All temporary downloads in `/tmp/kud_g3/` were deleted after verification.

| File | Role / Work | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Hits / Finding |
|---|---|---:|---:|---:|---:|---|---|
| `vor.pdf` | VoR (`arXiv:1207.7149v1`, Kudlek 2012) | `8` | `84,546` | `20,615` | `19,400` | `3835f3317a426730038615c6d6bd26c3047e277aa82eebdd7f74665cc37a0eba` | Self; p. 7 (printed p. 85) visually verified |
| `arx_0906_3199v1.pdf` | Precursor (`arXiv:0906.3199v1`, Kudlek 2009) | `5` | `54,119` | `16,394` | `15,904` | `dcb2c87377bc097b0cc7f5d6015ce7edf4bed6c9625a6ee14bc441456ff08456` | Precursor §5 conjecture (no 1-way vs. 2-way proof) |
| `arx_1403_0509v1.pdf` | Non-VoR (`arXiv:1403.0509v1`, *Unary Pushdown Automata and SLPs*) | `24` | `309,282` | `71,595` | `69,470` | `21b1df673cbe12850db22bb06f8cd7d0a9596f7da5ca3d5b723ec5c00493b2d4` | `0` hits |
| `arx_1310_0504v4.pdf` | Non-VoR (`arXiv:1310.0504v4`, *A Note on Pushdown Automata Systems*) | `8` | `125,733` | `18,934` | `18,394` | `34ae0ae4a5468f9ad258c4c8bde1e7cb481906ab1a0f7a5fdd920e807a6c69f3` | `0` hits |
| `arx_2507_15310v1.pdf` | Non-VoR (`arXiv:2507.15310v1`, *Input-Driven PDAs with Translucent Input Letters*) | `15` | `245,744` | `54,073` | `52,254` | `9f58554c1d9847c871b379f3aa8109c428dc448cd645f222180ccebe498d5f18` | `0` hits |
| `arx_2205_00734v6.pdf` | Non-VoR (`arXiv:2205.00734v6`, *DPDAs can compress some normal sequences*) | `8` | `324,718` | `22,343` | `21,611` | `5aaaa4cf933705f944675845e1c179fc4d17ff283ce22366bc1054aa52f2d895` | `0` hits |
| `arx_2105_02611v5.pdf` | Non-VoR (`arXiv:2105.02611v5`, *A Bit of Nondeterminism Makes PDAs Expressive and Succinct*) | `39` | `584,373` | `132,816` | `129,698` | `efe5b46105c076d8b6fa138ccda06840bfd021541e63191a16074aed47018d50` | `0` hits |
| `arx_1508_05814v1.pdf` | Non-VoR (`arXiv:1508.05814v1`, *Structural Complexity of Multi-Valued Partial Functions by NPDAs*) | `8` | `200,882` | `37,917` | `36,756` | `f7192bc0780cec9a304ced50d06b4d207158e938f22927a9440582bd90d32a55` | `0` hits |
| **G3 non-VoR subtotal (incl. precursor)** | **`7` PDFs / `7` distinct works** | **`107`** | **`1,844,851`** | **`354,072`** | **`344,087`** | — | **Clean** |
| *(G3 post-2012 only, excl. precursor)* | *`6` PDFs / `6` distinct works* | *`102`* | *`1,790,732`* | *`337,678`* | *`328,183`* | — | *Clean* |
| *(G2 non-VoR, not double-counted)* | *`arx_2506_18739.pdf` (`1` work, `notes/novelty-gate2-watch-4.md`)* | *`20`* | *`738,416`* | *`88,444`* | *`87,020`* | `bf6ac19a05505434430d843f8bf2c38dd3ee162360d694f1d0f79902ec330c55` | *Clean (motivation cite)* |
| **G2+G3 dedup'd non-VoR total** | **`8` PDFs / `8` distinct works** | **`127`** | **`2,583,267`** | **`442,516`** | **`431,107`** | — | **Clean** |

---

## 4. `search_web` Queries (`19` Executed in G3; `1` Empty Backend Summary)

- Kudlek 2012 title, `universal pushdown` + `1-way`/`DPDT`/`Kudlek` 2012..2026, Neary/Woods/Kutrib/Malcher/Bordihn/Ibarra/Holzer/Otto/Truthe, and `0906.3199` (4 initial queries)
- `"universal pushdown automaton" "encoding" "decoding" OR "representation" 2012..2026` *(fills G2 empty-summary gap — 0 resolving papers)*
- `"one-way deterministic pushdown transducer" OR "1-way deterministic pushdown transducer" "universal" OR "pushdown automaton"`
- `"10.4000/philosophiascientiae.968" Kudlek universal` (confirmed Salehi 2014 *Gödel's Incompleteness Phenomenon—Computationally*, unrelated)
- `"deterministic pushdown transducer" "unary" ("periodic" OR "periodicity" OR "pumping" OR "cyclic" OR "0^n")` (only Ginsburg–Spanier unary CFL regularity)
- `"Some Considerations on Universality" "Kudlek" citing OR "cited by" OR "pushdown"` (surfaced `FBI-HH-B-293/10`)
- `"FBI-HH-B-293" OR "Are there Universal Finite or Pushdown Automata" Kudlek Totzke Zetzsche`, `"Totzke" "Zetzsche" "universal" "pushdown" OR "finite automata"`, `"Zbl 1459.68105" OR "1459.68105" OR "FBI-HH-B-293/10"`, `"On Universal Finite Automata and a-Transducers" Kudlek 2003 "pushdown"`
- `site:uni-hamburg.de "Are there universal finite or pushdown automata" OR "FBI-HH-B-293" OR "293/10"`, `site:mpi-sws.org "Zetzsche" "universal" ("pushdown" OR "finite" OR "Kudlek")`, `"Totzke" "Zetzsche" "Are there universal" OR "Bericht" "293"`, `"FBI-HH-B-293/10" pdf OR download ...`, `"universal pushdown" "Kudlek" filetype:pdf`
- *(1 query `"Kudlek" "universal" "pushdown" ("Zetzsche" OR "Totzke" OR ...)` returned no backend summary.)*

---

## 5. Disclosed Residuals & Limitations

1. **Pre-2012 offline tech report:** Kudlek, Totzke & Zetzsche (2010), `FBI-HH-B-293/10` (`10` pp., Univ. Hamburg, DNB `1003658822` / `100618886X`) has no publicly linked PDF at DNB or Hamburg web results — checked via metadata and `search_web` only; predates DCM 2011 / Kudlek 2012 (which thanks Zetzsche).
2. **Rate-limited / timed-out APIs (not aggressively retried):** `OpenAlex` skipped (daily IP `429`); `Crossref` bibliographic search hit `429` after DOI lookup `200`; `Semantic Scholar` hit `429` (G2 already pulled `1/1` citer `2506.18739`); `Zenodo` `4×` timeout; `DataCite` `2×` timeout (`Kudlek pushdown` `200`, `1/1` self); `zbMATH` `3× HTTP 502` + `1×` timeout on secondary queries (`Zbl 1459.68105` and `Zbl 0984.68110` returned `200`).
3. **Other non-bypassed / skipped sources:** `DBLP` (Anubis PoW), `ECCC` (gate/maintenance), `MathSciNet` & `Google Scholar` (paywalled / anti-bot); `1` `search_web` query returned empty backend summary.
