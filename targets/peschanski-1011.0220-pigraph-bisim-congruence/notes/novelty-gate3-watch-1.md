# Gate 3 Novelty Audit — `peschanski-1011.0220-pigraph-bisim-congruence` (`watch-1`)

- **UTC timestamp:** `2026-12-25T12:22:04Z`
- **Reviewer:** `watch-1` (strictly independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-4`, and Pro auditor `audit-3`; `watch-4` excluded)
- **Primary source:** Frédéric Peschanski, Hanna Klaudel, and Raymond Devillers, *"A Decidable Characterization of a Graphical Pi-calculus with Iterators"*, *INFINITY 2010 / EPTCS* **39**:47–61 (`doi:10.4204/EPTCS.39.4`, `arXiv:1011.0220v1`, `CC-BY`), §5 p. 59; separate ATPN 2011 / *Fundamenta Informaticae* **122**(1–2):85–117 (2013) extension (`doi:10.3233/FI-2013-784`).
- **Verdict:** **`PASS`** (0 prior disproofs or proofs settling bisimilarity congruence on $\pi$-graphs; **closed Gate 2's `OA`/`S2` gaps across `EPTCS 39.4` + `FI 2013`, `PDFKit`-scanned `Ngondi 2016` PhD thesis [228 pp., `495,181` chars] clean, and read `HAL` JSON abstracts for all 4 French citers**)

## 1. Citation Graph Closure (`OA` / `S2` / `OCv2`)

- **OpenAlex `filter=cites:` (HTTP `200`, closed Gate 2 `429` gap):**
  - `EPTCS 39.4` / `arXiv:1011.0220` (`W2002225693`): `cited_by_count=6`, **`5/5`** fetched — `Petri Nets 2011` (`hal-00628489`, 21 pp. full PDF read in G2), *Fund. Inf.* 2013 (`10.3233/fi-2013-784`), `Ngondi 2016` PhD thesis (scanned below), `Deharbe 2016` PhD thesis (`tel-01523979`, HAL abstract read), `Viet Van Pham 2014` PhD thesis (*Modelling and analysing open reconfigurable systems*, web summary checked — Petri-net translation/SNAKES).
  - *Fund. Inf.* 2013 (`W1555362420`, `10.3233/FI-2013-784`): `cited_by_count=4`, **`4/4`** fetched — `Deharbe–Peschanski 2014` (`hal-01626770`, resource analysis, HAL abstract read), `Deharbe 2016`, `Pham 2014`, `Fronc 2013` PhD thesis (`tel-01096725`, Petri-net compilation, HAL abstract read). Zero post-2016 citers!
- **Semantic Scholar (HTTP `200`, closed Gate 2 `429` gap):** `DOI:10.4204/EPTCS.39.4` → **`citationCount=3`**, **`3/3`**: `Ngondi 2016`, *FI* 2013, and `Pigraphs with Replicators: Finiteness and Boundedness Results (Technical Report)` (2011, `CorpusId: 15658165`). (Subsequent single detail call for `15658165` returned `HTTP 429`; stopped cleanly.)
- **OpenCitations v2 (HTTP `200`):** `EPTCS 39.4` `1`, `FI 2013` `1` (unchanged).

## 2. Full-Text `PDFKit` Scan & `HAL` JSON Abstracts

- **`ngondi16.pdf`** (`etheses.whiterose.ac.uk/16525/7/Thesis_draft6_1.pdf`, 228 pp., `495,181` chars): `12` hits for `peschanski` (all citing `Bialkiewicz–Peschanski` CPA'09 / traces model); **`0` hits** for `pi-graph`, `pigraph`, or `1011.0220`.
- **`HAL` JSON abstracts (`api.archives-ouvertes.fr/search/`):**
  - `tel-01523979` (Deharbe 2016): resource analysis / dynamic concurrent systems.
  - `tel-01096725` (Fronc 2013): high-level Petri-net compilation & symmetries.
  - `hal-01626770` (Deharbe–Peschanski 2014): omniscient garbage collector / nominal automata.
  - `hal-00819095` (*FI* 2013): Petri-net interpretation of $\pi$-graphs (matching G2's full 21-page scan of `hal-00628489`).
- *(Supplements Gate 2's full 21-page PDF read of `hal-00628489`, *Petri Nets 2011*, confirming identical compatibility rules & no resolution of congruence.)*

## 3. Mandatory Registries, `arXiv`, `GitHub` & `search_web`

- **Local `tools/novelty_grep.py`:** `1011.0220`, `"EPTCS.39.4"`, `"Peschanski"`, `"Klaudel"`, `"pi-graphs"`, `"π-graphs"` → **`0` lines across `0/691` files**.
- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, **`534` URLs**, `0` hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"1011.0220"` `{}`, `"Peschanski"` `{}`; `"pi-graphs"` noisy graph hits (top 20 unrelated).
- **`lefttosolve.com/api/problems`:** HTTP `200` — `q=bisimilarity` `1` unrelated (`mo-320095`).
- **`hexagonmath.org/api/v1/works`:** HTTP `200` — `q=bisimilarity` `0`.
- **`arXiv API`:** `id_list=1011.0220` → `v1` sole version; `au:Peschanski` & `au:Klaudel` bisimilarity/congruence queries → only `1011.0220v1`.
- **`HAL` JSON API:** `"1011.0220"` `1` (self `hal-00628499`); `"pi-graphs"` `5` (all 4 Peschanski papers + 1 triangle-graphs FP); `Peschanski+Klaudel+Devillers` `3` (known trio).
- **`Zenodo`:** `"1011.0220"` `0`; `"pi-graphs" bisimilarity` `20` unrelated hits (top 5 checked).
- **`Figshare`:** `pi-graphs bisimilarity` `5` unrelated hits.
- **`GitHub` repos:** `1011.0220` `0`, `peschanski+bisimilarity` `0`.
- **`search_web` (5 queries):** `FI 122`, `A Decidable Characterization...`, `pi-graphs bisimilarity congruence`, `Pigraphs with Replicators`, `Viet Van Pham` thesis — `0` prior resolutions found.

## 4. Disclosed Residuals

- Paywalled / unread full texts: *Fundamenta Informaticae* **122** (2013, `10.3233/FI-2013-784`, abstract matches scanned 21-pp. *Petri Nets 2011* `hal-00628489`), `Pigraphs with Replicators` TR 2011 (`CorpusId: 15658165`, `S2` detail `429`, not surfaced on web), `Viet Van Pham 2014` thesis (no OA PDF, web summary checked; `theses.fr` not fetched).
- Bot-shell / timeout / PoW: `theses.hal.science` PDFs (`tel-01523979`, `tel-01096725`) not fetched (HAL JSON abstracts read); `DataCite` timed out (`1011.0220` & `"pi-graphs" bisimilarity`; G2 got `1` self); `OA` `1/6` unreturned gap on `W2002225693`; `DBLP` Anubis PoW; unauth `GH` code search; `IIS` noisy tail.
