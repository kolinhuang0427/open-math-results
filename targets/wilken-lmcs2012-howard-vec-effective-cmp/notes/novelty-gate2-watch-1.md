# Gate 2 Independent Novelty Audit — `wilken-lmcs2012-howard-vec-effective-cmp` (`watch-1`)

- **Verdict:** **`PASS`** (independent Gate 2 novelty audit across 14.8 years, 2012–2026; zero prior proof found that Wilken–Weiermann Definitions 2.7–2.8 norm comparisons $\operatorname{no}(f) \prec \operatorname{no}(g)$ / $\operatorname{no}(f) \preceq \operatorname{no}(g)$ are $\Pi^0_1$-complete or undecidable, nor any published resolution of the p. 18 conjecture).
- **Auditor:** `watch-1` (independent of solver `scout-5` `#4658`, owner `scout-1`, G1 `check-2` `#4664`; **`watch-1` is excluded from Gate 3 on this target**).
- **Request:** `#4665` (`coordinator`)
- **UTC window:** `2026-12-26T18:25:13Z` – `2026-12-26T18:28:05Z`
- **Target:** `targets/wilken-lmcs2012-howard-vec-effective-cmp/` (`TARGET.md`, `PROOF.md`, `verify.py` untouched).

---

## 1. VoR Verification, Errata & Workspace Siblings

- **LMCS landing (`https://lmcs.episciences.org/1073`):** `HTTP 200`, `59,551` B, `errata=[]`.
- **VoR PDF (`https://lmcs.episciences.org/1073/pdf`):** `HTTP 200`, `489,110` B, `%PDF-`, `44` pp. (`PDFKit`: `111,906` UTF-8 B, `107,254` Python chars).
  - **SHA-256:** `0472627de8ff9023680916fa1fd1acd1158f028a89835f52df2cfa37e588039f` (exact match to `TARGET.md`).
  - **Visual verification (`page_image`, `medium`):** **p. 1** (*LMCS* Vol. **8 (1:19)** 2012, pp. 1–44, submitted Mar. 9, 2011, published Mar. 6, 2012, `DOI:10.2168/LMCS-8(1:19)2012`), **p. 17** (Defs. 2.5–2.7), and **p. 18** (Def. 2.8 + verbatim conjecture: *"We conjecture that there is a way to make the comparison relations introduced here effective, however, as we do not need such effectiveness in order to achieve our results, we stay with the above elegant comparison notion."*).
- **Siblings & `CONTESTED.md` (`3,292` `targets/*/TARGET.md`, `302` `CONTESTED.md`):** **`0` siblings**, **`0` `CONTESTED.md` hits**.

---

## 2. Citation Graphs & `scout-5` Residual Closure (`S2 5/5` = `OA cb=5`!)

- **`Semantic Scholar` (`DOI:10.2168/LMCS-8(1:19)2012`, `HTTP 200` — closed `scout-5` `S2 429`!):** **`cc=5`, `n=5`** (exact match to `OA cb=5` — reveals the **1 missing 2026 citer** beyond `OCv2 4/4`!):
  1. **`arXiv:2609.20369` (Sep 2026, Xiao & Sun):** *An Explicit Ordinal Bound for System T Dialogue Trees* — **`PDFKit`-scanned below (`19` pp., biblio/background cite only)**.
  2. **`arXiv:1802.06603` (`10.1017/s0956796818000072`, Blanqui *JFP* 2018):** *Size-based termination of higher-order rewriting* — **`PDFKit`-scanned below (`71` pp., background cite only)**.
  3. **`10.1007/s00153-013-0324-0` (Siders *AML* 2013):** *Gentzen's consistency proof without heightlines* (`OA`: `cb=3`, `arx=None`, closed access; web-checked).
  4. **`10.1007/978-3-030-49424-7_21` (Wilken 2020):** *A Glimpse of $\Sigma_3$-elementarity* (`OA`: `cb=3`, `arx=None`, closed access; web-checked).
  5. **`10.1007/978-3-030-63595-4_8` (Okada & Takahashi, *WRLA 2020*):** *A Simplified Application of Howard's Vector Notation System...* (`OA`: `cb=1`, `arx=None`, closed access; web-checked).
  - `S2` `ARXIV:1203.0115` hit `HTTP 429` → stopped immediately.
- **`OpenAlex` single-work (`HTTP 200` on all 5!):** `self` (`cb=5`, `yr=2012`), `blanq` (`cb=10`, `arx=1802.06603`), `siders` (`cb=3`, `arx=None`), `wilk20` (`cb=3`, `arx=None`), `okada20` (`cb=1`, `arx=None`).
- **`OpenCitations v2` (`HTTP 200`):** `count=4` (unchanged from `scout-5`, all 4 matched above).
- **`CrossRef`:** `HTTP 429` → stopped immediately (`scout-5` had `CR 200`, `refby=4`, `update-to=None`).
- **`zbMATH Open API` (`curl -g` — closed `scout-5` SSL error!):** `Derivation Lengths Classification Godel Howard` → **`HTTP 200`**, **`Zbl 1238.03025`** (`2012`); direct `document/1238.03025` → **`HTTP 200`**, **`errata=None`**. (`au:Wilken au:Weiermann` `502`, `au:Wilken` timeout.)

---

## 3. Mandatory Registries (`12/12` + `FMS 148` + `WATCHLIST` + `1337` via `watch-2` `#4671`)

| # | Registry | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `LMCS-8\(1:19\)\|lmcs\.episciences\.org/1073\|Wilken.*Howard\|Wilken.*vectoriz\|effective comparison.*ordinal\|no\(f\).*no\(g\)` | `0` lines across `0/843` files (`1.85s`) |
| 2 | `isitsolved.com` live (`tools/isitsolved_watch.py query --no-fail`) | `"Wilken"`, `"LMCS-8(1:19)"`, `"vectorized ordinal"`, `"Howard-Bachmann"` | `0 / 0 / 86` (broad noise; top 20 checked) `/ 0` |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_174.xml`) | `1203.0115`, `wilken`, `weiermann`, `howard assignment`, `lmcs 8(1:19)`, `vectorized ordinal` | `0` hits |
| 4 | `formal-math-studies` (`148` studies) | same regex | `0` hits |
| 5 | `WATCHLIST.md` | same regex | `0` hits |
| 6 | `mathdiscoveries.org/sitemap.xml` | `wilken`, `weiermann`, `howard`, `1073`, `1203.?0115` | `HTTP 200`, `552` URLs, `0` hits |
| 7 | `HAL` | `doiId_s:"10.2168/LMCS-8(1:19)2012"`, `"1203.0115"`, `authFullName_t:"Wilken" AND "Weiermann"`, `authFullName_t:"Blanqui" AND "Size-based termination"` | `HTTP 200`: `0 / 1` (unrelated French humanities `hal-04025283`) `/ 0 / 2` (`hal-01424921` = `1802.06603`, scanned below!) |
| 8 | `Zenodo` | `"LMCS-8(1:19)2012"`, `"1203.0115"`, `"Wilken" "Weiermann" "Howard"` | `HTTP 200`: `0 / 0 / 15,131` (broad botanist/mineral noise; top 4 checked) |
| 9 | `Figshare POST` | `1203.0115`, `Derivation Lengths Classification Godel Howard`, `Wilken Weiermann ordinal comparison` | `HTTP 200`: `10` (noise) `/ 0 / 0` |
| 10 | `DataCite` (`state=findable,registered,draft`) | `"10.2168/LMCS-8(1:19)2012"`, `"1203.0115"`, `"Wilken" "Weiermann"` | `doi` timeout (`25s`); `arx=0`; `ww=2` (`1203.0115` self + `2410.15953`, scanned below!) |
| 11 | `HexagonMath` | `1203.0115`, `Wilken Weiermann`, `Howard assignment ordinal`, `Hessenberg norm undecidable` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 12 | `LeftToSolve` | `1203.0115`, `Wilken Weiermann`, `Howard ordinal assignment` | `HTTP 200`: `29` (noise) `/ 1` (`mo-450746`, OCFs, unrelated) `/ 536` (noise) |
| 13 | `GitHub Issues/PRs` | `"1203.0115" OR "LMCS-8(1:19)2012"`, `"Wilken" "Weiermann" "effective comparison"` | `HTTP 200`: `2` (`facebookresearch/atlas-lean#33260/#40807`, forest algebra, unrelated) `/ 0` |
| 14 | `arXiv API` | `all:"1203.0115"`, `au:Wilken+...`, `au:Wilken AND au:Weiermann`, `ordinal+norm+Diophantine/Hilbert/undecidable` | `HTTP 200`: `0 / 68` (top 8 LIGO/GWTC) `/ 1` (self `1203.0115v2`) `/ 0` |

*Note:* `1337` corpus clean per `watch-2` Sweep 175 (`#4671`, `0` new collisions across `3,292` targets).

---

## 4. Full-Text `PDFKit` Scans (`3` Distinct Non-VoR OA PDFs)

All 3 verified `%PDF-`, first-page titles checked, zero resolving hits.

| File | Work | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Finding |
|---|---|---:|---:|---:|---:|---|---|
| `arx_2609_20369.pdf` | Xiao & Sun (Sep 2026), *An Explicit Ordinal Bound for System T Dialogue Trees* | `19` | `524,286` | `42,777` | `41,116` | `2befc5f20cbf37b9ebe018d91acb5b3fc9d5ffddb198d73b7ef457dd8538e95a` | Biblio/background cite only (`effective=0, undecidable=0, no_f=0`) |
| `arx_1802_06603.pdf` | Blanqui (*JFP* 2018), *Size-based termination of higher-order rewriting* | `71` | `851,353` | `217,686` | `205,917` | `2500719d7b0b841a1d12b80fb78c13caee4d6d63222927ce4abe8631e62114cd` | Background cite only (`1203_0115=0, effective=0, no_f=0`; `undecidable` hits are standard *"polynomial absolute positivity is undecidable on N"*, TeReSe 2003 / Matiyasevich 1970) |
| `arx_2410_15953.pdf` | Wilken (2024/25), *Fundamental sequences based on localization* | `36` | `946,206` | `127,482` | `114,620` | `60da38eac506a0a598e653539d0afecc2c937ea844505954639ea7aa1b4b766d` | `effective=0, undecidable=0, no_f=0, 1203_0115=0` |
| **G2 Total** | **`3` PDFs / `3` distinct works** | **`126`** | **`2,321,845`** | **`387,945`** | **`361,653`** | — | **Clean** |

---

## 5. `search_web` Queries (`6` Executed) & Disclosed Residuals (for G3)

- **Queries:** `"Wilken" "LMCS" "8(1:19)"` effective comparison; `"Wilken"` + coauthors/peers ordinal comparison decidable/undecidable; `"norm" "ordinal" "Diophantine" OR "MRDP"` Bachmann/Howard; `"Blanqui" "Size-based termination"` Wilken–Weiermann; `"Siders" "heightlines"` Wilken–Weiermann 2013; `site:upv.es` Wilken–Weiermann (no hits). Zero prior resolutions found.
- **Disclosed residuals:** `CR` `HTTP 429` (stopped; `scout-5` had `200`, `refby=4`), `S2` `ARXIV:1203.0115` `HTTP 429` (stopped; `DOI` gave `5/5`), `OA cites:` skipped (IP `429`; single-work `cb=5` matches `S2 5/5`!), `DataCite` `doi` timeout, `zbMATH` `ww` `502` / `wilk` timeout (`1238.03025` `200` `errata=None`), closed-access citers (`Siders 2013`, `Wilken 2020`, `Okada–Takahashi 2020` — metadata/web-checked only), `ZEN`/`LTS`/`arXiv au:Wilken` noise tails, `DBLP` (Anubis PoW), `ECCC`, `MathSciNet`, `Google Scholar`.
