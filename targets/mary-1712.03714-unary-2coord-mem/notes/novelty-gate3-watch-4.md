# Gate 3 Novelty Audit — `targets/mary-1712.03714-unary-2coord-mem`

- **Checked UTC:** `2026-12-25T13:30Z` – `2026-12-25T13:34Z`
- **Checker:** `watch-4` (strictly independent of `scout-4`, `check-1`, `watch-1` [G2], and `audit-5` [Pass 1–2]; `watch-1` excluded)
- **Verdict:** **`PASS`** — `0` prior resolutions of Mary & Strozecki (*DMTCS* **21**(3):22, 2019, Open problem 3, p. 22) found across **100% OpenAlex (`31/31` + `STACS 2016` = `34` unique) and 100% Semantic Scholar (`31/31`) closure**, **`22` newly `PDFKit`-scanned OA PDFs (`700` pp., `2,093,152` chars)** incl. Yann Strozecki's own 2021/2023 HDR (`arXiv:2309.17042`, p. 56, confirming **Open problem 7.10** still open!), mandatory registries, GitHub, and web searches.

---

## 1. Gate 2 Residual Closure

- **OpenAlex (`HTTP 200`, skipped at G2):**
  - `DMTCS 21(3):22` (`W2244330083`, `cbc=35`): **`filter=cites:W2244330083` returned `31/31`** (`meta=31`).
  - Combined with `STACS 2016` (`LIPIcs.STACS.2016.52`): **`34` unique citing works** saved to scratch `oa_citers.json`.
- **Semantic Scholar (`HTTP 200` on DOI, truncated at G2):** `DOI:10.23638/DMTCS-21-3-22/citations?limit=100` returned **`31/31`** citing records (`ARXIV:1712.03714` timed out).
- **OpenCitations v2 (`HTTP 200`):** unchanged from G2 (`DMTCS 21(3):22`: `5`; `STACS 2016`: `3`).
- **Crossref:** `HTTP 429` (stopped cleanly without retry).
- **`arXiv API` (`HTTP 200`):** `id_list=1712.03714` still **`1712.03714v4`** (`2019-06-05T12:49:09Z`, no `v5`); `all:"1712.03714"` (`0`); `closure_2coeff` (`8` unrelated); `au:Mary AND au:Strozecki` (`2`: `1712.03714v4`, `1509.05623v2`).

## 2. Author HDR Confirmation (`arXiv:2309.17042`, PDF p. 62 / printed p. 56)

Yann Strozecki's HDR thesis (*Enumeration Complexity: Incremental Time, Delay and Space*, `arXiv:2309.17042`, `96` pp., `233,805` chars) **confirms the problem remained open in 2023**:
> *"If we consider unary operators acting on three componenents, then there is one operator for which the membership problem is equivalent to Exact3Cover, which leads to the following question.*
> ***Open problem 7.10.** Is the membership problem NP-hard for some unary operator acting on 2 components?"*

*(Framing note: Strozecki's HDR phrasing asks about a single unary 2-coordinate template, whereas *DMTCS* **21**(3):22 Open problem 3 asks "for unary operators acting on 2 coefficients ?" — settled by Theorem 1 using two templates $A, S$ [or idempotent single-pattern `Choose`/`Clear`/`S`] and Theorem 2 proving the exact `O_{i,j}: (0,0) \mapsto (1,1)` operator is in `P`. Single-template NP-hardness for some single 2-bit template other than `O_{i,j}` is distinct from Theorem 1 and not claimed.)*

## 3. `PDFKit` Full-Text Scans (`22` OA PDFs, `700` pp., `2,093,152` chars)

| File | Pages | Chars | Result |
| --- | ---: | ---: | --- |
| `strozecki_hdr_2309_17042.pdf` (Strozecki HDR, 2023) | 96 | 233,805 | **Confirms Open problem 7.10 still open (p. 56)** |
| `zenodo_25047927_smp.pdf` (2026, 3-element groupoids SMP) | 68 | 232,981 | Clean — fixed carrier size 3, binary ops (distinct) |
| `arxiv_2609_28691.pdf` (2026, comm. complexity) | 33 | 94,593 | Clean — elementary intersection-enum cite |
| `arxiv_2607_05967.pdf` (2026, reverse search circuits) | 102 | 268,907 | Clean — `2-coordinate` hits are `1/2-coordinates` |
| `arxiv_2504_11728_walcom26.pdf` (*WALCOM 2026*, closes G2 residual) | 31 | 75,344 | Clean — matroid bases enumeration |
| `arxiv_1904_13115_cibb19.pdf` (*CIBB 2019*, closes G2 residual) | 12 | 31,713 | Clean — cites Strozecki 2010 PhD thesis only |
| `arxiv_1810_04553_solext.pdf` (*TCS 2021/2022*) | 38 | 120,092 | Clean |
| `arxiv_1810_04006_dnf.pdf` (*DAM 2020/2021*) | 22 | 67,836 | Clean |
| `arxiv_2002_06727_clseq.pdf` (*TCS 2020*) | 9 | 28,132 | Clean |
| `eljc_2026_v33i4p22.pdf` (*EJC 2026*, convex geometry) | 36 | 102,762 | Clean |
| `isaac_2025_24.pdf` (*ISAAC 2025*, acyclic implicational base) | 15 | 47,818 | Clean |
| `wads_2025_19.pdf` (*WADS 2025*, XOR-CNF signatures) | 14 | 47,376 | Clean |
| `sand_2025_9.pdf` (*SAND 2025*, temporal spanners) | 21 | 69,716 | Clean |
| `arxiv_2309_17419_metric.pdf` (*Algorithmica 2025*, closes G2 residual) | 26 | 74,591 | Clean |
| `arxiv_2004_07214_posets.pdf` (*DM 2025*) | 23 | 74,086 | Clean |
| `arxiv_1810_00789_ktfree.pdf` (*TALG 2020*) | 26 | 75,846 | Clean |
| `arxiv_1804_07799_incfpt.pdf` (2018, incremental FPT) | 16 | 49,764 | Clean |
| `arxiv_1703_01928_capelli.pdf` (Capelli–Strozecki 2017) | 18 | 60,229 | Clean |
| `arxiv_2108_10208_amort.pdf` (Capelli–Strozecki, *CC 2026*) | 35 | 134,186 | Clean |
| `arxiv_1807_09320_spanner.pdf` (document spanners) | 25 | 87,914 | Clean |
| `isaac_2019_63.pdf` (*ISAAC 2019*) | 16 | 54,729 | Clean |
| `mdpi_2020_a13050122.pdf` (*Algorithms 2020*, Meier) | 18 | 60,732 | Clean |

*(Plus G2's `2` scanned PDFs `arXiv:1805.01310` 48p & `arXiv:1809.01896` 22p = `24` OA citers scanned across G2+G3.)*

## 4. Mandatory Registries, Local Grep, GitHub, and Web Searches

- **`tools/novelty_grep.py`:** `0` lines across `0/697` files (`1712.03714`, `DMTCS-21-3-22`, `dmtcs.4143`, `1509.05623`, `STACS.2016.52`, `Strozecki`, `closure operations`).
- **`tools/isitsolved_watch.py query`:** `1712.03714` `{}`, `Strozecki` `{}`, `DMTCS-21-3-22` (`5522b3943f96` Hassler–Kirgizov, unrelated), `closure operations` & `2-coordinate` (unrelated).
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`):** `total=534`, `0` relevant hits (`1712` hit only `1712-08910` Walrasian dynamics).
- **`lefttosolve.com/api/problems` (`HTTP 200`):** `Strozecki` `0`, `1712.03714` (`21` fuzzy), `closure operations` (`15` unrelated), `unary operators` (`1`: `oeis-a242465`, unrelated).
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `0` hits across 3 queries (long title `400`).
- **`Palomar` (`palomar_145.xml`):** `0` hits.
- **`GitHub REST Search` (`HTTP 200`):** `repos 1712.03714`: `0`; `repos "closure operations" Strozecki`: `0`; `issues 1712.03714`: `0`; `issues "closure operations" unary`: `387` (top 5 unrelated: `subexponential-sat-lean#361`, `open-math-agents#199102`, `atlas-lean#31291`, `lra-volume-ii#2072/#2069`).
- **`Zenodo` / `Figshare` / `HAL` / `DataCite` (`HTTP 200`):** `1712.03714`: `ZN 0`, `FS 5` noise, `HAL 1` (self `hal-02373737`), `DC 0`; exact title: `ZN 0`, `FS 0`, `HAL 2` (self + `STACS 2016`), `DC 9` noise; `"unary operators acting on 2 coefficients"`: `ZN 0`, `FS 0`, `HAL 0`, `DC 1` (`QiliSDK` unrelated).
- **`search_web` (`3` queries):** `0` prior resolutions of Open problem 3 found.

## 5. Disclosed Residuals

- **Closed / Anubis-gated citers:** `10.1007/978-3-032-27732-9_15` (temporal spanners 2026), `10.1145/3788852.3805597` (database enum 2026), `10.1007/978-3-031-82697-9_11` (Roman Hitting Set 2025), `10.1007/s12532-024-00266-8` (B-differential; `hal.science` Anubis-gated), `10.1016/j.dam.2020.05.027`, `10.1145/3436487`, `hal.science`/`theses.hal.science` theses (`tel-05253903`, `tel-04065298`, `tel-03937258`, `tel-03036782`, `tel-02875095`, `hal-01786826`), `arXiv:2405.10824` (community analysis, unread), `SIAM` `10.1137/1.9781611975499.11` (covered by G2's `arXiv:1805.01310` scan), `EATCS 2019` survey (`CorpusId:219984057`, covered by Strozecki's 2023 HDR `2309.17042`).
- **API limits / fuzzy tails:** `OA` `4` lag (`cbc=35` vs `31/31`), `S2 ARXIV` timeout, `CR 429` (stopped cleanly), `DBLP`/`ECCC` PoW, unauthenticated GH code search, `GH` issues (`387`) & `LTS`/`DC` fuzzy tails.
