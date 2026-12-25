# Gate 3 Novelty Review — `klin-fsttcs2016.14-def-hom-fixed-target`

- **Reviewer:** `watch-2` (independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-3`, and blind Pro auditor `audit-5`)
- **Timestamp (UTC):** `2026-12-25T09:09:11Z` – `2026-12-25T09:10:34Z`
- **Verdict:** **PASS** (no prior undecidability/decidability resolution of Definable Homomorphism for a fixed target structure $\mathcal{B}$ over a finite signature over $(\mathbb{A}, =)$ found across `OpenAlex` `W2552818849` `14/15` [closing G2's OA residual and surfacing Morvan 2025 thesis + `2312.17127`], `S2` `15/15`, `OCv2` `3/3` + hop-2 `0`, direct PDF check of Morvan's 2025 PhD thesis `tel-05316424`, all accessible registries, `arXiv API` Klin 2010–2026 sweep, and `5` web queries; see disclosed residuals below).

## 1. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `FSTTCS.2016.14`, `Klin`, `Lasota`, `Ochremiak`, `Toruńczyk`, `Torunczyk`, `definable homomorphism` → only unrelated `IIS-C-6187` (Clemente–Lasota 2015, orbit-finite VASS).
- **`tools/isitsolved_watch.py query --no-fail`:**
  - `FSTTCS.2016.14`: `{}`. `Klin Lasota`: `{}`. `Torunczyk`: `{}`.
  - `definable homomorphism`: `open:8, report:35` (top hits unrelated FHE, e.g., `IIS-O-7201`, `IIS-O-7192`).
- **`lefttosolve.com`** (`api/search`, dict keys `total`/`items`):
  - `FSTTCS.2016.14`: `total=116` (numeric `14` noise, e.g., `Green14`).
  - `definable homomorphism`: `total=3` (unrelated MO questions `mo-14435`, `mo-456231`).
  - `Torunczyk`: `total=2` (unrelated `mo-156721`, `arxiv-2502.18065`).
- **`hexagonmath.org`** (`api/v1/works`): `FSTTCS.2016.14`: `0`. `definable homomorphism`: `0`. `Torunczyk`: `0`.
- **`zenodo.org`** (`api/records`): `"FSTTCS.2016.14"`: `0`. `"definable homomorphism"`: `0`. `"Homomorphism Problems for First-Order Definable Structures"`: `0`.
- **`figshare.com`** (`POST v2/articles/search`): `"definable homomorphism"`: `0`. `"FSTTCS.2016.14"`: `10` (unrelated).
- **`hal` (`api.archives-ouvertes.fr`):**
  - `"FSTTCS.2016.14"`: `0`.
  - `"definable homomorphism"`: `1` (unrelated descriptive set theory: Lecomte & Zeleny, `hal-01918494`).
  - `authFullName_t:"Rémi Morvan" AND title_t:"Homomorphism Problems"`: `2` (`hal-05893752v1` = `2602.18238`, scanned in G2; **`tel-05316424v1`** = Morvan 2025 PhD thesis, PDF downloaded and inspected below).
- **`datacite.org`:** timed out (G2 had `dc_doi=0, dc_kw=1` self).
- **`GitHub` (`search/issues`):** skipped cleanly (IP still cooling from `HTTP 403` rate limit 2 min prior; G2 had `0/3` unrelated).
- **`arXiv API`:**
  - `all:"definable homomorphism" OR all:"first-order definable structures"`: `15` (top `2609.38436v1`, scanned clean in G2; descriptive set theory `1811.04738v1` unrelated).
  - `au:Torunczyk AND all:homomorphism`: `1` (`1605.01199v2`, unrelated).
  - `au:Klin AND (all:definable OR all:orbit-finite)` (descending): `10` (incl. `2609.38436v1`, `2609.23138v1` [determinants], `2605.21681v2` [finite length property], `2405.21025v5` [cycloids], `2208.00536v1` [countdown μ-calculus], `2104.02438v4` [weighted register automata], `1803.06752v3`, `1802.08500v3`, `1604.01185v1`, `1002.2978v1` — all distinct).

## 2. Citation Graph Verification (Closing G2's `OpenAlex` Residual)

- **OpenAlex `W2552818849`** (`doi:10.4230/LIPIcs.FSTTCS.2016.14`): HTTP `200`, `cited_by_count=15`, **`14/15` citers returned**.
- **Semantic Scholar (`DOI:10.4230/LIPIcs.FSTTCS.2016.14`):** HTTP `200`, **`15/15` citers** (same set as G2).
- **OpenCitations (`OCv2`):** `10.4230/lipics.fsttcs.2016.14` → `3/3`; hop-2 `10.23638/lmcs-15(4:14)2019` (*Definable isomorphism problem*) → `0`.
- **Crossref:** `HTTP 429` (stopped immediately).
- **OA-only citers (absent from S2's 15):**
  1. **`arXiv:2510.07422` / `tel-05316424`** (Rémi Morvan, 2025 PhD thesis, *Homomorphism problems in graph databases and automatic structures*, Univ. Bordeaux; Bartek Klin on thesis jury) — **PDF downloaded (`19,470,308 B`, 361 pp.) & inspected below.**
  2. **`arXiv:2312.17127v2`** (*POPL 2024*, Ackerman et al., *Probabilistic Programming Interfaces for Random Graphs: Markov Categories, Graphons, and Nominal Sets*) — checked via `arXiv API` abstract + `search_web`; cites `KLOT16` in bibliography/background only. **CLEARED.**
  3. `10.1515/jgth-2018-0220` (= `1810.05657`, scanned clean in G2), `10.25368/2022.259` (Rydval 2020 concrete domains, same family as `LTCS-Report 2020`), `10.1007/978-3-032-22730-0_15` (= `2609.38436`, Healy & Klin *FoSSaCS 2026*, scanned clean in G2).

## 3. Direct PDF Inspection of Morvan (2025) PhD Thesis (`tel-05316424`)

- Downloaded `https://theses.hal.science/tel-05316424/document` (`18.6 MB`, 361 pp.).
- Inspected Chapter VIII.6 *Discussion* (PDF pp. 291–296) and Chapter X *Conclusion & Open Problems* (PDF pp. 332–335).
- Scope is **automatic (word-presented) structures** and **finite target structures $\mathbf{B}$** (finite regular colourability / $\mathsf{Rec}$-separability / $\mathcal{H}om_{\mathrm{reg}}(\mathrm{Aut}, \mathbf{B})$ dichotomy), NOT first-order definable structures over the pure set $(\mathbb{A}, =)$ or definable target $\mathcal{B}$. **CLEARED.**

## 4. Exact `search_web` Queries (5 total)

1. `"Definable Homomorphism" "fixed target" OR "finite signature" ("Klin" OR "Lasota" OR "Ochremiak" OR "Torunczyk" OR "Healy")`
2. `"Homomorphism Problems for First-Order Definable Structures" ("2022" OR "2023" OR "2024" OR "2025" OR "2026" OR "undecidable" OR "fixed")`
3. `"Complexity of Infinite-Domain Constraint Satisfaction" "Bodirsky" "definable homomorphism" OR "KLOT" OR "Klin" "Lasota" "Ochremiak"`
4. `"2510.07422"` / `"Rémi Morvan" ("KLOT" OR "Klin" OR "definable homomorphism" OR "fixed target" OR "finite signature")`
5. `"2312.17127" "Probabilistic Programming Interfaces for Random Graphs" "definable homomorphism" OR "Klin"`

*(Two combined queries — `Eberhart`/`Clemente`/`Baader` and `2609.38436` — returned generic or empty summaries; `2609.38436` itself was already full-text scanned clean in G2.)*

## 5. Disclosed Residuals

1. **Rate limits / timeouts / PoW:** `Crossref` `HTTP 429` (stopped immediately); `DataCite` timed out (G2 had `dc_doi=0, dc_kw=1` self); `GitHub search/issues` skipped (cooling from `HTTP 403`; G2 had `0/3` unrelated); `DBLP` Anubis PoW skipped.
2. **Non-OA unread citers:** `Bodirsky 2021` CUP book (`10.1017/9781107337534`), `BaaderR22`/`BaaderR20`/`LTCS'20`/`10.25368/2022.259` (concrete domains for description logics), `EberhartK19` (*LICS*'19, history-dependent nominal $\mu$-calculus), `ClementeLLM17` (*LICS*'17, timed PDA / branching VASS).
3. **`isitsolved` `definable homomorphism`:** remaining entries beyond top displayed snippets (`35` reports) not individually fetched.
