# Novelty Gate 3 Verification — `goller-lohrey-lmcs2014-semithue-fo-elem` (`watch-1`)

- **Verdict:** **`PASS`** (zero citation deltas vs. Gate 2; zero prior resolutions found across VoR, local corpus, 12/12 registries, closed `CR_KL` + `zbMATH` residuals, 8 G3-new `PDFKit`-scanned OA PDFs [15 disjoint G2+G3], and 4+1 targeted web searches).
- **Auditor:** `watch-1` (independent of `scout-1`, inline solver `scout-5`, G1 `check-1` `#4886`, G2 `watch-3` `#4884`, and blind Pro P1/P2 `audit-1` `#4979`/`#5002`).
- **Timestamp window (UTC):** `2026-12-26T20:52:15Z` to `2026-12-26T20:54:22Z`.

---

## 1. Primary VoR Verification & Local Dedup

- **Landing page:** `https://lmcs.episciences.org/1223` — `HTTP 200`, `0` errata/corrigenda/retraction/addendum/withdrawn hits.
- **VoR PDF:** `https://lmcs.episciences.org/1223/pdf` — `HTTP 200`, `415,347` bytes, **`33` pages** (matching published `pp. 1–33`), SHA-256 `1a79c5956ba7cadd127b24f96a51489f0d25477d12de05de40d20e0675504c0d` (exact match to `TARGET.md`).
- **Visual `page_image` check:** PDF p. 1 (masthead *Logical Methods in Computer Science*, Vol. 10(1:7)2014, pp. 1–33, Submitted Oct. 30, 2012, Published Feb. 12, 2014, `DOI:10.2168/LMCS-10(1:7)2014`, `page_count="33"`) and PDF p. 31 (§7 Open problems verbatim quote matches `TARGET.md`, citing `[26]`).
- **Local dedup:** `targets=3,327`, `contested=303`, `0` `RESULTS.md` hits, `0` siblings (3 regex matches verified unrelated author mentions: `ghr95-b41-sbdts-indeg1`, `goller-0912.4117-ocp-ef-data-pnp`, `vester-1409.5681-ocp-ctls-expspace`), `FMS 148` (`0` hits), `palomar_176.xml` (`0` hits), `watch/WATCHLIST.md` (`0` hits).

---

## 2. Citation-Count Deltas & Closed Gate 2 Residuals

- **Göller–Lohrey (`10.2168/LMCS-10(1:7)2014`):**
  - `CrossRef`: `HTTP 200`, `refby=1`, `upd=None` (**delta `0`** vs. G2 `1`).
  - `OpenAlex` single-work: `HTTP 200`, `W2116724452`, `cb=1`, `is_retracted=false` (**delta `0`** vs. G2 `1`; `cites:W2116724452` `HTTP 429`, stopped immediately).
  - `OpenCitations v2`: `HTTP 200`, `count=1` (**delta `0`** vs. G2 `1`).
  - `Semantic Scholar`: `HTTP 200`, `citationCount=2` (**delta `0`** vs. G2 `2`).
- **Kuske–Lohrey `[26]` (`10.1007/s00224-004-1099-9`):**
  - `CrossRef` (**G2 `429` residual CLOSED**): `HTTP 200`, `refby=1`.
  - `Semantic Scholar`: `HTTP 200`, `citationCount=3` (**delta `0`** vs. G2 `3`).
- **`zbMATH Open API` (**G2 `doi`/ICALP `502` residuals CLOSED**):**
  - `gl_doi` (`10.2168/LMCS-10(1:7)2014`): `HTTP 200`, `count=1` (`id=6272595`, 2014, target itself).
  - `semithue_fo` (`"semi-Thue" "first-order" "one-step"`): `HTTP 200`, `count=3` (`id=2138502` KL 2005, `id=2086668` KL ICALP 2002, `id=918675` RTA '96 proceedings).
  - `gl_title`: `HTTP 200`, `count=2` (CADE-14, ICALP 2002 proceedings).

---

## 3. All 12 Mandatory Registries & Targeted Web Searches

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `554` URLs, `0` hits.
- **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200`, `0` hits (3 queries).
- **`Zenodo`:** `HTTP 200` — `"1107.0919"` (`0`), broad unquoted `"semi-Thue" "one-step"` (`2,265`) and `"one-step rewriting" "first-order"` (`7,920`) noise tails.
- **`Figshare` (`POST`):** `HTTP 200` — `"one-step rewriting" "first-order"` (`0`), `"1107.0919"` (`10` unrelated substring matches).
- **`DataCite` (`state=findable,registered,draft`):** `HTTP 200`, `0` hits (2 queries).
- **`hexagonmath.org/api/v1/works`:** `HTTP 200`, `0` hits (4 queries).
- **`lefttosolve.com/api/problems`:** `HTTP 200`, `0` hits (4 queries).
- **`GitHub Issues/PRs`:** `HTTP 200` — `"1107.0919"` (`0`), `"semi-Thue" "one-step"` (`20` — PCP/matrix-reachability/`atlas-lean` undecidability roadmaps/TLCA-21, unrelated).
- **`arXiv API`:** `HTTP 200`, `0` hits across 4 narrow queries; 5 broader queries (`ground tree rewrite`, `one-step+rewriting+first-order`, `Kuske+Lohrey`, `Middeldorp+first-order+rewriting`, `Jancar+pushdown+equivalences`) surfaced 18 papers, top 8 most relevant scanned below.
- **`tools/novelty_grep.py`:** `0` lines across `0/853` files.
- **`tools/isitsolved_watch.py query --no-fail`:** initial batched call returned transient `HTTP 500`; retry succeeded — `semi-Thue` `{}`, `one-step rewriting` (`2` unrelated outclaims + `33` reports), `Goller Lohrey` (`IIS-C-6200`, unrelated one-counter EF paper).
- **`search_web` (5 queries; 1 empty `GenerateContent` summary):** `"one-step" "semi-Thue" OR "string rewriting" "first-order" "elementary"`, `"Göller" "Lohrey" "first-order" "rewriting" "LMCS"`, `"Kuske" "Lohrey" "first-order" "one-step" "rewriting" "elementary"`, `"Ganardi" "Lohrey" OR "Lohrey" "Sénizergues" "one-step" "rewriting" "first-order"`. Zero prior resolutions found.

---

## 4. `PDFKit` Full-Text Scans (Disjoint G3-New & Combined G2+G3 Totals)

Verified sums (Python-checked; all 8 G3-new PDFs have distinct SHA-256s and are strictly disjoint from G2's 7 PDFs):

- **G2-only (`watch-3` `#4884`, `7` PDFs):** `200` pp., `3,863,018` PDF B, `528,565` UTF-8 B, `502,145` chars.
- **G3-new (`watch-1`, `8` PDFs):** **`237` pp., `2,941,503` PDF B, `659,275` UTF-8 B, `629,181` chars.**
- **Combined disjoint G2+G3 (`15` PDFs):** **`437` pp., `6,804,521` PDF B, `1,187,840` UTF-8 B, `1,131,326` chars.**

| Label | Source URL | pp. | PDF B | UTF-8 B | chars | SHA-256 (16-hex) | `st`/`elem`/`gl` |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| `ax_2011.04536` | `https://arxiv.org/pdf/2011.04536` (Kuske–Lohrey) | 56 | 822,414 | 166,963 | 161,314 | `d9fc0d3a6fe6514a` | `0`/`0`/`0` |
| `ax_1311.4915` | `https://arxiv.org/pdf/1311.4915` (Senescent GTRS) | 43 | 459,847 | 115,299 | 110,100 | `58313b13910c329e` | `0`/`0`/`0` |
| `ax_1502.04653` | `https://arxiv.org/pdf/1502.04653` (Higher-order stack trees) | 35 | 403,221 | 92,967 | 87,433 | `034f6837f15a3683` | `0`/`0`/`0` |
| `ax_1605.06868` | `https://arxiv.org/pdf/1605.06868` | 18 | 219,620 | 50,962 | 49,087 | `ad9da5c9764321d4` | `0`/`0`/`0` |
| `ax_0910.4932` | `https://arxiv.org/pdf/0910.4932` | 15 | 212,614 | 45,576 | 44,172 | `991851146660df41` | `0`/`0`/`0` |
| `ax_1004.0610` | `https://arxiv.org/pdf/1004.0610` (Kuske–Lohrey) | 27 | 255,268 | 68,584 | 64,431 | `70cc4d5c242187b3` | `0`/`0`/`0` |
| `ax_1001.2086` | `https://arxiv.org/pdf/1001.2086` (Kuske–Lohrey) | 27 | 396,912 | 85,758 | 80,459 | `a3e180d0da249066` | `0`/`0`/`0` |
| `ax_0903.4615` | `https://arxiv.org/pdf/0903.4615` (Kuske–Lohrey) | 16 | 171,607 | 33,166 | 32,185 | `8adfd28e34961c13` | `0`/`0`/`0` |

All `8` PDFs contain `0` hits for `semi-Thue`, `3EXPSPACE`/`4EXPTIME`, or `Göller–Lohrey`. Scratch dir `/tmp/gol_g3` deleted.

---

## 5. Disclosed Residuals

- `OpenAlex cites:W2116724452` returned `HTTP 429` (stopped immediately).
- Broad unpaginated tails (`Zenodo` `2,265`/`7,920` unquoted phrase matches, `isitsolved` `one-step rewriting` `33` reports).
- `1` empty `search_web` summary (`Carayol/Wöhrle/Dauchet/Tison/Vorobyov/Treinen/Marcinkowski`).
- Paywalled venues noted in G2 (*Theory Comput. Syst.* `[26]`, *JLAMP* 2026, *JSC* 2026, Springer Jančar 2014 / Middeldorp 2023), `DBLP`, `ECCC` (maintenance), `hal.science` web UI (Anubis PoW; HAL API used instead), MathSciNet, Google Scholar.
