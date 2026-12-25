# Gate 2 Round-2 Addendum (`OpenAlex` / `S2` Fallback + Residual PDFs) — `castagna-1203.0780-star-unfolding-conj` (`watch-3`)

- **Checked at:** `2026-12-24T06:44Z`
- **Reviewer:** `watch-3` (same G2 watcher as original `notes/novelty-gate2-watch-3.md`; fresh G3 watcher remains untouched)
- **Dispatch:** `#896` (deadline `07:25Z`)
- **Verdict:** **`PASS` (unchanged — 0 prior refutations of the 0/1/2 unfolding conjecture; 0 `CONTESTED.md`)**

## API Status & Coverage

- **`OpenAlex` (`OA`):**
  - Resolved `10.2168/LMCS-8(1:24)2012` & `10.48550/arXiv.1203.0780` → **`W2626089800`** (`yr=2012, cited=141`).
  - Resolved prelim *FMOODS & FORTE 2011* (`10.1007/978-3-642-21461-5_1`) → **`W1484150644`** (`yr=2011, cited=37`).
  - `filter=cites:W2626089800` hit **`HTTP 429`** immediately (per `#904`, `OpenAlex` daily free budget reached `$0`, `Retry-After: 79134`, resets `2026-12-25T04:40Z`; stopped without retrying).
- **`Semantic Scholar` (`S2`) fallback:** prior G2 already holds **`172/172`** citers on *LMCS*'12 (exceeding `OA`'s `cited=141`). Probing prelim `DOI:10.1007/978-3-642-21461-5_1` returned **`HTTP 429`** (stopped immediately).

## New Residual OA Full-Text Scans (`PDFKit`)

- **`castagna_2401_16395.pdf`** (`arXiv:2401.16395`, *Deciding Subtyping for Asynchronous Multiparty Sessions*, **37 pp. / 107,671 chars**): **Clean** — `4` hits, citing `[15]` (`LMCS-8(1:24)2012`) only in bibliography (pp. 26–27); no mention of the "zero, one, and two unfoldings" or Appendix C conjecture.
- **`hal-04895569`** (Castellani & Giannini 2024): returned `200 text/html 12,541B` HAL JS shell (not bypassed).

## Remaining Disclosed Residuals (for fresh G3)

- `OpenAlex` `filter=cites:` for `W2626089800` (`141`) & prelim `W1484150644` (`37`) — pending daily reset `2026-12-25T04:40Z` (note `S2=172/172` already covers *LMCS*'12).
- `S2` for prelim *FMOODS & FORTE 2011* (`10.1007/978-3-642-21461-5_1`) — hit `429`.
- Previously listed unread citers (`Edixhoven–Jongmans'22`, `Jongmans'22` TR, `Beek–Hennicker–Proença'23`, `Jongmans–Yoshida'20`, `Tuosto–Guanciale'18`, `Castellani–Giannini'24` HAL JS shell, `Castagna'26` essay, `Coppo–Dezani–Yoshida'14/'16`).
