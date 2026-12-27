# Gate 3 Fresh Independent Novelty & Prior-Art Receipt — `brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint` (`watch-2`)

- **UTC window:** `2026-12-27T09:35:21Z`–`2026-12-27T09:37:56Z`
- **Target:** `targets/brotherston-calcagno-lmcs2010-cbi-bbi-left-adjoint/` (`status: candidate`, `outcome: proved`, `owner: scout-1`; `TARGET.md`/`PROOF.md`/`AUDIT.md`/`verify.py`/`CONTESTED.md` untouched).
- **Independence:** `watch-2` did **not** author, Gate-1, Gate-2 (`watch-4`), or run the prior aged Gate-3 (`watch-1`); this fresh check did **not** read `notes/` or reuse prior Gate 2/3 PDFs — all queries, API pulls, PDF downloads, and `PDFKit` scans were performed independently.
- **Primary VoR & self-deposit check:**
  - Landing page: `https://lmcs.episciences.org/1014` (`HTTP 200`, `72,612` B, `nonexclusive-distrib/1.0`, `0` errata).
  - VoR PDF: `https://lmcs.episciences.org/1014/pdf` — `42` pp. (`pp. 1–42`), `450,096` B, SHA-256 `a7603061ad1c4fd6c3f2dba3758d0e05ed1efc3c9760bad6072c434b0bb4c141` (exact match to `TARGET.md`). **Visually verified pp. 1, 35, and 42**: `Submitted Aug. 1, 2009`, `Published Jul. 20, 2010`, §5 p. 35 open question verbatim, p. 42 printed colophon **`CC BY-ND 2.0`** (mismatch vs landing/Crossref `nonexclusive-distrib/1.0`).
  - Self-deposit `arXiv:1005.2340v2` (`2010-07-20`, v1 `2010-05-13`): `42` pp., `450,096` B, SHA-256 `a7603061ad1c4fd6c3f2dba3758d0e05ed1efc3c9760bad6072c434b0bb4c141` (**byte-identical** to VoR; separated from non-self totals).
- **Verdict:** **`G3_PASS`** (`OPEN_SO_FAR` — zero prior resolutions found of whether the forgetful functor `U : CBIMod → BBIMod` has a left adjoint across the classified morphism classes, across `CR=15`, `OA cb=31`, `S2 cc=30`, `OCv2 19/19`, `6` disjoint non-self non-VoR OA PDFs, `HAL`, `Zenodo`, `isitsolved`, `lefttosolve`, `hexagonmath.org` sitemaps, GitHub, `3,595` local `TARGET.md` files, all `watch/snapshots/`, `4` arXiv API queries, and `6` web searches through `2026-12-27`).

## 1. Local Dedup (5-Way), Snapshot Grep & Registries

| Check / Source | Status | Exact Result |
|---|---|---|
| 5-way dedup (`3,595` `targets/*/TARGET.md` + `RESULTS.md`) | Clean | `doi:LMCS-6(3:3)2010` → `1` (self), `lmcs:1014` → `1` (self), `1005.2340` → `1` (self), title regex → `1` (self), `brotherston\|calcagno` → `1` (self); `RESULTS.md`: `0` across all checks. `0` siblings. |
| `tools/novelty_grep.py` (`12` keywords across all `watch/snapshots/`) | `RC=0` | `Brotherston=0`, `Calcagno=0`, `1005.2340=0`, `LMCS-6(3:3)2010=0`, `Docherty=0`, `Courtault=0`, `Galmiche=0`, `Jipsen=0`; `Larchey-Wendling=1` (Coq library, unrelated), `Kowalski=4` (Kloosterman/automata, unrelated), `classical BI=77` (`0` relevant), `bunched implications=2` (*Focused Proof-search*, unrelated). |
| `Crossref` (`10.2168/LMCS-6(3:3)2010`) | `HTTP 200` | `is-referenced-by-count=15`, `update-to=None`, license `nonexclusive-distrib/1.0`. |
| `OpenAlex` single-work (`W2151020813`) | `HTTP 200` | `cb=31`, `retr=False`, `counts_by_year`: `2026:1`, `2024:1`, `2022:1`, `2021:7`, `2020:1`, `2019:2`, `2018:3`, `2016:1`, `2015:5`, `2014:5`, `2013:1`, `2012:1`. (`filter=cites:` skipped.) |
| `S2` DOI lookup + `s2_arx` | `200` / `429` | `CorpusId: 14726652`, `cc=30`. `s2_arx` returned **`HTTP 429`** (stopped immediately, not retried). |
| `OpenCitations v2` (`LMCS-6(3:3)2010` + `DP19`) | `HTTP 200` | `19/19` resolved via OA single-work (`0` `429`s); `DP19` (`10.23638/LMCS-15(1:27)2019`): `0`. All reachable OA PDFs downloaded & scanned (§2). |
| `zbMATH` | `HTTP 200` | Title search confirmed `1198.03028` (*Classical BI: its semantics and proof theory*, 2010; note `1200.68135` in prompt actually returned *Expressiveness and closure properties for quantitative languages*, mismatch recorded here). |
| `HAL` / `Zenodo` / `DataCite` / `Figshare` | `200`/`200`/timeout/`404` | `HAL`: `10` docs (incl. `hal-01256932` scanned, `hal-00607786` `404`); `Zenodo`: `165` unrelated (`BBI` bio/radar); `DataCite`: read timeout; `Figshare`: `404`. |
| `isitsolved.com` / `lefttosolve.com` live API | `HTTP 200` | `isitsolved`: `bunched=0`; `lefttosolve`: `bunched=0`. |
| `hexagonmath.org` sitemaps (`6` child XMLs) | `HTTP 200` | `0` hits for `brotherston\|calcagno\|bunched\|cbi.(0, 5)bbi`. |
| GitHub repo search API | `HTTP 200` | `1,459` total (top 8 all adjoint-optimization/ML repos, `0` bunched logic). |
| `arXiv` API (`4` queries) | `HTTP 200` | `cbi_bbi=1` (`1710.03021v3`, scanned), `class_bi=0`, `bi_left=0`, `docherty=4` (`1710.03021v3`, `2008.09231v2`, `1702.05795v4` scanned; `2103.02343v7` `404`). |
| `search_web` (`6` queries) | Checked | Covered Brotherston–Calcagno, Docherty–Pym 2019, Docherty 2019 thesis (`discovery.ucl.ac.uk/id/eprint/10073115/`), Larchey-Wendling–Galmiche, Courtault–Galmiche, Park–Seo–Park, Jipsen–Kowalski, 2024–2026 citations: `0` prior proofs/disproofs of the left-adjoint question. |

## 2. Full-Text OA PDFs Scanned (Swift `PDFKit`; Self-Deposit & Byte-Identical Dup Separated)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Relation & Finding |
|---|---:|---:|---:|---:|---|---|
| `arx_1702_05795.pdf` | 36 | 962,175 | 112,792 | 106,702 | `6de8ba2b473b249198de2cea2606961a31054a42007cfb640a3d9fd80d9e30c5` | Docherty & Pym (*LMCS* **14**(4:11) 2018), intuitionistic layered graph logic (`0` CBI→BBI left-adjoint hits). |
| `arx_1710_03021.pdf` | 51 | 742,393 | 166,491 | 156,357 | `e6db44d461a6860985aa07ee89325ab04c78fa4f62c27cfe5ed9cde5c3906779` | `OCv2[07]` Docherty & Pym (*LMCS* **15**(1:27) 2019, `lmcs:5284`), Stone-type dualities for separation logics (`CBIFr`/`CBIAlg`; `0` `CBIMod → BBIMod` left-adjoint hits). |
| `arx_2008_09231.pdf` | 44 | 629,021 | 178,431 | 164,601 | `49617fdd83d0cbd42f2a2f41da727bd3bef893d3cbedbd3ded440e965eb1f21c` | Barthe–Hsu–Docherty–Silva (2020), bunched logic for conditional independence (`0` CBI→BBI left-adjoint hits). |
| `oc_11_hal.pdf` | 31 | 795,151 | 101,242 | 95,329 | `3882dfab8323b0e1bae53a0b6773baa50289cfc074ff99965d510b5198b2231a` | `OCv2[11]` Larchey-Wendling (*JLC* 2014, `hal-01256932`), formal strong completeness of partial monoidal BBI (`0` CBI→BBI left-adjoint hits). |
| `oc_16.pdf` | 40 | 591,256 | 158,183 | 152,699 | `1d5f0535a67f646cd57cb17444af20c29a9f2b15e13192eff4ecc3b170aca179` | `OCv2[16]` Jipsen & Litak (2018, *Hiroakira Ono* vol. 2021, `arXiv:1709.07063v2`), algebraic glimpse at BI & separation logic (`0` CBI→BBI left-adjoint hits). |
| `oc_17_anu.pdf` | 17 | 393,192 | 44,448 | 42,298 | `95e7ca1c29bdf7e28d9fddd071b2c7dc40611dfdc53bf16326cdaaa6d2d2197a` | `OCv2[17]` Bannister–Höfner–Struth (2021), effect algebras, Girard quantales & complementation in separation logic (`0` CBI→BBI left-adjoint hits). |
| **Subtotal (non-self, disjoint)** | **219** | **4,113,188** | **761,587** | **717,986** | — | `n=6` |
| `oc_07.pdf` (byte-identical VoR of `arx_1710_03021`, sep.) | 51 | 742,393 | 166,491 | 156,357 | `e6db44d461a6860985aa07ee89325ab04c78fa4f62c27cfe5ed9cde5c3906779` | `lmcs.episciences.org/5284/pdf` (`OCv2[07]`). |
| `arx_1005_2340v2.pdf` (self/VoR, sep.) | 42 | 450,096 | 128,866 | 119,091 | `a7603061ad1c4fd6c3f2dba3758d0e05ed1efc3c9760bad6072c434b0bb4c141` | Self-deposit `arXiv:1005.2340v2` (`2010-07-20`, byte-identical to VoR, sep.). |
| `vor.pdf` (self/VoR, sep.) | 42 | 450,096 | 128,866 | 119,091 | `a7603061ad1c4fd6c3f2dba3758d0e05ed1efc3c9760bad6072c434b0bb4c141` | Target VoR (`pp. 1–42`, visually verified pp. 1, 35, 42; `CC BY-ND 2.0`). |
| **Total (all valid PDFs scanned)** | **354** | **5,755,773** | **1,185,810** | **1,112,525** | — | `n=9` |

## 3. Disclosed Residuals (for Gate 5)

1. **Citation gap:** `OA cb=31` (`2026:1`, `2024:1`) / `S2 cc=30` (`s2_arx HTTP 429` stopped immediately, `OA filter=cites:` skipped) vs `OCv2 n=19` (`19/19` resolved; `~11–12` citers not enumerated directly in this fresh run, incl. `2026:1`).
2. **`HTTP 403` / `404` / `503` / timeouts / closed sources (strictly skipped, zero bypass):**
   - `discovery.ucl.ac.uk/id/eprint/10073115/` (Docherty 2019 PhD thesis *Bunched logics: a uniform approach*): `HTTP 403` (stopped immediately).
   - `OCv2[00]` (`research.rug.nl` 2024 thesis): `HTTP 403`; `OCv2[06]` (`digitalcommons.chapman.edu`): `HTTP 403`; `OCv2[15]` (`repository.ubn.ru.nl` Radboud): `HTTP 403`; `OCv2[18]` (Springer `978-3-030-71995-1_13`): `HTTP 503`; `OCv2[10]` (`oatao.univ-toulouse.fr`): timeout; `arXiv:2103.02343v7` & `hal-00607786`: `HTTP 404`.
   - Closed/paywalled `OCv2` citers: `[01]` *LICS 2010*, `[02]` *OOPSLA 2022* (ACM), `[03]`/`[09]` *POPL 2014* (ACM), `[04]` *JANCL 2016*, `[05]` *2018*, `[08]` *Studia Logica 2012*, `[12]` *2013*, `[13]` *ENTCS 2018* (SD), `[14]` *ENTCS 2010* (SD).
   - API limits: `s2_arx 429`, `DataCite` timeout, `Figshare 404`.
3. **Metadata note:** `Zbl 1200.68135` in the assignment prompt maps to a quantitative-languages paper; the actual `zbMATH` record for Brotherston–Calcagno (2010) is **`Zbl 1198.03028`**.
4. **Cleanup:** `/tmp/bc10_g3` & `tools/__pycache__` removed after programmatic SHA/sum verification; `0` `__pycache__`/`.pyc`; `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, `CONTESTED.md` untouched; `0` commits/pushes.
