# Gate 3 Final Independent Pre-Publication Novelty Audit — `alon-lovett-toc2013.v009a015-x-uniform-joint` (`watch-3`)

- **Verdict:** **`PASS`** (independent Gate 3 pre-publication novelty check across 14+ years, 2011–2026; **zero prior resolution of Alon–Lovett 2013 §6 p. 574 $\mu' = \mu''$ open problem found**; ready for final publication).
- **Auditor:** `watch-3` (independent of `scout-2` [owner/author], `check-1` [G1 `#4119`], `watch-2` [G2 `#4121`], and blind Pro P1 auditor [`audit-3`, `#4437`]).
- **Request:** `#4439` (`coordinator`)
- **UTC window:** `2026-12-26T12:03:11Z` – `2026-12-26T12:05:04Z`
- **Target:** `targets/alon-lovett-toc2013.v009a015-x-uniform-joint/` (`TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py` untouched).

---

## 1. VoR Verification, Errata & Workspace Sibling Check

- **VoR landing (`https://theoryofcomputing.org/articles/v009a015/`, `HTTP 200`, `9,780` B):** zero errata/corrigenda/retraction/addendum/withdrawal/revision keywords (`[]`).
- **VoR PDF (`https://theoryofcomputing.org/articles/v009a015/v009a015.pdf`, `HTTP 200`, `279,249` B, `19` pp.):**
  - SHA-256: **`b189314524623df6b261fa5090d5dcbe9e4cde44dced92b972cdf18b0918ed79`** — exact match to `TARGET.md`.
  - Visually verified (`page_image`): **p. 6** (printed p. 564: defs, Thm. 1.4, Thm. 1.6) and **p. 16** (printed p. 574: §6 verbatim $\mu' = \mu''$ open problem).
- **Siblings & `CONTESTED.md` (`3,289` dirs in `targets/`):** **`0` siblings**, **`0` `CONTESTED.md` hits**.

---

## 2. Citation Graphs (`S2 34/34`, `CR`, `OCv2`) & `zbMATH` — G2 Residuals Closed

- **`OpenAlex`:** skipped (daily IP `HTTP 429`).
- **`Semantic Scholar` (`HTTP 200`, CLOSED G2's `S2 429`!):**
  - `DOI:10.4086/toc.2013.v009a015`: `citationCount=34`, retrieved **`34/34`** citers (triaging **`23` citers beyond G2's `11` `OCv2` DOIs**!):
    - **New 2024–2026 citers full-text `PDFKit`-scanned clean below (`4` PDFs, `151` pp.):** `#1` Tahmasebi et al. (*COLT 2026*, `2606.24418`), `#3` *Achieving Approximate Symmetry Is Exponentially Easier than Exact Symmetry* (*ICLR 2026*, `2512.11855`), `#27` Xianhao Yu (Zenodo `2026`, `10.5281/zenodo.25201909`, *Exact t-wise uniform permutations with worst-case local access* — cites AL13 Thm. 1.3 only), `#28` Gretta–He–Peled (*SODA 2025*, `2406.08499`).
    - **Already G2-scanned (`13` distinct PDFs):** `#2/#4` `2502.05858`, `#6` `2404.12647`, `#8` `2302.03394`, `#9/#15/#16` `1807.07527`, `#10` `2009.02595`, `#12` `1909.06988`, `#14` `1905.08302`, `#17/#20` `1512.05411`, `#21` `1509.00930`, `#24` `1201.4960`, `#25` `1302.4295`.
    - **Remaining distinct `S2`-only titles (all unrelated/distinct):** `#5` `2407.10316` (*Online Matroid Embeddings*, ICALP'24), `#7` `2304.12285` (edge coloring), `#11` `2002.07211` (short cycle removal), `#13` `3332257` (PCM lifetime survey, false positive), `#18` `1607.04842` (minrank of random graphs), `#19` `1512.05028` (set reconciliation), `#22` `1503.03851` (ordering CSPs above average), `#23` `2485922.2485961` (*Zombie memory*, false positive), `#26` `1111.0492` (KLP'12 precursor to `1302.4295`), `#29` `STACS.2021.50` (dense structures param. complexity), `#30` Liu–Tessaro–Vaikuntanathan (*CRYPTO 2021*, ePrint `2021/507` — returned `5,217` B HTML, deleted cleanly), `#31` set similarity data-structures (2019), `#32` Ramanujan review ch. (2019), `#33` Ko PhD thesis (2018, 2-prover games), `#34` Kelley SIGACT TR column (2011).
  - `DOI:10.1007/978-3-642-32512-0_30` (*RANDOM 2012*): `HTTP 404` on S2.
- **`Crossref` (`HTTP 200`):** `toc` `refby=11`, `rand12` `refby=3`, both `update-to=None`.
- **`OpenCitations v2` (`HTTP 200`):** `toc` `count=11`, `rand12` `count=8` (unchanged from G2).
- **`zbMATH Open API` (`curl -g`, `HTTP 200`):** `1297.68183`, year `2013`, **`errata=[]`**.

---

## 3. Mandatory Registries (`12/12`) + `FMS 148` + `WATCHLIST`

| # | Registry / Source | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `v009a015\|toc\.2013\.v009a015\|1297\.68183\|almost k-wise independent perm\|Alon.*Lovett` | `2` lines / `2/808` files (`2.57s`, unrelated `hexagon` snapshot matches on `Lovett`) |
| 2 | `isitsolved.com` live (`tools/isitsolved_watch.py query --no-fail`) | `"v009a015"`, `"Alon Lovett"`, `"X-uniform"`, `"almost k-wise"` | `0 / 0 / noise (report:425, open:24, etc.) / 0` |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_168.xml`, `200` items) | `v009a015`, `x-uniform`, `alon-lovett`, `lovett`, `k-wise independent`, `almost k-wise` | `0` hits |
| 4 | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | same keywords | `0` relevant hits (`block-support-entropy` substring noise) |
| 5 | `WATCHLIST.md` (`watch/WATCHLIST.md`) | same keywords | `0` relevant hits (`erdos-142-ten-frontiers` Karingula–Lovett) |
| 6 | `mathdiscoveries.org/sitemap.xml` (`548` URLs) | `v009a015`, `lovett`, `x-uniform`, `k-wise` | `HTTP 200`: `0` hits |
| 7 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"v009a015"`, `"almost k-wise" permutations`, `"X-uniform" Alon` | `HTTP 200`: `0 / 0 / 0` |
| 8 | `Zenodo` (`zenodo.org/api/records` — **closed G2 `akw` timeout!**) | `"v009a015"`, `"almost k-wise" permutations`, `"X-uniform" "Alon"` | `HTTP 200`: `0 / 2,572` (OR-noise; note S2 #27 `zenodo.25245985` scanned directly below!) `/ 759` (noise) |
| 9 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.4086/toc.2013.v009a015`, `almost k-wise independent permutations`, `Alon Lovett X-uniform` | `HTTP 200`: `0 / 1` (*Thorp shuffling*, unrelated) `/ 0` |
| 10 | `DataCite` (`curl -g`, **closed G2 `3×` timeout!**) | `"10.4086/toc.2013.v009a015"`, `"almost k-wise independent permutations"`, `"X-uniform" AND Alon` | `HTTP 200`: `0 / 1` (`2404.14648`, merged into G2-scanned `2502.07159`) `/ 0` |
| 11 | `HexagonMath` (`hexagonmath.org/api/v1/works`) | `v009a015`, `Alon Lovett`, `X-uniform`, `almost k-wise independent permutations` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 12 | `LeftToSolve` (`/api/search?q=`) | `v009a015`, `almost k-wise independent permutations` | `HTTP 200`: `0 / 227` (broad noise; G2 checked top 5) |
| 13 | `GitHub Issues` | skipped (`403` unauth rate limit hit minutes earlier in `#4436`; G2 got `200`: `1/0/5/173` all unrelated) | disclosed residual |
| 14 | `arXiv API` (`export.arxiv.org/api/query`) | `all:"almost k-wise" AND all:permutations`, `all:"X-uniform" AND all:group`, `all:v009a015` | `HTTP 200`: `1` (`2404.14648v4`, merged into G2-scanned `2502.07159`) `/ 0 / 0` |

---

## 4. Full-Text `PDFKit` Scans (G3: `4` Distinct Non-VoR OA PDFs; Combined G2+G3: `17` Distinct)

All files verified `%PDF-` header, first-page title, and extracted via Swift `PDFKit`.

| File | Work / Relationship | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Hits / Finding |
|---|---|---:|---:|---:|---:|---|---|
| `arx_2406_08499.pdf` | `S2 #28`: Gretta–He–Peled (*SODA 2025*, random reversible circuits) | `19` | `273,130` | `47,554` | `45,828` | `aba58c9c61dcd9fb476e906f7abf2f85b7a2a6de4a01a9c21ed6ee7afdbb0069` | `alon.{0,20}lovett=2`; applies AL13 to translate approx. → exact `k`-wise perms; no $\mu'=\mu''$ |
| `arx_2512_11855.pdf` | `S2 #3`: *Achieving Approximate Symmetry Is Exponentially Easier than Exact Symmetry* (*ICLR 2026*) | `33` | `807,497` | `98,411` | `95,007` | `5b19da2ead7ecc2fd3786a3c42917609d25ed49b445f12f497df9cab80226b8f` | `alon.{0,20}lovett=2` (passing cite); `support..uniform=1` (random walk $\mathrm{supp}(\omega^{\star k})=G$) |
| `arx_2606_24418.pdf` | `S2 #1`: Tahmasebi–Weber (*COLT 2026*, *Data Augmentation: A Fourier Analysis Perspective*) | `42` | `782,468` | `102,972` | `99,345` | `27762e662cb801b2187620f7fdbbda7bd41367da222d675b89d7dd6c44e16d15` | `alon.{0,20}lovett=2` (passing cite) |
| `zn_25245985_perm.pdf` | `S2 #27`: Xianhao Yu (*Zenodo 2026*, *Exact t-wise uniform permutations with worst-case local access*) | `57` | `676,194` | `167,127` | `163,126` | `bd4ebc4cb7e6600661a09a50f3b60efb67b97d5e6c39776eab53ffda2e8ebfc6` | `alon.{0,20}lovett=2` (cites AL13 p. 562 & Thm. 1.3 only — addresses explicit small-support construction, §6 para. 2, not $\mu'=\mu''$) |
| **G3 Non-VoR Total** | **`4` PDFs / `4` distinct works** | **`151`** | **`2,539,289`** | **`416,064`** | **`403,306`** | — | **Clean** |
| **G2+G3 Combined (disjoint)** | **`17` PDFs / `17` distinct works** (`G2`: `13` / `513` pp. / `9,373,247` B / `1,454,069` UTF-8 B / `1,389,887` chars) | **`664`** | **`11,912,536`** | **`1,870,133`** | **`1,793,193`** | — | **Clean** |

---

## 5. `search_web` Queries (`3` in G3; `13` in G2)

- `10.4086/toc.2013.v009a015` / `X-uniform` / `almost k-wise independent` `2015..2026` — zero prior resolutions of §6 p. 574 $\mu' = \mu''$.

---

## 6. Disclosed Residuals & Limitations

1. **Unreachable / rate-limited / anti-bot sources (never bypassed):** `IACR ePrint 2021/507` (`10.1007/978-3-030-84259-8_16`, Liu–Tessaro–Vaikuntanathan *CRYPTO 2021*; returned `5,217` B HTML page, deleted immediately); `OpenAlex` (daily `429`); `GitHub Issues` (`403` unauth rate limit, G2 got `1/0/5/173` clean); `S2` `rand12` (`404`); `DBLP` (Anubis PoW), `ECCC` (`TR11-049`, maintenance), `MathSciNet`, `Google Scholar`; broad `ZN` (`2,572`/`759`) and `LTS` (`227`) noise tails.
