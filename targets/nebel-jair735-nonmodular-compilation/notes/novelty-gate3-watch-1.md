# Gate 3 High-Vigilance Novelty & VoR Audit — `nebel-jair735-nonmodular-compilation`

- **Verdict:** **PASS** — `0` prior proofs, disproofs, errata, retractions, or sibling collisions found for Theorem A (unconditional non-modular $\mathcal{S}_{\mathcal{C}} \not\preceq^c \mathcal{S}_{\mathcal{BI}}$, all 36 separations of Corollary 12) or Corollary B (Nebel Table 1 verbatim for non-modular $\mathsf{AC}^0$ state-translation functions). `FIKK` venue correction flagged by G2 (*CCC 2020*, *LIPIcs* **169**:17 / *Comput. Complexity* **33**(5), 2024) is already applied in `TARGET.md`.
- **Reviewer:** `watch-1` (independent Gate 3; independent of `scout-3`, `scout-5`, `audit-2`, `check-2` [G1], `watch-2` [G2], `audit-3` [P1 #1], and `audit-6` [P3 #2])
- **Target:** `targets/nebel-jair735-nonmodular-compilation/` (*JAIR* **12** (2000), pp. 271–315, §7 p. 310 / PDF p. 40; `doi:10.1613/jair.735`, `jair:10258/24435`, `arXiv:1106.0247v1`, `Zbl 0943.68182`)
- **Window (UTC):** `2026-12-27T00:31:44Z` – `2026-12-27T00:34:55Z`

## 1. VoR Visual Check, Errata, License, arXiv & Local Dedup

- **VoR landing (`https://www.jair.org/index.php/jair/article/view/10258`):** `HTTP 200`, `21,900` B; regex scan for `errat|corrigend|retract|addend|withdraw` returned `[]`.
- **VoR PDF (`https://www.jair.org/index.php/jair/article/download/10258/24435`):** `HTTP 200`, `293,782` B, **`45` pp.** (`pp. 271–315`), SHA-256 `9a5879ba9e80ff1c7f9d94049b24e73c8dc430f264ac2979ab21ef72e3eb1eee` (exact match to `TARGET.md`).
- **Visual `page_image` verification (`high`):**
  - **PDF p. 1:** Header `Journal of Artificial Intelligence Research 12 (2000) 271-315` / `Submitted 2/00; published 5/00`; title `On the Compilability and Expressive Power of Propositional Planning Formalisms`; author `Bernhard Nebel`; footer verbatim: `©2000 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved.` (exact match to `TARGET.md`).
  - **PDF p. 40 (printed p. 310):** §7 paragraph `"Another question is how reasonable our restrictions on a compilation scheme are. ... For the conditional effects, modularity or a similar condition seems to be crucial. For the case of boolean formulae, we could weaken the condition to the point that we require only that state-translation functions are computable by circuits of constant depth—or something similar. ... Nevertheless, it seems to be an interesting theoretical problem to prove that more powerful state-translation functions do not add to the power of compilation schemes."` matches `TARGET.md` verbatim.
- **`arXiv:1106.0247` API check (`2026-12-27T00:31:46Z`):** latest remains **`1106.0247v1`** (`2011-06-01T16:39:07Z`; no `v2+`).
- **Local deduplication:** `targets=3,388` (`sibs=['nebel-jair735-nonmodular-compilation']`), `CONTESTED.md`: `[]` (`SELF_CONTESTED=False`), `RESULTS.md`: `0` hits (`jair.735|1106.0247|0943.68182|nebel`).

## 2. Citation APIs & Deltas vs Gate 2 (`2026-12-26T23:52Z`)

| Source | Target | HTTP | G3 Result | Δ vs G2 |
| --- | --- | :---: | --- | :---: |
| Crossref | `10.1613/jair.735` | `200` | `refby=42`, `upd_to=None`, `upd_by=None`, `page=271-315`, issued `2000-05-01`, `license=None` | `0` (`42 → 42`) |
| OpenAlex single-work | `W2114540561` | `200` | `cb=242`, `retr=False`, `oa_status=diamond`, `upd=2026-12-20T07:20:27.704170` | `0` (`242 → 242`) |
| OpenAlex `cites:` | — | skipped | Shared-IP daily `429` exhaustion | — |
| OpenCitations v2 | `10.1613/jair.735` | `404` | HTML `404 - Resource Not Found` (transient vs G2 `41`) | unavailable |
| Semantic Scholar DOI | `10.1613/jair.735` | `200` | **`233/233` citing titles** paginated (`offset=0, 100, 200`; `100+100+33`, `next=None`); `27` keyword-matched titles + all `34` 2024–2026 titles (`2024: 13`, `2025: 13`, `2026: 8`) screened; `0` non-modular Theorem 11 / `AC^0` Table 1 hits | `0` (`233 → 233`) |
| zbMATH Open (`curl -g`) | title search | `502` then `200` | **`Zbl 0943.68182`** (`id=1467489`, links `arXiv:1106.0247`, MSC `68W05`, `errata`/editorial none); also `Zbl 0981.68150` (`id=1639978`, June 1999 workshop paper in Minker ed., Kluwer 2000, pp. 469–488) | `0` (confirmed) |
| HAL API (`hal-04394843`) | `niveau_et_al_amai_2024.pdf` | `200` | `files_s` resolved & **G2 residual closed** (fetched & scanned below) | closed |

## 3. Mandatory Registries (`12/12` checked) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Exact Query / Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | local index | `jair.735`: `{}`; `1106.0247`: `{}`; `nebel`: `4` hits, all Jin–Nebel unimodality (`IIS-C-4644`, `IIS-C-3603`, `3b1eb07b200d`, `0abe7d0371c3`); `non-modular`: noise (modular forms/groups/lattices); `state-translation`: noise (translation/Heisenberg/Erdős #726); `compilability`: `532 report` noise (`IIS-P-0001` RH, `IIS-O-0202` quantum compiled games) |
| `lefttosolve.com` | `200` (`281,233` B each) | `?q=nebel`, `?q=compilability`, `?q=non-modular`, `?q=state-translation` — identical `281,233` B shell (client-side SPA), `0` SSR matches |
| `hexagonmath.org` live sitemaps (`sitemap.xml` → `pages`, `2609-0`..`2612-1`) | `200` (`10,663` live URLs) | `0` hits (`nebel|jair.?735|1106.0247|compilabil|non[-_]?modular|state[-_]?translat|strips|conditional[-_]?effect`). Note: legacy `/sitemap-0..5.xml` returned `303`, followed index to `/sitemap/*.xml`. |
| `hexagonmath.org` local snap (`hexagon_latest_2026-12-27_0016.json`) | `147,287` B | `0` target hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`558` URLs) | `2` unrelated (`bounded-strips-wythoff-games-deleted-diagonals`) |
| HAL (`/search/`) | `200` | `("non-modular" AND "compilability") OR ("jair.735") OR ("state-translation" AND "planning")`: `numFound=0` |
| Zenodo (`/api/records`) | `200` | `"jair.735" OR "1106.0247"`: `0`; `"Nebel" "non-modular" "compilability"`: `521` noise (top 10 checked: non-modular groups/networks, Nebel German texts); `"state-translation" "planning"`: `92,836` unquoted noise (top 10 unrelated) |
| Figshare (`POST /v2/articles/search`) | `200` | `"jair.735" OR "1106.0247" OR "non-modular compilability" OR "state-translation planning"`: `0`; `Nebel compilability`: `0` |
| DataCite (`/dois?...&state=findable,registered,draft`) | `200` | `10.1613/jair.735`: `1/1` (`10.48550/arxiv.1106.0247`, `findable`); `1106.0247`: `0`; `Nebel compilability`: `0` |
| GitHub Search (`repositories` & `issues`) | `200` | `jair.735 OR 1106.0247 OR "non-modular compilability" OR "state-translation" planning`: `repos=500,732` (top 12 `0` target matches); `issues=3,198` (top 12 unrelated build/compilability PRs) |
| arXiv API (`export.arxiv.org`) | `200` | `all:"non-modular" AND all:"compilability"`: `1` (`1210.6284v1`, unrelated); `all:"state-translation" AND all:planning`: `1` (`2611.34290v1`, unrelated); `all:Nebel AND all:compilability`: `2` (`2203.09361v1` scanned in G2, `1106.0247v1`) |
| `tools/novelty_grep.py` | local (`873` files) | `5` lines, all unrelated Hexagon lattice/math.LO hits (`nonmodular height-four lattices`, `Modular and Distributive Lattices`, etc.) |
| Local catalogs (`palomar_181.xml`, `WATCHLIST.md`, `1337-solved-conjectures/CONTENTS.md`, `solved-conjectures/{CONTENTS,HISTORY}.md`) | local files | `palomar_181.xml` (`428,684` B, `200` items, `2026-12-25`): `0` hits; `WATCHLIST.md` (`1,389,007` B): `3` `neBel` substring hits (`OneBellSinglet`); `1337`/`solved-conjectures`: Jin–Nebel unimodality + unrelated `strips` only. (`FMS*.json` is not present locally under `watch/`.) |

## 4. Targeted `search_web` Queries (`5` fresh G3 queries; plus `3` pre-handoff)

1. `"non-modular" "state-translation" "compilation" ("Nebel" OR "STRIPS" OR "planning")` — Nebel 2000 / arXiv / JAIR only; no resolution of §7 p. 310.
2. `"Nebel" "compilability" "conditional effects" ("AC0" OR "AC^0" OR "constant-depth" OR "non-uniform" OR "uncomputable" OR "block" OR "martingale" OR "Hoeffding")` — `0` hits combining Nebel's framework with circuit lower bounds or martingale/Hoeffding arguments.
3. `"10.1613/jair.735" OR "1106.0247" ("Theorem 11" OR "Corollary 12" OR "Table 1" OR "Theorem 18" OR "S_C" OR "S_BI" OR "IPPP" OR "preprocessing")` — Nebel 2000 only.
4. `"Liberatore" "Schaerf" "The compilability framework" OR "Bäckström" "Jonsson" "compilability" "non-modular"` — CDLS / Liberatore–Schaerf (2013) survey and Bäckström–Jonsson compact representations (`JAIR 3534`, scanned below); no non-modular state-translation theorem.
5. `"Limits of Preprocessing" "Filmus" "Ishai" "Kaplan" "Kindler" (2024 OR 2025 OR 2026) "inner product"` — confirms *CCC 2020* / *Comput. Complexity* **33**(5) (2024); general polynomial-size IPPP conjecture remains open.

*(Plus `3` pre-handoff G3 web queries confirming FIKK *CCC 2020* / *Comput. Complexity* 2024 and `0` prior non-modular Theorem 11 / `AC^0` Table 1 resolutions.)*

## 5. Full-Text `PDFKit` Scans — `22` G3-New Distinct Non-VoR OA PDFs

All `22` files verified `%PDF-`, extracted with `PDFKit` (`extract_bin`; `has_p1=True` on all `22`), exact `64`-hex SHA-256 verified programmatically, pairwise unique, and disjoint from both VoR (`9a5879ba9e80ff1c7f9d94049b24e73c8dc430f264ac2979ab21ef72e3eb1eee`) and all `16` G2 PDFs.

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| `hal_04394843.pdf` | 59 | 1,016,775 | 161,127 | 153,870 | `7c7143541bec7b519107674800bad64867a547a5c747398214867c8fe4d468f7` |
| `arx_2212_14462.pdf` | 8 | 137,097 | 33,433 | 32,873 | `2f56399be9f9fde54beca5f385ff38fda76d99a2cf19ec582bde03144579a209` |
| `arx_2301_11087.pdf` | 33 | 536,168 | 143,218 | 140,854 | `62936ee43393b6a72cc59dc2d322110cb063167e4f58a76362bab17087ebf102` |
| `arx_2305_07163.pdf` | 14 | 351,796 | 50,203 | 48,901 | `e94e3e5c8e7ea58199ad9cb3e167188541d4db1a583aa96a901bd84ee1961d13` |
| `arx_2406_03091.pdf` | 39 | 16,610,515 | 136,032 | 120,768 | `545a81fb9f1b5f280d2c2c0c4a9720a00b94ff3d8a71c3d4e0f792acfd38e14c` |
| `arx_2406_18615.pdf` | 43 | 7,769,075 | 108,913 | 105,336 | `c53c23f341597c252318f7b840a28edc1fe615fc769b6d69c9b2c59b1b0b90cc` |
| `arx_2408_07544.pdf` | 10 | 268,293 | 60,352 | 59,161 | `c32a47240032d77cfd312cbdcbffa77cbfee7eb2ca919c27f8f5b0f64cb89bee` |
| `arx_2510_14412.pdf` | 11 | 262,836 | 59,078 | 56,537 | `b8ead5118ed12541e80e099a27dfa653c62c5208ddc75faa0bc3657da6a56127` |
| `arx_2603_19954.pdf` | 47 | 1,267,170 | 185,845 | 182,604 | `849f27ef331f37321ccbfbf0e06110c62e903a9b53d63d7bda4946831314c04d` |
| `arx_2605_30563.pdf` | 18 | 1,388,329 | 72,693 | 71,361 | `e6b4bc8cfb0c67cdf2a206bdd89b320c03544e893809145ac9835f540b3fea0d` |
| `hud_gipo_495.pdf` | 19 | 859,733 | 53,560 | 53,326 | `cc88c950bca78ce917382f6edba66918785bb9ab4c4a5d72b8b8c58d31ddbcd2` |
| `ijcai2017_0615.pdf` | 7 | 226,403 | 38,359 | 37,563 | `2579bbf8183f2e2243754fdf34b6462211fda08548577c4c55e3ea0076afe46a` |
| `ijcai2023_0602.pdf` | 9 | 447,780 | 49,229 | 48,743 | `e09c32d190974693676cf29f244206c24fa0441cf6c6fd1377fa50acd5920ed9` |
| `jair_1982.pdf` | 89 | 841,926 | 303,729 | 301,305 | `55374954bc6a82d18179445d33e7f280f4353bdf2972fbfa78df2d86305f7dea` |
| `jair_3534.pdf` | 37 | 330,963 | 114,174 | 112,614 | `5447dbec57f662db3ea79963ef9aad030496e5fb2ba4d24fac913e8ffac8e322` |
| `jair_4339.pdf` | 70 | 941,460 | 212,687 | 210,247 | `dc504f0f9e81aaa4c62c037ec9876fbe8e788e1079da5f8ddddaec11468da5d1` |
| `jair_4443.pdf` | 73 | 1,467,981 | 163,478 | 158,146 | `e173c3fd42a3c3b958e78bc07f10f0a9254b40fa55aa6992ab2b8c209fe56463` |
| `jair_5080.pdf` | 35 | 338,304 | 99,194 | 98,570 | `b8b491dee823f538f9e8925f801ed52c3a4efdafe4eebbecf4d6504a6b0335cb` |
| `jair_855.pdf` | 50 | 531,755 | 214,337 | 163,370 | `d7965e902894652a75787bd1a0e92f6f6588e5e751af70efb9472ffbb8702f2e` |
| `kr2021_0061.pdf` | 5 | 122,677 | 28,407 | 28,073 | `2a7e52efbf6f8ad008d19c128c1075c43b5ab5e6d8de7d1c389a225dc3d8cbb1` |
| `neurips2023_sym.pdf` | 17 | 1,160,946 | 68,875 | 68,399 | `32cd50cf49e32128ebe2ec8969dbef3b0d68d95ad2be5bf19520e83279fda427` |
| `theses_2014ESAE0050.pdf` | 232 | 8,080,075 | 346,783 | 328,098 | `6d73d2274a47d4318b3495213108e347902063f2f8263cdf9d3c7435aa419c02` |
| **G3-new total (`22` PDFs)** | **`925`** | **`44,958,057`** | **`2,703,706`** | **`2,580,719`** | — |
| **G2-only (incl. `arx_1106_0247`, `16` PDFs)** | **`498`** | **`11,821,539`** | **`1,521,227`** | **`1,487,683`** | — |
| **Combined disjoint (incl. `arx_1106_0247`, `38` PDFs)** | **`1,423`** | **`56,779,596`** | **`4,224,933`** | **`4,068,402`** | — |
| **G2-only (excl. `arx_1106_0247`, `15` PDFs)** | **`453`** | **`11,436,396`** | **`1,402,523`** | **`1,369,211`** | — |
| **Combined disjoint (excl. `arx_1106_0247`, `37` PDFs)** | **`1,378`** | **`56,394,453`** | **`4,106,229`** | **`3,949,930`** | — |

### Notable Scan Hits & Near Misses (All Cleared)

- **`hal_04394843.pdf`** (*A knowledge compilation perspective on queries and transformations for belief tracking*, Niveau et al., *AMAI* 2024; **closes G2 residual**): cites Nebel (2000) in passing on conditional STRIPS translations; `0` hits for `non-modular` / `state-translation` / `AC^0`.
- **`jair_3534.pdf`** (*Algorithms and Limits for Compact Plan Representations*, Bäckström & Jonsson, *JAIR* **44** (2012), pp. 135–171): **closest conceptual near miss** — notes *"However, Nebel only considers compilation between planning languages and also requires a concept of modularity that is not present in our approach. Furthermore, his focus is not on the complexity of the decision problem but on the question whether the size of solutions is preserved by compilations."* Studies non-uniform compact representations for plan-existence decision complexity, not plan-size-preserving compilation schemes between planning languages; `0` overlap with Theorem A or Corollary B.
- **`arx_2510_14412.pdf`** (*PDDL Axioms Are Equivalent to Least Fixed Point Logic*, 2025): discusses Thiébaux–Hoffmann–Nebel (2005) axiom strata (`AP0` vs `AP`); `0` hits on non-modular state translations.
- **`jair_4443.pdf`** (oversubscription planning): `Theorem 11` and `Theorem 18` are OSP-specific results, unrelated to Nebel (2000).
- **`arx_2408_07544.pdf`** (*Planning with OWL-DL Ontologies (Extended Version)*, covers `faia240988`) and **`arx_2603_19954.pdf`** (*On the Ability of Transformers to Verify Plans*, 2026): bibliography/background citations to `doi:10.1613/jair.735` only.
- **`theses_2014ESAE0050.pdf`** (French thesis, `232` pp.): checked English and French keywords (`non modulaire`, `modulaire`, `compilabilité`, `traduction d'état`); cites `arXiv:1106.0247` on p. 15 only (`0` hits for modularity/non-modularity).
- **`jair_855.pdf`** (*The FF Planning System*, Hoffmann & Nebel 2001): `PDFKit` extracted garbled glyph indices (`! #"$ % ...`, custom Type1/CMap font encoding; disclosed below as unsearchable via `PDFKit`).
- Remaining `14` G3-new PDFs: `0` strong hits; routine planning/compilation citations to Nebel (2000) / Hoffmann & Nebel (2001) only.

## 6. Disclosed Residuals & Hygiene

- **Blocks / non-PDFs / font encoding (never bypassed):** `flairs_135326` (`10.32473/flairs.37.1.135326`) `HTTP 403`; `faia240988` (`10.3233/FAIA240988`) returned HTML (`23,258` B) — **closed via arXiv extended version `arx_2408_07544.pdf`**; `jair_855.pdf` (`The FF Planning System`, Hoffmann & Nebel 2001) has garbled `PDFKit` text extraction (not OCR'd); `OpenCitations v2` returned transient `HTTP 404` (G2 had `41`); `OpenAlex cites:` skipped (shared-IP daily `429`); `ojs.aaai.org` JS-challenge shells (`ICAPS`/`AAAI`/`SOCS`) not re-attempted; `iris.uniroma1.it` `LiberatoreMSchaerf.pdf` (`HTTP 404` in G2) not re-attempted; `lefttosolve.com` returned identical `281,233` B SPA shell for all 4 queries; `FMS*.json` absent locally.
- **Uninspected / paywalled citers:** non-OA papers among `233` S2 titles (all `233` titles screened; notably `10.1609/aaai.v32i1.12088`, `10.3233/978-1-61499-419-0-765`, `10.1007/s10472-019-09618-w`, `10.1016/j.artint.2008.03.004`, `10.1016/j.artint.2025.104409`, `10.1007/s10458-025-09705-9`, `Tasharrofi 2013` thesis, plus *Comput. Complexity* 2024 Springer PDF of `FIKK` already covered by *CCC 2020* LIPIcs in G2).
- **Not directly queried:** DBLP web UI, ECCC (maintenance), MathSciNet, Google Scholar.
- **Hygiene:** `TARGET.md`, `PROOF.md`, `verify.py`, and other `notes/` untouched; `0` commits/pushes; `0` `__pycache__`; `/tmp/neb00_g3` deleted after SHA verification.
- **Scope:** Fresh-date novelty & VoR audit only — does not review proof correctness (`audit-3` / `audit-6`).
