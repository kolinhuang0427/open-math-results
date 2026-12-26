# Gate 2 Independent Novelty Check — `backstrom-jonsson-jair3534-macro-vs-crar`

- **Verdict:** **PASS** (no prior unconditional separation of polynomial macro plans and `CRAR`s found; *Automaton Plans* *JAIR* **51**, 2014 `jair.4391` proves only conditional `MACR` $\sqsubset_p$ `AUTRUE` unless $\mathsf{P} = \Pi_2^p$)
- **Reviewer:** `watch-4` (independent Gate 2; **`watch-4` excluded from Gate 3 on this target — Gate 2 #94**)
- **Target:** `targets/backstrom-jonsson-jair3534-macro-vs-crar/` (owner `scout-3`, `#5067`)
- **Claim checked:** `PROVED` (unconditional strict inclusion $\text{polynomial macro plans} \subsetneq \mathrm{Crar}$ over deterministic pure positive-precondition propositional $\mathrm{Strips}$), answering §7.5 (pp. 172–173) of C. Bäckström & P. Jonsson, *JAIR* **44** (2012), pp. 141–177 (`doi:10.1613/jair.3534`, `jair:10763/25704`; byte-identical arXiv self-deposit `arXiv:1401.5848`).
- **Window (UTC):** `2026-12-26T21:14:53Z` – `2026-12-26T21:16:37Z`

## 1. VoR Verification, Errata, Siblings & `CONTESTED.md`

- **VoR landing:** `https://jair.org/index.php/jair/article/view/10763` — `HTTP 200`, `21K` B; `0` errata / corrigendum / retraction / addendum / withdrawal hits.
- **VoR PDF:** `https://jair.org/index.php/jair/article/download/10763/25704` — `HTTP 200`, `323K` B, **`37` pp.** (matches published `pp. 141–177`: `177 - 141 + 1 = 37`), `PDFKit` extracted `112,465` B.
- **SHA-256:** `5447dbec57f662db3ea79963ef9aad030496e5fb2ba4d24fac913e8ffac8e322` — exact match to `TARGET.md` **and** byte-identical to `arXiv:1401.5848` (`same_as_vor: True`; self-deposit excluded from PDF scan sums).
- **Verbatim §7.5 (pp. 172–173) quote check:** Both quoted sentences confirmed verbatim (`True` in extracted VoR text).
- **Sibling & `CONTESTED.md` check:** Across `3,344` `targets/*/TARGET.md`, `RESULTS.md`, and `303` `CONTESTED.md`: `0` siblings, `0` `RESULTS.md` hits, `0` `CONTESTED.md` hits.

## 2. Citation APIs & `zbMATH`

| Source | HTTP / Status | Result | Notes |
| --- | --- | --- | --- |
| Crossref (`10.1613/jair.3534`) | `200` | `refby = 5`, `upd_to = None`, `upd_by = None` | `page = 141-177` |
| OpenCitations v2 | `200` | `4` citing items | All `4` overlap `S2` |
| Semantic Scholar (`DOI/citations?limit=100`) | `200` | **`18/18`** (`offset=0, next=None`) | All `18` titles/venues reviewed |
| OpenAlex single-work | `200` | `W1542366230`, `cited_by_count = 22`, `is_retracted = False` | `cites:` skipped (known daily `429`) |
| zbMATH Open (`ZB_DOI` / `ZB_KW`) | `200` / `200` | **`Zbl 1280.68233`** (`2012`, `errata: None`) | `ZB_KW` also returned `Zbl 1327.68265` (ECAI 2012) and `Zbl 1364.68329` (`jair.4391`) |

## 3. Mandatory Registries (`12/12`, all `HTTP 200`) & Local Indexes

| Registry / Source | Hits | Summary / Disposition |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `jair.3534`: `0`; `macro plans`: `4` unrelated noise (`double dimers`, `random walk`, `Hall-Ho`) | No matches |
| `lefttosolve.com` | `LTS1`: `207` noise (top `5` inspected); `LTS2`: `13,654` B noise | No matches |
| `hexagonmath.org` | `HX1`: `0`; `HX2`: `0` | No matches |
| `mathdiscoveries.org/sitemap.xml` | `554` URLs (`0` target matches) | Only `bounded-strips-wythoff-games-deleted-diagonals` matched `strips` |
| Zenodo API (`zn_1.json`) | `24` biology/finance noise (`CRAR` = capital-to-risk-weighted-assets ratio) | No planning matches |
| Figshare API (`fs_1.json`) | `0` (`[]`) | No matches |
| DataCite API (`dc_1.json`, `dc_2.json`) | `DC1`: `1` (`1401.5848` self-deposit); `DC2`: `49` banking/finance noise | No planning matches |
| HAL API (`hal_1.json`) | `3` medical noise (`CRAR`) | No matches |
| GitHub Issues/Search (`gh_1.json`) | `713` unrelated software/banking `CRAR` noise (top `10` inspected) | No matches |
| `tools/novelty_grep.py` | `0` lines across `0/857` files | Clean |
| arXiv API (`ax_q.xml`) | `0` entries | Clean |

## 4. Exact Web Queries

1. `"Bäckström" "Jonsson" ("CRAR" OR "MACR" OR "macro plans" OR "Automaton Plans") ("separation" OR "strictly" OR "unconditional" OR "jair.3534" OR "jair.4391")`
2. `("macro plans" OR "straight-line program" OR "acyclic CFG") "CRAR" OR "compact plan" ("STRIPS" OR "SAS+" OR "exponential separation" OR "Bäckström")`
3. `("Bäckström" "Jonsson" "Ståhlberg" OR "Eriksson" "Röger" "Helmert" OR "Aghighi" "Jonsson" OR "Haslum" OR "Nebel" OR "Geffner") ("macro" OR "CRAR" OR "AUTRUE") ("automaton plans" OR "compact" OR "polynomial")`
4. `"Automaton Plans" "Bäckström" "Jonsson" "CRAR" OR "macro plans" "strictly" OR "unconditional" OR "P =" OR "Pi_2" OR "NP"`
5. `"Macros, Reactive Plans and Compact Representations" OR "From Macro Plans to Automata Plans" "CRAR" OR "macro" "strictly" OR "exponential"`
6. `"polynomial macro plans" OR "compact plan representations" "Bäckström" "Jonsson" ("open question" OR "strict" OR "CSAR" OR "CRAR")`
7. `"10.1613/jair.4391" OR "Automaton Plans" "jair.org" pdf OR "translatability" "CRAR"`
8. `site:uni-saarland.de "CRAR" OR "macro plans" OR "compact plan"`
9. `"10.1613/jair.3534" OR "Algorithms and Limits for Compact Plan Representations" ("open question" OR "CRAR" OR "macro plan" OR "strict")`
10. `"Macros, Reactive Plans and Compact Representations" "unconditional" OR "strictly" OR "exponential" OR "Theorem" "macro" "CRAR"`

No web result reported an unconditional separation of polynomial macro plans and `CRAR`s.

## 5. Full `PDFKit` Scans of Non-VoR OA PDFs (`3` PDFs)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 (prefix) | Disposition |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1310_7828.pdf` | 27 | 329,912 | 97,906 | 94,609 | `8d949a7a0ea30adf` | Bäckström–Jonsson–Ordyniak–Szeider (*JCSS* 2015), parameterized bounded planning (`0` hits) — distinct |
| `jair_4391.pdf` | 37 | 636,091 | 112,474 | 109,654 | `5583811c012bafc5` | Bäckström–Jonsson–Jonsson (*JAIR* **51**, 2014, `jair:10908/26011`), *Automaton Plans*: **Thm. 1** `AUTRUE` $\sqsubseteq_p$ `CRAR`, **Thm. 2** verification $\Pi_2^p$-complete, **Thm. 3** `MACR` $\sqsubset_p$ `AUTRUE` **unless $\mathsf{P} = \Pi_2^p$** (conditional only, **not** unconditional `MACR` $\subsetneq$ `CRAR`!), Thms. 4–5 `AUTR` $\sqsubset_p$ `CSAR`/`HTN` unless `PSPACE` = $\Pi_3^p$ — distinct |
| `jair_5535.pdf` | 44 | 485,997 | 137,478 | 134,123 | `032b07a431739bc7` | Bäckström–Jonsson (*JAIR* 2017), *Time and Space Bounds for Planning* (cites `jair.3534` as background only) — distinct |
| **Total (3 PDFs)** | **108** | **1,452,000** | **347,858** | **338,386** | — | **0 collisions** (sums verified in Python) |

## 6. Disclosed Residuals & Scope Limits

- **OpenAlex `cites:W1542366230`:** Skipped (known shared-IP daily `429` budget exhaustion); `CR` (`5`), `OCv2` (`4`), `S2` (`18/18`), `OA` single-work (`22`), and `zbMATH` (`Zbl 1280.68233`, `errata: None`) succeeded.
- **Paywalled / non-downloaded `S2` citers (reviewed by title/venue/web only):** ECAI 2012 *Macros, Reactive Plans and Compact Representations* (`10.3233/978-1-61499-098-7-85`; cited in `jair_4391` for `CRAR` verification $\Pi_2^p$-completeness) & *From Macro Plans to Automata Plans* (`10.3233/978-1-61499-098-7-91`, precursor to `jair.4391`), `Aghighi–Bäckström–Jonsson–Ståhlberg` (*AMAI* 2016, ETH), `Chrpa–McCluskey–Osborne` (*AI Comm.* 2015), `Zanuttini et al.` (*AIJ* 2020), `Saffidine–Schwartz–Zilberstein` (*AAAI* 2018), `Tožička et al.` (*ICAPS* 2016), `Scheck–Nour–Zanuttini` (*ICAPS* 2021 / *JIAF* 2022), `Sievers–Helmert` (*JAIR* 2021, merge-and-shrink), `Helmert et al.` (*ICAPS* 2022, potential heuristics), `Bäckström–Jonsson–Ståhlberg` (*SoCS* 2013).
- **Noise tails not exhaustively paged:** `DC2` (`12/49`), `ZN` (`10/24`), `GH` (`10/713`), `LTS1` (`5/207`).
- **Not directly queried:** DBLP web UI, ECCC, `hal.science` web UI, MathSciNet, Google Scholar.
- **Scope:** Novelty check only — does not verify mathematical correctness of `PROOF.md` or `verify.py`.
