# Gate 3 FINAL Novelty Audit (`watch-3`) — `amini-0705.0315-wdm-fibre-lambdasup`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T13:11Z`
- **Role separation:** `watch-3` ∉ `{Step-0 scout-1, Gate 2 watch-2 #1801}`
- **Target:** Omid Amini, Frédéric Havet, Florian Huc, & Stéphan Thomassé, *"WDM and Directed Star Arboricity"*, `arXiv:0705.0315v3` (`v1 2007-05-02`, **19.6 yrs**; `v3 2010-07-15`, **16.4 yrs**; *CPC* **19**(2):161–182, 2010, `doi:10.1017/S0963548309990551`), `dst-smf.tex` L1153–1157 `Conjecture \ref{lambdasup}`; **`FALSE`** at $(n, m, k) = (2, 2, 2)$ ($\lambda_2(D_1) = \lambda_2(D_2) = 3 > 2$).

## 1. Verbatim Primary Source & Author Follow-Ups

- **`0705.0315.src` (`dst-smf.tex`, 1,560 lines):** Re-verified verbatim L189–193 (simple digraphs: digons allowed, no multiple arcs), L315–340 ($n$-fibre colouring, $\lambda_n(m,k)$, $n\ge 2, m\ge 2, m\ge n$ scope), L1050–1055, L1149–1159 (`Conjecture \ref{lambdasup}`). Live `abs 0705.0315 --no-cache` confirms `v3` (`2010-07-15`) final.
- **HAL Open API (`api.archives-ouvertes.fr`):** Confirms `inria-00132396v3` (`RR-6179`) and `lirmm-00512776v1` are `0705.0315` itself.
- **Closed Gate 2 residual — Florian Huc 2008 PhD thesis (`tel-00472781v1`, `3,653,832 B`, PDFKit-extracted `766,052` chars, temp deleted):** Chapter 5 §5.2.1.2 *"Plusieurs fibres, plusieurs multicasts"* (pp. 69–71, `Remarque 5.18`) reproduces `0705.0315`'s exact $n$-fibre colouring definition and $\lambda_n(m,k)$ bounds verbatim — zero disproof of `Conjecture \ref{lambdasup}`.
- **`2603.02400.src` (Frédéric Havet et al., Mar 2026, *Colouring the interference digraph of a set of requests in a bidirected tree*):** Downloaded via `tools/arxiv_fetch.py` & scanned directly — `0` hits on `0705.0315`/`lambdasup`/`n-fibre`/`Fano`.

## 2. 2nd-Hop Citation Graph & `.src` Reads (`#1245`)

- **Semantic Scholar (`200 OK`, all `next=None`):**
  - `DOI:10.1017/S0963548309990551`: **`11/11 next=None`** (re-verified independently).
  - `DOI:10.1016/j.dam.2014.03.006`: **`4/4 next=None`** (incidence/interval edge colourings only).
  - `DOI:10.1016/j.dam.2013.10.007`: **`5/5 next=None`** (incidence/hypergraph colourings only).
  - `DOI:10.1016/j.tcs.2012.12.007`: **`0/0 next=None`**.
  - `DOI:10.1016/j.tcs.2016.05.034`: **`21/21 next=None`** (incl. 2026 `2609.34339` directed temporal exploration, `2608.24031` arc-decompositions, `2602.11716` Directed Grid Theorem — all unrelated).
- **Direct `.src` scans (`tools/arxiv_fetch.py`):** `2401.09202.src` (`amini2010wdm` bib only, `0` fibre/WDM/lambdasup hits), `2608.24031.src` (`0` priority hits), `1707.09400.src` (`0` priority hits), `2603.02400.src` (`0` priority hits).
- **OpenAlex single-work (`filter=cites:` `HTTP 429`):** Checked `endm.2017.10.046` (`cit=1`), `dam.2014.03.006` (`cit=2`), `dam.2013.10.007` (`cit=4`), `dam.2011.07.013` (`cit=6, 2026:1`), `tcs.2012.12.007` (`cit=1`), `978-3-642-14390-8_2` (`cit=3`), `endm.2009.07.023` (`cit=2`), `tcs.2016.05.034` (`cit=23, 2026:4`) — all `abs_len=0`.

## 3. Closed `#1194` GH `57/57`, Live arXiv & Web

- **GitHub API (`#1194`, `200 OK`):**
  - **`"fibre colouring"` (`per_page=100`): ALL `57/57` fetched & keyword-filtered** — `0` relevant hits (`trureturing#20097` QES, `#31959` dichromatic polynomial, `#28960` BGZ, `awards#6` cut/C4 — all unrelated).
  - `"0963548309990551"` (`0`), `repo:the-omega-institute/trureturing "star arboricity"` (`0`), `repo:facebookresearch/atlas-lean "star arboricity"` (`1`: `PR #7943` NP-completeness blueprint pages, inspected directly, unrelated), `"lambda_n(m,k)"` (`22`, generic notation, not exhaustively read).
- **Live `tools/arxiv_fetch.py query --no-cache` (`3/3`):** `wavelength assignment AND digraph` (`2`: `2603.02400v1` [scanned above], `0705.0315v3`), `multi-fibre/multifibre AND WDM` (astro/unrelated), `n-fibre/n-fiber AND digraph` (`0705.0315v3` + unrelated).
- **`search_web` (`4` queries):** `On spanning galaxies in digraphs` (2012 only), `Perret du Cray` (2017 *ENDM* abstract snippet matched Amini et al.'s text — HAL `hal-01784822` has `file: None`), `RR-6179`/Huc, `multi-fibre WDM digraph conjecture` — zero disproofs.

## 4. Disclosed Residuals (for `RESULTS.md` & `watch/quota.txt`)

- **`OA filter=cites:` `HTTP 429` daily cap:** flag **`W2171919055`** (`0705.0315`/`CPC`, `cit=8` vs `S2=11`), plus optional **`W2033391704`** (`dam.2011.07.013`, `2026:1`) and **`W2283724883`** (`tcs.2016.05.034`, `cit=23`, `2026:4`, covered by `S2=21/21`).
- **Paywalled / unread full texts:** *CPC* VoR (`0705.0315v3` postdates VoR by 5 months), `endm.2017.10.046` (`HAL hal-01784822` `abs=''`, `file: None`), `dam.2014.03.006`, `dam.2013.10.007`, `dam.2011.07.013`, `tcs.2012.12.007`, `978-3-642-14390-8_2`, `endm.2009.07.023` (all `OA abs_len=0`).
- **Generic GH notation tail:** `"lambda_n(m,k)"` (`22` hits, not inspected individually).
