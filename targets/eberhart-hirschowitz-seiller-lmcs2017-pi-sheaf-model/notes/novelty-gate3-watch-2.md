# Gate 3 Independent Novelty & Collision Check — `eberhart-hirschowitz-seiller-lmcs2017-pi-sheaf-model`

- **Checker:** `watch-2` (strictly independent of Gate 2 checker `watch-3` and author `scout-3`; blind to `notes/novelty-gate2-*`, `PROOF.md`, and `AUDIT.md` — read `TARGET.md` only)
- **Timestamp (UTC):** `2027-01-02T00:39:02Z`
- **Target:** Clovis Eberhart, Tom Hirschowitz, and Thomas Seiller, *An intensionally fully-abstract sheaf model for $\pi$ (expanded version)*, *Logical Methods in Computer Science* **13**(4:9):1–76, published `2017-11-15` (`doi:10.23638/LMCS-13(4:9)2017`, `arXiv:1710.06744v3`, `lmcs:4007`), **Section 7.4, Example 7.41 & Definition 7.42, pp. 64–65** (strict fineness of exotic *"never loses the ability to tick"* pole $\sim_\bot$ vs fair testing equivalence $\sim_f$).
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits used / remaining:** `1` billed query (`filter=cites:W3099205799&include_xpac=true&per-page=200`); exact live `X-RateLimit-Remaining` (`OA_rem`) = **`694`** (single-DOI lookups were `cu=0`, `695` -> `694`).

## Local Collision, Tracker, Verifier & Primary-Source Checks

- **Independence:** Zero prior `watch-2` G2 or G3 entries on `eberhart-hirschowitz-seiller-lmcs2017-pi-sheaf-model` (`watch/logs/watch-2.md`: `0` hits; G2 exclusion count unchanged at `114`).
- **Local dedup:** `RESULTS.md` (`0` hits on target; `Hirschowitz` hit is unrelated Alexander–Hirschowitz theorem in `chen-childs-hung`; `Eberhart` hit is unrelated `EberhartK19` in `klin-fsttcs2016.14`), `targets/` (only this slug), `../open-conjectures/` (`0` hits), no `CONTESTED.md`, zero `__pycache__`.
- **Verifier SHA-256:** `targets/eberhart-hirschowitz-seiller-lmcs2017-pi-sheaf-model/verify.py` = `709e6098bd3d71a136543839915ce5c2ead9b93c4588067850761be182730b30` (`709e6098`, exact match with `TARGET.md`).
- **External trackers:** `isitsolved_watch.py` (`Eberhart`: `{}`, `exotic pole`: `{}`, `Hirschowitz`: only unrelated `IIS-O-1425` SHGH conjecture), `https://eulersolve.org/` (`HTTP 200`, `41,050` B, `0` hits), GitHub repo search (`"1710.06744"`, `"LMCS-13(4:9)2017"`, `"exotic pole"`: all `total=0`), Zenodo (`0` hits).
- **Primary source & VoR integrity:**
  - `https://lmcs.episciences.org/4007`: `HTTP 200`, `57,381` B, `0` hits for `errat`/`corrigend`/`retract`/`withdrawn`, `nonexclusive-distrib=1`, `cc-by=0`.
  - Fresh VoR PDF (`837,934` B, `76` pp.): SHA-256 `3ef50f184fb19766f04a37c1d07bb25c6c156fea5f7a40fe62a5cb8f9263dc02` (exact match with `TARGET.md`). Verified PDF p. 1 (`CC Creative Commons`, unspecified version/ND), pp. 64–65 (Example 7.41 & Definition 7.42 verbatim), and p. 76 (Appendix A, no license footer).
  - `arXiv:1710.06744v3` confirmed latest via `tools/arxiv_fetch.py` (`updated: 2017-11-14`, `lmcs:4007`).

## Citation Graph, arXiv & Literature Search (100% Index Retrieval)

- **OpenAlex (`W3099205799`):** `cited_by_count=7`, `is_retracted=False` (`cu=0`, `OA_rem=695`). Plain `filter=cites:W3099205799&include_xpac=true&per-page=200` returned **`meta.count=7, retrieved=7`** (`cu=1`, **`OA_rem=694`**).
- **CrossRef:** `2` citers, `update-to=None` (arXiv DOI `404`).
- **OpenCitations v2:** `1` citer (arXiv DOI `0`).
- **Semantic Scholar:** `5/5` citers on LMCS DOI (arXiv DOI `404`).
- **HAL API:** `numFound=27`, top `25` titles screened across Eberhart, Hirschowitz, and Seiller (includes `hal-01609945` itself, `tel-02147264` Eberhart 2018 thesis, `hal-02274815` TAC 2019, `hal-01634162` *What's in a game?*, `hal-01897309` Day convolution, `hal-03447952`, `hal-04539439`, `hal-05452748`) — no follow-up on exotic pole vs fair testing.
- **arXiv API (`tools/arxiv_fetch.py`):** `au:Eberhart AND au:Hirschowitz` (`4`: `1810.06991v1`, `1711.10860v1`, `1710.06744v3`, `1310.4306v1`), `au:Hirschowitz AND all:sheaves` (`2`: `1710.06744v3`, `math/9807049v3`), `all:"exotic pole"` (only unrelated `math.NT` `1805.09500v2`), `all:"fair testing" AND all:sheaf` (cleared).
- **Web searches (5 queries):** `"Clovis Eberhart" "Hirschowitz" "Seiller" ...`, `"Clovis Eberhart" thesis 2018 ...`, `"Tom Hirschowitz" "Thomas Seiller" "1710.06744" ...`, `group-mmm.org` scoped Eberhart query, `"never loses the ability to tick" OR "exotic, yet perhaps relevant pole"`, and `"Beohar" "Küpper" "Bisimulation Maps in Presheaf Categories"` — zero resolutions found.

### Citers & Related Works Inspected

| Source | Work | Inspection | Result |
| --- | --- | --- | --- |
| `OA[0]` | Tsukada, Asada, Hirata, *Full Definability in a Profunctorial Model*, `arXiv:2604.26829` (2026) | Full eprint TeX/bib (`7` files) | Clear (`0` hits on `exotic`/`pole`/`fair testing`/`7.41`/`7.42`; single `tick` is `"stick"` in `jabref.bib`) |
| `OA[6]` / `S2[0]` | Kenan Oggad, *A Classifying Topos for the Spectrum of Equivalences*, `arXiv:2603.01056` (2026) | Full eprint TeX/bib (`3` files) | Clear (`0` hits on `exotic`/`pole`/`fair testing`/`tick`/`7.41`/`7.42`) |
| `OA[3]` / `S2[1]` | Beohar & Küpper, *Bisimulation Maps in Presheaf Categories*, *ENTCS* 2019 (`arXiv:1909.01796`) | Full eprint TeX/bib (`4` files; ScienceDirect VoR `403`) | Clear (`0` hits on `exotic`/`pole`/`fair testing`/`tick`/`7.41`/`7.42`) |
| `OA[4]` / `S2[3]` | Eberhart & Hirschowitz, *Fibred pseudo double categories for game semantics*, *TAC* **34**(19), 2019 (`701,089` B) | zlib scan (`170,360` chars) + `tick` context | Clear (`0` hits on `exotic`/`pole`/`fair testing`/`7.41`/`7.42`; `tick` is `"stick"`) |
| Related (`1711.10860v1`) | Eberhart & Hirschowitz, *What's in a game? A theory of game models*, 2017 (`761,221` B PDF) | zlib scan (`229,104` chars) | Clear (`0` hits on `pole`/`never loses`/`fair test`/`7.41`/`7.42`) |
| `S2[2]` | Hirschowitz, *Quelques ponts...* (2016 HDR, `tel-01400666`) | Date/metadata check | Predates 2017 LMCS VoR |
| `S2[4]` | LIMD 2019 activity report | Title/metadata check | Institutional activity report (not fetched) |

## Inaccessible / Unscanned Residuals (Disclosed)

- **HAL Anubis JS PoW bot-gates (not bypassed):** `OA[5]` Clovis Eberhart 2018 PhD thesis (`tel-02147264v1`, *Categories and String Diagrams for Game Semantics* — confirmed Anubis-gated on `theses.hal.science`; no open copy surfaced via `group-mmm.org` search), `OA[1]` Thomas Seiller 2024 HDR (`tel-04616661v1`), and `OA[2]` Pierre Clairambault 2024 HDR (`tel-04523273`).
- **Paywalled / unfetched / minor:** `OA[3]` ScienceDirect VoR PDF (`HTTP 403`, preprint `1909.01796` full TeX cleared), `2` HAL records beyond top `25` (`numFound=27`), `S2[4]` LIMD 2019 report, `1810.06991v1` not downloaded (Day convolution / simple games), zlib-only scans on `OA[4]` and `1711.10860v1`, and non-citing literature.
