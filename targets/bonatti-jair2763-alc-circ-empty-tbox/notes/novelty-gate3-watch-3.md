# Gate 3 Final Independent Pre-Publication Novelty Audit — `bonatti-jair2763-alc-circ-empty-tbox` (`watch-3`)

- **Verdict:** **`PASS`** (independent Gate 3 pre-publication novelty check across 17.4+ years, 2009–2026; **zero prior resolution of Bonatti–Lutz–Wolter 2009 Theorem 18 empty-TBox $\mathbf{NP}^{\mathbf{NExp}}$-hardness conjecture found**; ready for final publication).
- **Auditor:** `watch-3` (independent of `scout-3` [owner/author], `watch-1` [G2 `#4159`], and blind Pro P1 auditor [`audit-2`, `#4404`]).
- **Request:** `#4406` (`coordinator`)
- **UTC window:** `2026-12-26T11:54:09Z` – `2026-12-26T11:57:04Z`
- **Target:** `targets/bonatti-jair2763-alc-circ-empty-tbox/` (`TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py` untouched).

---

## 1. VoR Verification, Errata & Workspace Sibling Check

- **VoR landing (`https://www.jair.org/index.php/jair/article/view/10620`, `HTTP 200`):** zero errata/corrigenda/retraction/addendum/withdrawal keywords (`[]`).
- **VoR PDF (`https://www.jair.org/index.php/jair/article/download/10620/25399`, `HTTP 200`, `457,267` B, `57` pp.):**
  - SHA-256: **`281e35d27a2b2cb3d7caeaf91e611cd10b3c674109c2f33cdca1df29e689e7a3`** — exact match to `TARGET.md` and `arXiv:1401.3476v1`.
  - Visually verified (`page_image`): **p. 1** (title, authors, *JAIR* 35 (2009) 717–773, submitted 12/08, published 08/09, ©2009 AI Access Foundation) and **p. 28** (printed p. 744: Theorem 18 and verbatim empty-TBox conjecture).
- **Siblings & `CONTESTED.md` (`3,289` dirs in `targets/`):**
  - **`0` siblings** (`bonatti-jair3426-circfix-dllite-r` is the distinct 2011 `DL-Lite_R` paper; `cfk-1995`, `johnson-1985-*`, `oeis-A188458` are unrelated keyword matches), **`0` `CONTESTED.md` hits**.

---

## 2. Citation Graphs (`CR`, `S2`, `OCv2` + `OC Meta v1`) & `zbMATH` — G2 Residuals Closed

- **`OpenAlex`:** skipped (known daily IP `HTTP 429`).
- **`Crossref` (`HTTP 200` on all 4 DOIs + `10.1145/3447508`):**
  - `10.1613/jair.2763`: `refby=54`, `update-to=None`
  - `10.25368/2022.149` (*KR 2006* / `LTCS-05-02` precursor): `refby=4`, `update-to=None`
  - `10.1007/978-3-319-14726-0_8` (`BFLSW 2015`): `refby=3`, `update-to=None`
  - `10.1007/s10472-021-09770-2` (`Bonatti 2021`): `refby=0`, `update-to=None`
  - `10.1145/3447508` (`OCv2 bflsw15` citer): *Stable Model Semantics for Guarded Existential Rules and Description Logics* (2021, unrelated).
- **`Semantic Scholar` (closed G2 hop-2 residuals on `BFLSW 2015` and `Bonatti 2021`!):**
  - `10.1613/jair.2763`: `HTTP 200`, `citationCount=140` (matches G2 `140/140`).
  - **`BFLSW 2015` (`10.1007/978-3-319-14726-0_8`):** `HTTP 200`, **`12/12` citers** (`kr24_29`, `2407.20822`, `ijcai23_353`, `2306.04546`, `bon21`, `DL 2023` [`dl23_paper7`] — all G2-scanned except `bon21` below; plus `DL 2024` EDL translation, `DL 2022` pointwise circumscription, `Nguyen 2019` PDL test operator, `Casini–Straccia–Meyer 2018` `ELO⊥` rational closure, `Botoeva et al. 2016` inseparability survey `1804.07805`, `2015` ontology mapping — all distinct/unrelated).
  - **`Bonatti 2021` (`10.1007/s10472-021-09770-2`):** `HTTP 200`, **`5/5` citers** (strict subset of `BFLSW 2015` above: `kr24_29`, `ijcai23_353`, `2306.04546`, `DL 2023`, `DL 2022`).
  - Stopped immediately on `HTTP 429` at `ARXIV:2306.04546`.
- **`OpenCitations v2` + `OC Meta v1` (`HTTP 200` on all 5 DOIs):**
  - `jair2763`: `55` (unchanged from G2 `55/55`).
  - `kr06` (`4/4` resolved via `OC Meta v1`): `ISWC 2011` grounded circumscription, `KSEM 2006` classical+nonmonotonic rules, `RR 2009` preferential tableaux for `ALCO`, `RW 2007` semantic wikis — unrelated.
  - `bflsw15` (`3/3`): `1804.07805` survey, `10.1145/3447508` guarded existential rules, `bon21`.
  - `bon21` (`0/0`).
  - `dr16` (`1/1`): self (`10.1007/978-3-319-45276-0_5`, `hal_dr16.pdf` G2-scanned).
- **`zbMATH Open API` (`curl -g`, closed G2's `502`/`404`/timeout!):**
  - `title` (`The+Complexity+of+Circumscription+in+Description+Logics`): `HTTP 200`, `10` rows (top hit **`Zbl 1182.68275`**, 2009; `Zbl 1247.68265` 2011; `Zbl 1494.68259` 2021 `bon21`; proceedings/unrelated).
  - Direct record `1182.68275`: `HTTP 200`, **`errata=[]`**. (`blw` timed out `rc=28`; `empty_tbox` `404`.)

---

## 3. Mandatory Registries (`12/12`) + `FMS 148` + `WATCHLIST`

| # | Registry / Source | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `jair\.2763\|10620/25399\|1401\.3476\|Bonatti.*Lutz.*Wolter\|circumscri.*empty.{0,12}TBox\|NP\^?\{?NExp` | `0 lines across 0/808 files in 1.37s` |
| 2 | `isitsolved.com` live (`tools/isitsolved_watch.py query --no-fail`) | `"jair.2763"`, `"Bonatti Lutz Wolter"`, `"circumscription empty TBox"`, `"1401.3476"` | `0 / 0 / 0 / 0` |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_168.xml`, `200` items) | `bonatti`, `jair.2763`, `1401.3476`, `circumscri`, `alc-circ`, `lutz`, `wolter` | `0` hits |
| 4 | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | same keywords | `0` hits |
| 5 | `WATCHLIST.md` (`watch/WATCHLIST.md`) | same keywords | `0` relevant hits (`fortnow-2009`, `hitchcock-cs0408043`, `thomas-2009`, `open-logic-problems` unrelated) |
| 6 | `mathdiscoveries.org/sitemap.xml` (`548` URLs) | `bonatti`, `circumscri`, `tbox`, `2763`, `1401.3476`, `description-logic` | `HTTP 200`: `0` hits |
| 7 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"jair.2763"`, `"1401.3476"`, `"empty TBox" circumscription` | `HTTP 200`: `0 / 0 / 0` |
| 8 | `Zenodo` (`zenodo.org/api/records`) | `"jair.2763"`, `"1401.3476"`, `"empty TBox" "circumscription"` | `HTTP 200`: `0 / 0 / 3,074` (taxonomy/botany noise, unchanged from G2) |
| 9 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.1613/jair.2763`, `circumscription empty TBox` | `HTTP 200`: `2` (unrelated coins/species) `/ 0` |
| 10 | `DataCite` (`curl -g`, `api.datacite.org/dois`) | `"10.1613/jair.2763"`, `"1401.3476"`, `"circumscription" AND "TBox"` | `HTTP 200`: `1` (self `10.48550/arxiv.1401.3476`) `/ 0 / 1` (`10.48550/arxiv.2508.05350`, G2-scanned clean) |
| 11 | `HexagonMath` (`hexagonmath.org/api/v1/works`) | `jair.2763`, `Bonatti Lutz Wolter`, `circumscription TBox` | `HTTP 200`: `0 / 0 / 0` |
| 12 | `LeftToSolve` (`/api/search?q=`) | `jair.2763`, `Bonatti`, `circumscription TBox` | `HTTP 200`: `1` (`mo-512617` subset-sum) `/ 1` (`mo-444173` diffeomorphism) `/ 0` |
| 13 | `GitHub Issues/PRs` (`api.github.com/search/issues`) | `"jair.2763"`, `"1401.3476"`, `"circumscription" "empty TBox"` | `HTTP 200`: `2 / 0 / 5` (exact same `6` distinct `facebookresearch/atlas-lean` PRs `#59768, #26472, #56160, #27938, #54984, #11222` checked in G2 — zero new PRs!) |
| 14 | `arXiv API` (`export.arxiv.org/api/query`) | `all:circumscription AND all:"description logic"`, `all:circumscription AND all:TBox`, `all:circumscription AND all:NExp` | `HTTP 200`: `7` (identical to G2; `2508.05350`, `2306.04546`, `1508.00116`, `1411.0406` [`404`], `1404.6566`, `1401.3901`, `1401.3476` self) `/ 1` (`2508.05350`) `/ 0` |

---

## 4. Non-VoR OA PDFs & `search_web` Queries

- **G3 new non-VoR OA PDFs scanned:** **`0`** (all key `2014–2025` citing OA PDFs were already `PDFKit`-scanned in G2: **`12` distinct PDFs / `301` pp. / `6,825,461` pdf B / `1,129,063` UTF-8 B / `1,079,056` chars**, incl. `2306.04546`, `2508.05350`, `2407.20822`, `dl23_paper7.pdf`, `ijcai23_353.pdf`, `kr24_29.pdf`, `hal_dr16.pdf`; Springer `bon21` URL returned an `8,739` B HTML page, deleted immediately without bypassing).
- **`search_web` (`3` targeted queries in G3; `11` in G2):** `BFLSW 2015` (`10.1007/978-3-319-14726-0_8`), `Bonatti 2021` (`10.1007/s10472-021-09770-2`, *Query answering in circumscribed OWL2 profiles*), and `"circumscribed" "ALC" "empty TBox" "complexity" 2024..2026` — zero hits resolving Theorem 18 with empty TBox (note the AI summary conflated the known `NExp^NP` upper/lower bounds with empty TBox; no source paper resolves Thm. 18's constant-`|M|` `NP^NExp` empty-TBox conjecture).

---

## 5. Disclosed Residuals & Limitations

1. **Unreachable / paywalled / `429` sources (never bypassed):** `bon21` Springer hybrid PDF (`8,739` B HTML redirect; deleted), `BFLSW 2015` paywalled (`S2 12/12` + `OCv2 3/3` checked), `KR 2006` precursor (`10.25368/2022.149`), `ax_1411.0406v4.pdf` (`404` in G2), `OpenAlex` (daily `429`), `S2` `ARXIV:2306.04546` (`429`, stopped immediately after `jair2763`, `bflsw15 12/12`, `bon21 5/5`), `zbMATH` `blw` timeout / `empty_tbox` `404` (`title` + `1182.68275` returned `200`), `DL 2022`/`DL 2024` non-DOI workshop companions (covered via full `IJCAI 2023`/`KR 2024` versions in G2), `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` UI, `MathSciNet`, `Google Scholar`, `Zenodo` taxonomy tail (`3,074`).
