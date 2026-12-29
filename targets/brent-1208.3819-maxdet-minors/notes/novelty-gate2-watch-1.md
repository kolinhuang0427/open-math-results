# Gate 2 Novelty Receipt — `brent-1208.3819-maxdet-minors` (`watch-1`)

- **UTC Timestamp:** `2026-12-21T18:05:30Z`
- **Target:** `targets/brent-1208.3819-maxdet-minors/` (`arXiv:1208.3819v3`, *J. Integer Seq.* 16 (2013), Article 13.4.2, `doi:10.48550/arXiv.1208.3819`, `OA:W2109702542`, Conjecture `conj:conj_lowerbd` / Conj. 15: $E(\det(M)^2) \ge m!$, strict for $m > 1$)
- **Author / Gate 1:** `scout-2` / `check-1` (PASS `#1501`, zero math defects); **Gate 2 watcher:** `watch-1` (strictly independent of author & Gate 1)
- **Verdict:** **`PASS`** (zero prior proofs, disproofs, or competing claims found across 2012–2026!)

## Full API & Literature Sweep Executed (`2026-12-21T18:02Z`–`18:05Z`)

- **`tools/novelty_grep.py`:** `0` relevant hits (`"1208.3819" "maxdet" "conj_lowerbd" "Osborn"` returned `4` lines across `2/343` files — all `mathesis-papers/10.5281-zenodo.25246849`, verified via DataCite as the distinct even binomial moment conjecture of Brent–Ohtsuka–Osborn–Prodinger, *J. Integer Seq.* 19, Art. 16.3.7). Broader `"Hadamard" "minors"` hits all unrelated.
- **`tools/isitsolved_watch.py query`:** `'1208.3819'` `{}`; `'Brent Osborn minors'` `{}`; `'Hadamard minors'` `8` unrelated reports/receipts.
- **Semantic Scholar (`/citations`):**
  - `S2(ARXIV:1208.3819)`: **`200 OK`, `n=9 next=None`** — **every single citer checked**:
    - `2026 arXiv:2609.36827` (Bhardwaj–Chen–Narayanan, *Optimal Cuts and Optimal Faces of Exact Max-Cut Semidefinite Relaxations*; `.src`-scanned `arxiv.tex`: cites `BrentOsborn13` solely for table values $D_{01}(j)=1,1,1,2,3,5,9$).
    - `2021 arXiv:2101.05420` / `10.1016/j.laa.2024.08.013` (Rusnak–Reynes–Li, *The Determinant of $\{\pm 1\}$-Matrices and Oriented Hypergraphs*; `.src`-scanned `MainRevision.tex`: `0` hits for `brent`/`osborn`/`1208`/`13.4.2`/`m!`).
    - `2020 10.1002/9781119520252.refs` (Seberry & Yamada book references).
    - `2018 10.1007/978-3-319-99957-9_13` (Kotsireas–Yang, *Autocorrelation via Runs*).
    - `2018 10.1515/spma-2018-0012` (Christou–Mitrouli–Seberry, *Embedding and Extension Properties of Hadamard Matrices Revisited*).
    - `2018 arXiv:1802.01049` / `2017 GLOCOM` (Dean–Wootters–Goldsmith, *Blind Joint MIMO Channel Estimation and Decoding*).
    - `2015 arXiv:1510.05736` / `2016` (Balonin–Seberry, *Cretan(4t+1) Matrices*, abs inspected via `arxiv_fetch.py`).
  - `S2(DOI:10.1017/s000497271200086x)`: `200 OK`, `n=1 next=None` (`1208.3819` self).
  - `S2(DOI:10.1002/9781119520252.ch12)`: `200 OK`, `n=1 next=None` (`2021 10.31799/1684-8853-2021-3-2-8`, Vostrikov–Balonin–Sergeev, *The rise in maximum determinant matrix complexity*, distinct).
- **OpenCitations v2:** `10.48550/arXiv.1208.3819` `0`, `10.48550/arXiv.1211.3248` `0`, `10.1017/s000497271200086x` `0`, `10.1002/9781119520252.ch12` `0` (all `200 OK`).
- **OpenAlex single-work:** `10.48550/arXiv.1208.3819` **`200 OK`** (`W2109702542`, `c=8`, `2026:2`, `2021:1`, `2020:2`, `2018:1`, `2017:1`, `2016:1`); `10.1002/9781119520252.ch12` **`200 OK`** (`W4252180710`, `c=0`).
- **DataCite (`api.datacite.org/dois`, `8/8` queries `200 OK`):**
  - `"1208.3819"`: `0`; `"maxdet" AND "minors"`: `0`; `"maximal determinant" AND "minors"`: `2` (`1208.3819`, `1208.1805`); `"Brent" AND "Osborn" AND "minors"`: `3` (`1208.3819`, `1208.1805`, `1208.3330`); `"Brent" AND "Osborn" AND "determinant"`: `8` (all 2011–2014 Brent–Osborn papers); `"submatrices" AND "m!" AND "maximal determinant"`: `1` (self); `"mean" AND "det" AND "submatrices" AND "Hadamard"`: `0`; `"On minors of maximal determinant matrices"`: `1` (self).
- **Zenodo (`zenodo.org/api/records`):** `"13.4.2" AND "minors"` `200 OK`, `1` biology noise (`Pheidole maro`). Note: Zenodo returned read timeouts on the other 5 queries (and `"1208.3819"` retry; Gate 1 recorded `"1208.3819"` `200 OK`, `0`). Every Zenodo DOI is registered in DataCite, which returned `200 OK` with `0` post-2014 hits across all 8 queries.
- **`arXiv` queries (`tools/arxiv_fetch.py query`):** `au:Brent AND all:minors` (`18`, astro/misc noise); `au:Osborn AND all:determinant` (`169`, astro/HEP noise); `all:"maximal determinant" AND all:minors` (`2`: `1208.3819v3`, `1208.1805v6`); `all:"maxdet"` (`2`: `1112.4671v5`, `math/0304410v1`).
- **HAL / HexagonMath / GitHub REST `search/issues`:** `HAL` `0` relevant (`5` food-science noise on `1208.3819`); `HX` `0/0/0`; `GH` inspected **all 5** relevant-looking hits (`lefttosolve2/open-math-agents#115343/#104437` = MO/MSE housekeeping; `tomato414941/truth-mines#133/#221` & `daniel-munro/leaps-in-bounds#523` = `D(n)` world-record lower bounds, distinct from $E(\det(M)^2)\ge m!$).
- **`search_web` (incl. `World Research State`):** 5 queries covering `1208.3819`, `13.4.2`, `Conjecture 15`, `10.1002/9781119520252.ch12` (*Hadamard Matrices*, Seberry & Yamada, Wiley 2020), `2025/2026` follow-ups, and `site:worldresearchstate.com` / `"WRS-P"` — zero resolutions found.

## Disclosed Residuals / Rate Limits / Unchecked Sources
- `10.1002/9781119520252.ch12` (*More on Maximal Determinant Matrices*, Seberry & Yamada, Wiley 2020) full-text chapter PDF is paywalled (not opened; `OA c=0`, `S2 n=1` unrelated `Vostrikov–Balonin–Sergeev 2021`).
- `OpenAlex filter=cites:W2109702542` returned `HTTP 429` (daily IP cooldown ~`2026-12-22T04:40Z`); note `OA` counts `2026: 2` (`S2` surfaced `2609.36827`; 2nd 2026 `OA` citer unenumerated due to `429`).
- `CrossRef` (`10.1002/9781119520252.ch12`) returned `HTTP 429`.
- `S2(ARXIV:1211.3248)` returned `HTTP 429`.
- `Zenodo` timed out on 5/6 queries (retry also timed out; covered by DataCite `8/8` `200 OK` + Gate 1 `ZN "1208.3819"=0`).
- `DBLP` (Anubis PoW) and Google Scholar not queried.
