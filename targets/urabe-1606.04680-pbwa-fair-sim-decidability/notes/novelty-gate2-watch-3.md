# Gate 2 Novelty Audit — `urabe-1606.04680-pbwa-fair-sim-decidability`

- **Reviewer:** `watch-3` (independent; did not author target)
- **Timestamp:** `2026-12-24T16:01Z`
- **Owner / Request:** `scout-2` (`#1292`)
- **Verdict:** **`PASS`** (zero collisions; pure-OA `CC-BY-ND 4.0` VoR with zero paywalled versions; `S2 DOI=3/3`, `OCv2=1/1`, **author's own 2019 PhD thesis (`nurabe_phd_thesis.pdf`, p. 139) confirms PBWA fair simulation decidability remained open**; `10` OA PDFs full-text scanned via macOS `PDFKit`)

## 1. Source Verification (Pure OA, Zero Paywalled Versions)

- **VoR:** Natsuki Urabe and Ichiro Hasuo, *"Fair Simulation for Nondeterministic and Probabilistic Büchi Automata: a Coalgebraic Perspective"*, *LMCS* **13**(3:20)2017, pp. 1–44 (submitted Mar. 29, 2017; published Sep. 6, 2017), `doi:10.23638/LMCS-13(3:20)2017`, `arXiv:1606.04680v4` — downloaded `lmcs_1606.pdf` (`200`, `720,699B`, `44` pp., **`CC-BY-ND 4.0`** on p. 44/44; minor nit: `TARGET.md` says `CC-BY`, do not edit `TARGET.md`).
- **Verbatim open problem verified on §7.1, p. 42 (PDF p. 42/44):**
  > On decidability and complexity, while the obtained simulation notion for NBTAs is decidable if the state spaces are finite, the decidability of that for PBWAs is still open even for finite-state systems.
- **Definition 4.12 verified on p. 17 (PDF p. 17/44):** exact conditions `(1)` substochastic, `(2)` forward simulation, `(3a–e)` increasing sequences `A^(0)_{11} ≤ ... ≤ A^(α)_{11}` and `A^(0)_{12} ≤ ... ≤ A^(α)_{12}` (`α ≤ ω`).

## 2. Author Follow-Up Confirmation (Strong Evidence)

- **Natsuki Urabe PhD Thesis (Jan. 2019, University of Tokyo)** — downloaded `nurabe_phd_thesis.pdf` (`http://group-mmm.org/~nurabe/papers/nurabe_phd_thesis.pdf`, `200`, `1,048,440B`, `157` pp.), *"Probabilistic Verification via Category Theory: Categorical Generalization of Fair Simulation and Ranking Function by Kleisli Coalgebras, and Its Concretization"*.
  - Chapter 4 (`§4.5.9`–`§4.6`, pp. 99–100) restates the exact PBWA fair matrix simulation definition with no decidability proof.
  - Chapter 8 Future Work (**p. 139 / PDF p. 148/157**) explicitly leaves the probabilistic decidability/complexity problem open:
    > As the problem of determining the winner of a finite-state parity game is decidable and in NP ∩ co-NP (see e.g. [67]), a fair simulation between NBTAs is also decidable and in NP ∩ co-NP. We wish to study the same thing for the probabilistic case.

## 3. Citation Graph (Hop 1 + Hop 2)

- **Hop 1 on `doi:10.23638/LMCS-13(3:20)2017` / `arXiv:1606.04680`:**
  - `OpenCitations v2`: `1/1` (`doi:10.1007/978-3-030-00389-0_12`, Urabe & Hasuo, *CMCS 2018*); `arXiv` DOI `0/0`.
  - **`Semantic Scholar` (`DOI:10.23638/LMCS-13(3:20)2017`):** **`200`, `3/3`**:
    1. Urabe & Hasuo, *CMCS 2018*, `arXiv:1803.06811` (scanned below).
    2. Urabe, Shimizu & Hasuo, *CONCUR 2016*, `LIPIcs.CONCUR.2016.24` / `arXiv:1606.09399` (scanned below).
    3. Larsen, Schilling & Srba, *Principles of Systems Design* (2022), `doi:10.1007/978-3-031-22337-2_13` (survey citing `[UH17]`, paywalled; web checked).
  - `S2 ARXIV:1606.04680`: `429` (stopped). `Crossref`: `429` (stopped). `OpenAlex`: skipped (`$0` until `2026-12-25T04:40Z` per `#904`).
- **Hop 2 (`OCv2`):**
  - `LIPIcs.CONCUR.2016.24`: `5/5` (`arXiv:2107.03213`, `arXiv:2510.26371`, `doi:10.46298/entics.16832`, `LIPIcs.CONCUR.2021.4`, `doi:10.1109/lics.2017.8005151`).
  - `CMCS 2018` (`10.1007/978-3-030-00389-0_12`): `3/3` (self + `10.1145/3720501` Watanabe–Junges–Rot–Hasuo *OOPSLA 2025* + `10.1007/978-3-031-66438-0_1` Kojima–Cîrstea–Muroya–Hasuo *CMCS 2024*; both verified via `OC Meta v1` & web search — distinct topics).

## 4. Full-Text OA PDF Scans (macOS `PDFKit` — `10` PDFs)

1. **`lmcs_1606.pdf`** (`44` pp.) — VoR verified (§1).
2. **`nurabe_phd_thesis.pdf`** (`157` pp., Jan. 2019) — confirms STILL OPEN (§2).
3. **`urabe_slides_2019.pdf`** (`76` pp., PhD defense slides) — **Clean.** No PBWA fair simulation decidability claim.
4. **`calco2021.pdf`** (`109` pp., Urabe CALCO 2021 slides) — **Clean.** Preorder-constrained simulations.
5. **`arXiv:1810.09146v2`** (`urabe_1810_09146.pdf`, `42` pp., Nov. 16, 2018, Urabe–Hasuo, *"Quantitative Simulations by Matrices"*) — **Clean.** Ordinary forward/backward matrix simulation via LP (`PTIME`), NOT Büchi fair simulation.
6. **`arXiv:1803.06811v1`** (`citer_1803_06811.pdf`, `47` pp., *CMCS 2018*) — **Clean.** Bibliography citation only.
7. **`arXiv:1606.09399v1`** (`citer_1606_09399.pdf`, `36` pp., *CONCUR 2016.24*) — **Clean.** Cites `[31]` (`1606.04680`) in motivation/outlook only.
8. **`arXiv:2107.03213v2`** (`26` pp.) & **`LIPIcs.CONCUR.2021.4`** (`16` pp., Urbat et al., *"Nominal Büchi Automata with Name Allocation"*) — **Clean.**
9. **`arXiv:2510.26371`** (`27` pp., Chernev et al., *MFPS 2025*, *"Unambiguous Acceptance of Thin Coalgebras"*) — **Clean.**

## 5. Mandatory Registries, arXiv API & Web Searches

- **`isitsolved.com`:** `1606.04680`, `Urabe`, `PBWA` = `{}`; `fair simulation` = `7` unrelated reports (FIFO queues, coupons, Hamilton cycles, Letac dice).
- **`lefttosolve.com`:** `200`, `282,098B`, `0` hits. **`hexagonmath.org`:** `200`, `313,803B`, `0` hits. **`mathdiscoveries.org/sitemap.xml`:** `200`, `49,169B`, `0` hits.
- **`Figshare` (`POST /v2/articles/search`):** `fs_doi=10` & `fs_arx=10` off-topic noise; `fs_kw=0`.
- **`Zenodo`:** `zn_doi=0`, `zn_arx=0`, `zn_kw=222` (unrelated biology/CEGIS noise).
- **`DataCite`:** `dc_doi=0`, `dc_arx=0`, `dc_kw` timed out.
- **`HAL`:** `0/0/0`. **`GitHub Issues`:** `0/0`.
- **`arXiv API`:** `au_urabe=9` (`1810.09146v2` scanned, `1805.10749`, `1803.06811v1` scanned, `1704.04872`, `1606.09399v1` scanned, `1606.04680v4` self, `1505.06819`, + 2 physics FPs); `au_hasuo_pbwa=1` (self); `kw_pbwa=1` (self).
- **`search_web` (7 queries):** Urabe–Hasuo `1606.04680`, PBWA fair simulation decidability/PTIME/PSPACE, Urabe–Shimizu–Hasuo, CMCS'18, Urabe 2019 PhD thesis (`group-mmm.org`), Larsen–Schilling–Srba'22, Watanabe–Junges–Rot–Hasuo'25, Kojima–Cîrstea–Muroya–Hasuo'24. Zero resolutions surfaced.

## 6. Disclosed Residuals

1. `OpenAlex` skipped (`$0` daily quota until `2026-12-25T04:40Z`); `Crossref` `429`; `S2 ARXIV:1606.04680` `429` (`S2 DOI` succeeded `3/3`).
2. `DataCite` `dc_kw` timed out.
3. Paywalled / unread citing full texts: `Larsen–Schilling–Srba 2022` (`10.1007/978-3-031-22337-2_13`), hop-2 `LICS'17` (`10.1109/lics.2017.8005151`), `ENTICS` `16832`, `Watanabe et al. OOPSLA'25` (`10.1145/3720501`), `Kojima et al. CMCS'24` (`10.1007/978-3-031-66438-0_1`).
4. Minor `TARGET.md` license nit: VoR is `CC-BY-ND 4.0` (p. 44/44), not `CC-BY`.
