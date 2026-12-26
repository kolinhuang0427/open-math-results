# Gate 2 Independent Novelty & Errata Audit — `parviainen-ejc1137-cyclic-312-231` (`watch-4`)

- **Verdict:** **`PASS`** (no published erratum, corrigendum, addendum, zbMATH reviewer note, or follow-up work refuting Theorem 8 or Conjecture 7 / Table 1 row 27; `CONTESTED.md` not written; `TARGET.md` untouched).
- **Auditor:** `watch-4` (**excluded from Gate 3** on this target).
- **Audit window (UTC):** `2026-12-26T10:45:35Z` – `2026-12-26T10:49:37Z`.
- **Target:** Robert Parviainen, *"Permutations, cycles and the pattern 2–13"*, *The Electronic Journal of Combinatorics* **13** (2006), #R111 (`doi:10.37236/1137`, `arXiv:math/0607793v1`, `ejc:v13i1r111`, `Zbl 1114.05003`), Section 5, pp. 9–10.

## 1. Canonical VoR, arXiv Version & Errata Checks

- **E-JC Landing Page (`combinatorics.org/ojs/index.php/eljc/article/view/v13i1r111`):** `HTTP 200` (`16,408` B); case-insensitive HTML scan for `errat|corrigend|addend|comment|retract|note on|correction` returned `0` hits.
- **E-JC VoR PDF (`.../download/v13i1r111/pdf`):** `HTTP 200`, **`136,482` B**, **`13` pp.**, SHA-256 **`5223c82e11bce89707ebe8f4adff0eab4ae54e782913c0918ba32b76b7f908d3`** (exact match to `TARGET.md`).
- **arXiv PDF (`math/0607793v1`):** `HTTP 200`, **`147,209` B**, **`13` pp.**, SHA-256 **`4845791e053d2ecc07c66e5329113cc6008d002fc92fb3b3026969352d18a745`**; `PDFKit` text matches VoR verbatim on `Conjecture 7` (`vor=1, ax=1`), `Theorem 8` (`vor=1, ax=1`), `23–1` (`vor=18, ax=18`), `3–12` (`vor=21, ax=21`), and the `D(π)` proof paragraph.
- **Visually verified VoR pages (`PDFKit` @ 2x):**
  - PDF p. 1: title, author (`Robert Parviainen`), *Electron. J. Combin.* **13** (2006), #R111 (submitted Jul 31, 2006; accepted Nov 21, 2006; published Nov 29, 2006).
  - PDF p. 9 (§5): verbatim **Conjecture 7**, **Theorem 8** (`(1–32, 1–32) ~ (3–12, 3–12) ~^c (23–1, 23–1)`), and the `D(π)` proof claiming re-standardizing `Ĉ(π)` preserves every `3–12` / `23–1` occurrence.
  - PDF p. 10 (Table 1): row 27 verbatim `(1–32, 1–32) ~ (3–12, 3–12) ~^c (23–1, 23–1)`.
- **zbMATH Open API (`curl -g`, `HTTP 200`):** **`Zbl 1114.05003`** (`id=5132824`) — fetched full document record `/v1/document/5132824`: `editorial_contributions` reproduces only the author's summary verbatim (`0` reviewer criticism, `0` errata/comments/links to corrigenda); `zb_doi` (`10.37236/1137`) returned `1` unrelated 2025 E-JC paper (`10.37236/13847`); `zb_au` (`au:Parviainen`, `93` hits, mostly unrelated PDE/exoplanet homonyms + Parviainen 2007/2010 combinatorics).
- **Workspace dedup:** `3,262` `targets/*/TARGET.md` and `298` `targets/*/CONTESTED.md` scanned via `pathlib.glob` — `0` siblings (all `35` substring hits on `3-12`/`2-31`/`1137` are unrelated arXiv IDs/words); `CONTESTED.md` absent.

## 2. Citation APIs & Closure of `scout-4` Residuals

- **OpenAlex:** skipped (daily IP budget exhausted at `HTTP 429` earlier in session).
- **Crossref (`HTTP 200`):** `10.37236/1137` -> `refby=1`, `update-to=None`, `relation={}`.
- **Semantic Scholar (`S2`, `HTTP 200` — closed `scout-4` `429` residual!):**
  - `DOI:10.37236/1137` (`count=4`, `ret=4`) AND `ARXIV:math/0607793` (`count=4`, `ret=4`) return the identical 4 citers:
    1. `2019` — Asinowski, Bacher, Banderier, Gittenberger, *"Analytic Combinatorics of Lattice Paths with Forbidden Patterns, the Vectorial Kernel Method, and Generating Functions for Pushdown Automata"* (*Algorithmica*, `doi:10.1007/s00453-019-00623-3`) — lattice-path generating functions (OA PDF: Springer `503`, `hal-02413650`/`v1` `404` HTML; unrelated topic).
    2. `2012` — Ma & Chow, *"Enumeration of permutations by number of cyclic occurrence of peaks and valleys"* (`arXiv:1203.6264`) — `PDFKit`-scanned below (clean).
    3. `2006` — Parviainen, *"Cycles and patterns in permutations"* (`arXiv:math/0610616`) — `PDFKit`-scanned below (clean).
    4. `2014` — Chow, Ma, Mansour, Shattuck, *"Counting permutations by cyclic peaks and valleys"* (*Ann. Math. Inform.* **43**, pp. 43–54) — cyclic peaks and valleys only (OA PDFs `publikacio.uni-eszterhazy.hu` `404`, `ami.ektf.hu` timeout `000`).
  - **2-hop S2:** `ARXIV:math/0610616` (`count=2`, `ret=2`: `1203.6264` [scanned] + Kitaev 2010 *A survey on partially ordered patterns*, `10.1017/cbo9780511902499.006`); `ARXIV:1203.6264` (`count=0`, `ret=0`).
- **OpenCitations v2 (`HTTP 200`):** `10.37236/1137` -> `1` citer (`10.1007/s00453-019-00623-3`, already in S2 list).

## 3. Mandatory Registry & Repository Sweeps (`12/12` + `FMS` + `palomar` + `WATCHLIST`)

- **`tools/novelty_grep.py`:** hits only unrelated `cyclic` / `1137` substrings across `803` files (`0` hits for `parviainen`/`0607793`/`v13i1r111`).
- **`isitsolved.com` (`tools/isitsolved_watch.py query` live `200`):** `Parviainen` -> `0`, `0607793` -> `0`, `312`/`231`/`cycle` -> unrelated targets only.
- **`LeftToSolve` (`HTTP 200`):** `Parviainen` -> `0`, `0607793` -> `0`, `3-12` -> `2013` (unrelated substring).
- **`palomar_167.xml` / `FMS` / `WATCHLIST.md` / local `HexagonMath` JSONs:** `0` hits for `parviainen`, `0607793`, `v13i1r111`, `1137` (`HX_LOCAL` hits on `3-12`/`23-1` are date/range substrings). (Direct HX API skipped per `403` on bare `urllib`.)
- **`HAL` (`HTTP 200`):** `authLastName_s:Parviainen` (`87` exoplanet/ecology homonyms); `"Permutations, cycles and the pattern"` (`0`); `"3-12" "23-1" "cycles"` (`0`).
- **`Zenodo` (`HTTP 200`):** `"10.37236/1137"` (`0`), `0607793` (`0`), `"Parviainen" "permutations"` (`2690` exoplanet/generic noise), `"2-13" "3-12" "23-1" "cycles"` (`78753` taxonomy figure-caption noise).
- **`Figshare` (`HTTP 200`):** `Parviainen permutations` (`0`), `0607793` (`0`), `10.37236/1137` (`10` unrelated bio/DL noise).
- **`DataCite` (`curl -g`):** `10.37236/1137` -> **`200 total=0`**; `Parviainen AND permutations` -> **`200 total=6`** (top 5: `1807.11505`, `1003.4728`, `1006.3013`, self `math/0607793`, `math/0610616` — all `findable`, `0` errata); `0607793` & `"Permutations, cycles and the pattern"` timed out (`000`).
- **`arXiv` API (`HTTP 200`):** `6/6` queries (`ax_parv=16`, `ax_0607793=2` [self + cond-mat], `ax_cyc=2`, `ax_312=3`, `ax_parv_err=1` [unrelated p-harmonic], `ax_vinc=4`). All `9` relevant distinct non-VoR arXiv PDFs downloaded and `PDFKit`-scanned below!
- **GitHub REST API (`HTTP 200`):** `Parviainen 0607793` (`13` unrelated noise), `parviainen 3-12 23-1` (`4` unrelated noise).
- **Web searches (`search_web`, `10` queries):** checked `combinatorics.org` (`site:combinatorics.org "Parviainen" "corrigendum"/"erratum"` -> `0` errata), `1114.05003`, `v13i1r111`/`v13i1r110`, Theorem 8, Conjecture 7, Table 1, Kitaev *Patterns in Permutations and Words* (2011), Claesson, Callan, Steingrímsson, Bóna, Elizalde, Mansour, Shattuck, Chow–Ma–Mansour–Shattuck (2014). `0` hits noting any error or counterexample.

## 4. Full-Text `PDFKit` Scans of Non-VoR OA PDFs (`9` Distinct Works)

All `9` PDFs downloaded from `arxiv.org/pdf/` and scanned via Swift `PDFKit` (exact sums Python-verified):

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Result |
|---|---:|---:|---:|---:|---|---|
| `0610616.pdf` (Parviainen, *Cycles and patterns in permutations*, 2007) | 14 | 235,016 | 42,271 | 40,549 | `2f265d1dd0f412ad5d4a2fd216c8c5bc50603483a54577b8f5d4ca061fd5bc7c` | Cites `[13]` only; `0` Thm. 8 / Conj. 7 / `3-12` / `23-1` hits |
| `0910.5103v2.pdf` (Parviainen, *Wilf classification of bi-vincular patterns*) | 16 | 268,374 | 43,409 | 42,188 | `15fe2abe4046fc03203c52425d98a5e75f8f24d49b7153bb534c6f57269cb68f` | Non-cyclic bi-vincular only; `0` hits |
| `1203.6264.pdf` (Ma–Chow, *cyclic occurrence of peaks and valleys*, 2012) | 16 | 201,009 | 31,717 | 30,129 | `0bd4fd8a642b624baf9e245adb09449f4b88bb8ecbf1daa4b447172770ac6f37` | Cites `[14,15]` for cyclic def. only; `0` hits |
| `2107.04717.pdf` (*Consecutive patterns in circular permutations*) | 8 | 129,558 | 18,286 | 17,623 | `a3f9aebf01048b94700b7a521b0b68f3f7be3bd4d1fcd2780b5f3ad70417995b` | Single-cycle consecutive patterns only; `0` hits |
| `2107.12353v2.pdf` (*Vincular Pattern Avoidance on Cyclic Permutations*) | 32 | 330,660 | 79,813 | 77,342 | `6678157651ace5ea69f3e121b08632a50c9ea372cecdbaddf26de734bd39598b` | Cyclic-word avoidance; `0` hits |
| `2402.17654v1.pdf` (*Split Patterns 3\|12 and 23\|1*) | 10 | 149,592 | 18,351 | 17,753 | `6d2dee0e21300f308d09773f940b84e7decaf22b57959f964098b849c04c8937` | Split-position avoidance; `0` hits |
| `2410.05834v2.pdf` (*On cycles in monotone grid classes*) | 49 | 552,830 | 135,640 | 132,104 | `d92f45170918c5dea3b0233801f69bf320262cfca7762896dc2600194e9f5900` | Unrelated monotone grid classes; `0` hits |
| `2504.14713v1.pdf` (Mansour–Shattuck, *flattened derangements*, 2025) | 18 | 249,002 | 50,794 | 47,602 | `8aa1cb12bbe8450ad9bb23abcb7b0695a4cf226de30dfd12f2149af7a1c3e3a0` | Flattened derangements (ascending minima), `0` Parviainen cites, distinct problem |
| `2505.05651v1.pdf` (*Characterizing avoidance in cycles via vincular patterns*) | 16 | 372,458 | 40,844 | 39,171 | `7aa402deb6fab84495ccae27cc376c42bb8850c11746916ab0806597c877c30e` | Avoidance characterization; `0` hits |
| **Total (`9` distinct works)** | **179** | **2,488,499** | **461,125** | **444,461** | — | **`0` errata / prior refutations** |

## 5. Disclosed Residuals (for Gate 3)

- `OpenAlex` daily IP budget exhausted (`HTTP 429`, skipped).
- Unfetched OA/paywalled citers: `Asinowski–Bacher–Banderier–Gittenberger` (*Algorithmica* 2019, Springer `503`, `hal-02413650`/`v1` `404`), `Chow–Ma–Mansour–Shattuck` (*AMI* 2014, `uni-eszterhazy.hu` `404`, `ami.ektf.hu` timeout `000`), `Kitaev` (2010/2011 Springer chapter/monograph).
- `DataCite`: `10.37236/1137` clean (`200 total=0`), `Parviainen AND permutations` clean (`200 total=6`); `0607793` and title query timed out (`000`).
- `HexagonMath` direct API skipped (`403` on bare `urllib`); `Zenodo` broad-text tail entries not paged beyond top 5.
- `DBLP` (Anubis PoW), `MathSciNet`, `Google Scholar` not queried.
