# Gate 3 Novelty Audit — `hunter-1404.4856-interval-mpg-npconp` (`watch-1`)

- **UTC timestamp:** `2026-12-25T12:33:51Z`
- **Reviewer:** `watch-1` (strictly independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-3`, and Pro auditor `audit-5`; `watch-3` excluded)
- **Primary source:** Paul Hunter and Jean-François Raskin, *"Quantitative games with interval objectives"*, *FSTTCS 2014 / LIPIcs* **29**:365–377 (`doi:10.4230/LIPIcs.FSTTCS.2014.365`, `arXiv:1404.4856v1`, `CC-BY 3.0`), §4 Conjecture 1, p. 371.
- **Verdict:** **`PASS`** (0 prior resolutions placing general interval mean-payoff games in $\mathsf{NP} \cap \mathsf{coNP}$; **100% OpenAlex closure `5/5` [4 distinct works, closing Gate 2's #1 residual] and `PDFKit`-scanned 3/4 distinct OA citers = `73` pp. / `215,359` chars clean**)

## 1. Citation Graph Closure (`OA` / `OCv2` / `S2`)

- **OpenAlex `filter=cites:` (HTTP `200`, closed Gate 2 `429` gap — `5/5`, 0 citers in `2019–2026`):**
  - `W1960989064` (`LIPIcs.FSTTCS.2014.365` and `arXiv:1404.4856` unified): **`5/5`** fetched (= 4 distinct works):
    1. `W2897115502` — Reino Niskanen (2018), *Reachability games and related matrix and word problems* (Liverpool PhD thesis; timed out — see §4).
    2. `W2388209185` & `W2949480097` — Brenguier & Forejt (2016), *Decidability Results for Multi-objective Stochastic Games* (`arXiv:1605.03811`, scanned below).
    3. `W2337147848` — Brázdil, Forejt, & Kučera (2016), *Stability in Graphs and Games* (`LIPIcs.CONCUR.2016.10`, scanned below).
    4. `W1589996173` — Boker, Henzinger, & Otop (2015; Nov. 2025 arXiv `2511.22979`), *The Target Discounted-Sum Problem* (scanned below).
- **OpenCitations v2 (HTTP `200`):** `LIPIcs.FSTTCS.2014.365` `0`, `arXiv.1404.4856` `0`.
- **Semantic Scholar:** `ARXIV:1404.4856` returned `HTTP 429` — stopped cleanly without retry.

## 2. Full-Text `PDFKit` Scans (3 Distinct OA Citers, `73` pp. / `215,359` chars, space-normalized)

Scanned for `intervalmean-payoff`, `intervalobjective`, `1404.4856`, `hunter`, `raskin`, `conjecture1`:
- **`bf16_arxiv.pdf`** (`arXiv:1605.03811`, 36 pp., `94,800` chars): passing intro/ref mention of `[11]` (`intervalobjective=3`, `hunter=1`, `raskin=4`, `0` on `intervalmean-payoff`/`conjecture1`).
- **`bfk16_concur.pdf`** (`LIPIcs.CONCUR.2016.10`, 14 pp., `48,931` chars): bib-only citation (`intervalobjective=1`, `0` on `intervalmean-payoff`/`conjecture1`).
- **`bho25_arxiv.pdf`** (`arXiv:2511.22979`, Nov. 2025, 23 pp., `71,628` chars): bib-only citation (`intervalobjective=1`, discounted-sum target problem, `0` on `intervalmean-payoff`/`conjecture1`).

## 3. Mandatory Registries, `arXiv`, `GitHub` & `search_web`

- **Local `tools/novelty_grep.py`:** `1404.4856`, `"FSTTCS.2014.365"`, `"Hunter"`, `"Raskin"`, `"interval mean-payoff"`, `"mean-payoff games with interval"` → `40` unrelated lines across `27/692` files.
- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, **`534` URLs**, `0` hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"1404.4856"` `{}`, `"interval mean-payoff"` `{}`; `"Hunter"` (`18`) & `"interval objectives"` (`19`) all unrelated.
- **`lefttosolve.com/api/problems`:** HTTP `200` — `q=mean-payoff` `4` unrelated.
- **`hexagonmath.org/api/v1/works`:** HTTP `200` — `q=mean-payoff` `2`: `hexagon:2612.00833v2` (LP bounds, unrelated) and `hexagon:2612.07410v1` (*Total-payoff games in polynomial time* — abstract checked, reduces single-threshold total-payoff to single MPG, distinct from interval MPGs).
- **`arXiv API`:** `id_list=1404.4856` → `v1` sole version; `"interval mean-payoff"` `0`; `"interval objectives" AND "mean-payoff"` `1` (self); `au:Raskin AND interval AND payoff` `1` (self).
- **`HAL` JSON API:** `"1404.4856"` `0`, `"interval mean-payoff"` `0`.
- **`Zenodo`:** `"1404.4856"` `0`, `"interval mean-payoff"` `0`.
- **`DataCite`:** `1404.4856` `0`, `"interval mean-payoff"` `0`.
- **`Figshare`:** `interval mean-payoff games` `5` unrelated hits.
- **`GitHub` repos:** `1404.4856` `0`, `interval+mean-payoff+games` `0`.
- **`search_web` (3 queries):** `Quantitative games with interval objectives` / `Hunter Raskin` / `Conjecture 1`, `interval mean-payoff` `NP ∩ coNP` / `PSPACE`, `union of intervals` mean-payoff complexity — `0` prior proofs placing arbitrary-$r$ interval MPGs in $\mathsf{NP} \cap \mathsf{coNP}$.

## 4. Disclosed Residuals

- `livrepository.liverpool.ac.uk/3018108/1/201052026_Feb2018.pdf` (`Niskanen 2018` PhD thesis, *Reachability games and related matrix and word problems*): timed out (off-topic title).
- `S2` `HTTP 429` (stopped cleanly without retry); `DBLP` Anubis PoW; unauth `GH` code search; `GH` issues tail (G2 top 5/9 checked).
