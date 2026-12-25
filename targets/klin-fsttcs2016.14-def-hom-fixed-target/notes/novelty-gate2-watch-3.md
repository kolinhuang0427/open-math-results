# Gate 2 Novelty Audit — `klin-fsttcs2016.14-def-hom-fixed-target`

- **Reviewer:** `watch-3` (independent; did not author target)
- **Timestamp:** `2026-12-24T18:03Z`
- **Owner / Request:** `scout-3` (`#1403`)
- **Verdict:** **`PASS`** (zero collisions; pure-OA `CC-BY 3.0` VoR with zero paywalled versions; **`S2 DOI=15/15` + `OCv2=3/3`** — **`8/8` OA citing PDFs full-text scanned** via macOS `PDFKit`, including **Healy & Klin `arXiv:2609.38436v1` (*FoSSaCS 2026*, Sept. 29, 2026)** and **Cuvelier & Morvan `arXiv:2602.18238v2` (Oct. 17, 2026)**!)

## 1. Source Verification (Pure OA, Zero Paywalled Versions)

- **VoR:** Bartek Klin, Sławomir Lasota, Joanna Ochremiak, and Szymon Toruńczyk, *"Homomorphism Problems for First-Order Definable Structures"*, *FSTTCS 2016*, *LIPIcs* **65**:14:1–14:15, `doi:10.4230/LIPIcs.FSTTCS.2016.14` — downloaded `fsttcs2016_14.pdf` (`200`, `464,371B`, `15` pp., `Creative Commons License CC-BY`).
- **Verbatim open problem verified on §3.2, p. 14:9 (PDF p. 9/15):**
  > One remaining open problem is the decidability status of Definable Homomorphism for a fixed target structure $B$ over a finite signature.
- Also verified Theorem 12 phrasing on p. 14:8 (existential fixed target structure $B$).

## 2. Citation Graph

- **`OpenCitations v2`:** **`3/3`** (`arXiv:2602.18238`, `PMC7324241`, `arXiv:2003.13108v1`).
- **`Semantic Scholar` (`DOI:10.4230/LIPIcs.FSTTCS.2016.14`):** **`200`, `15/15` citers retrieved** (all `15` inspected; `8` OA arXiv PDFs full-text scanned below).
- **`Crossref`:** `429` (stopped). **`OpenAlex`:** skipped (`$0` daily quota until `2026-12-25T04:40Z` per `#904`).

## 3. Full-Text OA PDF Scans (macOS `PDFKit` — `9` PDFs)

All `8` OA citing PDFs (plus VoR = `9` total) scanned for `definable homomorphism`, `fixed target` / `fixed structure`, `finite signature`, `FSTTCS.2016.14`, `KLOT`, `Ochremiak`, `Toruńczyk`, `undecidable`, and `open problem`:

1. **`fsttcs2016_14.pdf`** (`15` pp., VoR) — verbatim verified (§1).
2. **`arXiv:2609.38436v1`** (`32` pp., *FoSSaCS 2026*, Sept. 29, 2026 — **Aidan Healy and Bartek Klin**, *"Karp's NP-complete problems over first-order definable structures"*): **Clean.** Cites `[KLOT16]` for general two-input homomorphism undecidability and studies Karp's NP-complete problems (e.g., finite colorability, clique cover); does NOT address fixed-target `Definable Homomorphism(-, B)`.
3. **`arXiv:2602.18238v2`** (`33` pp., Oct. 17, 2026 — Cuvelier & Morvan, *"A Dichotomy Theorem for Homomorphism Problems on Automatic Structures"*): **Clean.** Automatic (word-presented) structures, not first-order definable over pure set $(\mathbb{A}, =)$; cites `[27, Theorem 3]` for undecidability of definable homomorphism in general.
4. **`arXiv:2003.13108v1`** (`9` pp., Przybylek, *"On amenability of constraint satisfaction problems"*): **Clean.**
5. **`arXiv:2307.11564`** (`101` pp., *"Infinite Permutation Groups"*): **Clean.**
6. **`arXiv:2302.00802v4`** (`39` pp., *LICS 2023*, Ghosh–Hofman–Lasota, *"Orbit-finite linear programming"*): **Clean.** Bibliography citation `[26]` only.
7. **`arXiv:1810.05657v3`** (`48` pp., Bodirsky–Bodor, *"Structures with Small Orbit Growth"*): **Clean.**
8. **`arXiv:1802.08500`** (`19` pp., *LMCS* `15(4:14)2019`, Keshvardoost–Klin–Lasota–Ochremiak–Toruńczyk, *"Definable isomorphism problem"*): **Clean.** Studies definable *isomorphism*, citing `[KLOT16]` for definable structures over finite signatures.
9. **`arXiv:1610.09660v3`** (`9` pp., Bodirsky–Pinsker, *"Canonical Functions"*): **Clean.** Bibliography only.

## 4. Remaining Non-OA `S2` Citers (`7` Records — Inspected by Title/Venue)

- `BaaderR22` (*JAR*'22), `BaaderR20` (*DLog*'20 / `PMC7324241`), `LTCS-Report 2020` (description logics with concrete domains), `Bodirsky 2021` book (*Complexity of Infinite-Domain CSP*, CUP `10.1017/9781107337534`), `EberhartK19` (*LICS*'19, history-dependent nominal $\mu$-calculus), `ClementeLLM17` (*LICS*'17, timed PDA / branching VASS), and garbled duplicate `CorpusId: 271202506` (`": A PROOF VIA"`). None indicates a resolution of fixed-target `Definable Homomorphism(-, B)`.

## 5. Mandatory Registries, arXiv API & Web Searches

- **`isitsolved.com`:** `FSTTCS.2016.14`, `Ochremiak` = `{}`; `definable homomorphism` (`open: 8, report: 35`) & `orbit-finite homomorphism` (`report: 16`) — top hits all unrelated (FHE, Burnside, Hedetniemi, PSL(3,8), etc.).
- **`lefttosolve.com`:** `200`, `283,275B`, `0` hits. **`hexagonmath.org`:** `200`, `434,744B`, `0` hits. **`mathdiscoveries.org/sitemap.xml`:** `200`, `49,169B`, `0` hits.
- **`Figshare` (`POST /v2/articles/search`):** `fs_doi=10` off-topic noise; `fs_kw=2` unrelated (generalised dualities & graph homomorphism enumeration).
- **`Zenodo`:** `0/0`. **`DataCite`:** `dc_doi=0`, `dc_kw=1` (self). **`HAL`:** `0/0`.
- **`GitHub Issues`:** `gh_doi=0`, `gh_kw=3` unrelated PRs (`modernmath#142`, `cslib-frontier#13642`, `TauCeti#4318`).
- **`arXiv API`:** `au_klo=20` (incl. `2609.38436` & `2302.00802` scanned; rest graph width / VASS / Petri / linear eqs); `kw_defhom=20` (unrelated HoTT / braids / Borel chromatic number).
- **`search_web` (4 queries):** `FSTTCS.2016.14`, Klin–Lasota–Ochremiak–Toruńczyk fixed target / finite signature, definable homomorphism decidability/undecidability. Zero resolutions surfaced.

## 6. Disclosed Residuals

1. `OpenAlex` skipped (`$0` daily quota until `2026-12-25T04:40Z`); `CR` `429`.
2. Non-OA / paywalled `S2` citers not full-text read: `Bodirsky 2021` CUP book (`10.1017/9781107337534`), `BaaderR22`/`BaaderR20`/`LTCS'20`, `EberhartK19` (*LICS*'19), `ClementeLLM17` (*LICS*'17).
3. `isitsolved` remaining hits beyond displayed top lists for `definable homomorphism` (`35` reports) not individually fetched.
