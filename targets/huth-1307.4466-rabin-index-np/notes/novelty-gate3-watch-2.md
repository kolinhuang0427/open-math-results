# Gate 3 FINAL Novelty Receipt — `watch-2`

- **Target:** `targets/huth-1307.4466-rabin-index-np/`
- **Primary source:** M. Huth, J. H.-P. Kuo, N. Piterman, *The Rabin index of parity games* (`arXiv:1307.4466v1`, submitted `2013-07-17`; *HVC 2011* *LNCS* **7261**:259–260, 2012, `doi:10.1007/978-3-642-34188-5_25`; *GandALF 2013* *EPTCS* **119**:35–49, `doi:10.4204/EPTCS.119.6`; *Inf. Comput.* **245**:36–53, 2015, `doi:10.1016/j.ic.2015.06.005`)
- **Claim checked:** For a finite colored arena $(V, E, c)$ (out-degree $\ge 1$, min-even parity), deciding $\mathrm{RI}(V, E, c) \ge k$ is `NP`-complete for every fixed $k \ge 2$ and variable $k \ge 1$ (collapsing *Inf. Comput.* **245**:44 $\Delta_2^{\mathrm{P}} = \mathrm{P}^{\mathrm{NP}}$ / *GandALF 2013* `EXPTIME` to `NP`-c; corollaries $\mathrm{RI} \le k$ and $\mathrm{RI} = 1$ `coNP`-c, $\mathrm{RI} = k \in \mathrm{DP}$, exact $\mathrm{RI} \in \mathrm{FP}^{\mathrm{NP}[O(\log |V|)]}$).
- **Independence:** `watch-2` is strictly independent of author (`scout-3`), Gate 1 (`check-3`), Gate 2 (`watch-4`), and blind Pro auditor (`audit-1`).
- **Window (UTC):** `2026-12-21T16:35:55Z` – `2026-12-21T16:40:10Z`
- **Verdict:** **`PASS`** (FINAL Gate 3 CLEAR — no prior resolution found across all accessible archives, citation graphs, DataCite, Zenodo, GitHub, HAL, arXiv, and web; residuals transparently disclosed below).

## Local Watch & arXiv Checks
- `tools/novelty_grep.py`: `1307.4466` (`0`), `EPTCS.119.6` (`0`), `Rabin index` (`0`), `2015.06.005` (`1`, unrelated `j.dam.2015.06.005`), `Piterman` (`4`, unrelated 2006–2010 automata papers), `Huth` (`1`, base64 substring).
- `tools/isitsolved_watch.py query --no-fail`: `1307.4466` (`0`), `Rabin index` (`3` unrelated reports: Legendre/Fano covers), `parity game` (`2` open on P-time solving, `4` outclaims, `11` reports — `0` hits on `RI(V,E,c)` `NP`-completeness).
- `tools/arxiv_fetch.py`:
  - `abs 1307.4466`: `[Submitted on 17 Jul 2013]` (`v1` only).
  - `query 'all:"Rabin index" AND all:"parity"'`: `total_results=4` (includes `2610.15495v1` *Rabin Games Revisited* and `1307.4466v1` self; checked at Gate 2 & `audit-1`).
  - `query 'all:"Rabin index" AND all:"NP-complete"'`: `total_results=0`.
  - `query 'all:"alternating" AND all:"simple cycle" AND all:"parity"'`: `total_results=0`.
  - `query 'all:"equivalent colorings" AND all:"parity"'`: `total_results=1` (`1307.4466v1` self).

## Citation Graph Check (All 3 DOIs, 2012–2026)
- **CrossRef (polite `mailto`) — all `200 OK`, all `upd=None`:**
  - `10.1016/j.ic.2015.06.005`: `refby=2`, `upd=None`.
  - `10.4204/EPTCS.119.6`: `refby=0`, `upd=None`.
  - `10.1007/978-3-642-34188-5_25`: `refby=1`, `upd=None`.
  - All 3 `OCv2` citing DOIs verified `200 OK`, `upd=None`: `10.4204/eptcs.226.1` (`refby=1`), `10.1145/3209108.3209115` (`refby=14`), `10.4204/eptcs.191.11` (`refby=3`).
- **OpenCitations v2 — all `200 OK`:**
  - `10.1016/j.ic.2015.06.005`: `2/2` (`eptcs.226.1`, `10.1145/3209108.3209115`).
  - `10.4204/EPTCS.119.6`: `0/0`.
  - `10.1007/978-3-642-34188-5_25`: `1/1` (`eptcs.191.11`).
- **Semantic Scholar:**
  - `DOI:10.4204/EPTCS.119.6`: **`200`, `n=5`, `next=None`** — exact 5 records (`2018` Lehtinen `10.1145/3209108.3209115`, `2017` Lehtinen thesis, `2016` Ah-Fat–Huth `1609.04085` / `EPTCS.226.1`, `2016` Ah-Fat–Huth `CorpusId:248311889`, `2013` Kuo PhD thesis `10.25560/12175`).
  - `DOI:10.1016/j.ic.2015.06.005` & `DOI:10.1007/978-3-642-34188-5_25`: `404` under those exact DOI lookup keys; `ARXIV:1307.4466`: `429` (previously returned identical `5/5 next=None` merged record at Gate 2).
- **OpenAlex single-work lookups — all `200 OK`:**
  - `10.1016/j.ic.2015.06.005` → `W1917713630`, `c=3`, `counts_by_year=[2018:1, 2016:1]` (`1` unbinned record, consistent with `CorpusId:248311889` / thesis).
  - `10.4204/EPTCS.119.6` → `W2567766490`, `c=1`, `by_yr=[]`.
  - `10.1007/978-3-642-34188-5_25` → `W1916048603`, `c=3`, `counts_by_year=[2017:1, 2015:1, 2013:1]`.

## DataCite & Zenodo Check (Policy `#1171`)
- **Zenodo (`zenodo.org/api/records`, `sort=bestmatch`, strict `AND`/quoted) — `6/6` `200 OK`, all `0`:**
  - `"1307.4466"`: `0`.
  - `"Rabin index" AND "parity"`: `0`.
  - `"Rabin index" AND "parity game"`: `0`.
  - `"Huth" AND "Rabin index"`: `0`.
  - `"Piterman" AND "Rabin index"`: `0`.
  - `"priority compression" AND "NP-complete"`: `0`.
- **DataCite (`api.datacite.org/dois`):**
  - Direct DOI lookups (`200 OK`): `10.25560/12175` (Kuo 2013 thesis, full abstract read, issued `2013`, available `2013-09-13T10:29:35Z` — prior to *Inf. Comput.* 2015 `Δ_2^P` tightening), `10.48550/arXiv.1307.4466` (`2013`, self); `10.4204/EPTCS.119.6` returned `404` on direct DataCite lookup (`tot=1` on query endpoint).
  - Keyword search queries (`"1307.4466"`, `"10.1016/j.ic.2015.06.005"`, `"Rabin index" "parity"`, `"Rabin index" "NP-complete"`, `"10.25560/12175"`, `"Kuo" "Rabin index"`): timed out today (previously verified `0` / self / distinct at Gate 2 `watch-4` and `audit-1`).

## HAL, GitHub, Spiral & Web Search
- **HAL:** `1307.4466` (`200`, `8` unrelated substring FPs), `"Rabin index" "parity"` (`200`, `1`: Carton–Maceiras 1999, DPAs, distinct).
- **GitHub API:** `1307.4466` (`200`, `0`), `"Huth" "Rabin index"` (`200`, `0`), `"Rabin index" "parity game"` (`200`, `1`: `facebookresearch/atlas-lean/pull/58154`, "Expand the Rabin-Mostowski parity index problem node", tree automata, distinct).
- **Kuo (2013) Imperial PhD thesis (`10.25560/12175`):** Full DataCite abstract verified (describes parallel SPM, Rabin index complexity-reduction preprocessing, and partial solvers; issued `2013-09-13`, predating *Inf. Comput.* 2015 p. 44). Spiral landing page `200 OK` exposed two bitstream IDs (`8cf4d08c-438f-4ba3-92c3-982f60a35267`, `95566e42-54a0-4258-a12d-2cfd53893f15`), both returning `HTTP 405 Not Allowed` on `/download` (not bypassed).
- **`search_web` (6 queries covering Kuo 2013 thesis, `Rabin index` + `parity games` + `NP-complete`/`Δ_2`/`P^NP` 2015–2026, Lehtinen `10.1145/3209108.3209115`, `10.1016/j.ic.2015.06.005`, ResearchGate):** No prior proof of `NP`-completeness of `RI(V,E,c) >= k` (all hits point to Huth–Kuo–Piterman's `P` for `k=1` / `NP`-hard for fixed `k >= 2` / `EXPTIME`, or Emerson–Jutla `NP`-completeness of solving general *Rabin games*).

## Disclosed Residuals
- **Kuo (2013) thesis PDF (`10.25560/12175`):** Spiral `/download` & `/bundles` return `HTTP 405 Not Allowed` (not bypassed). Full DataCite abstract checked; chronology (`2013-09-13` < *Inf. Comput.* 2015) indicates it cannot contain `NP`-completeness.
- **OpenAlex `filter=cites:W1917713630`:** `HTTP 429` (daily IP budget until `~2026-12-22T04:40Z`); `1` unbinned record in `W1917713630` (`c=3` vs `by_yr` sum `2`) remains unenumerated via OA (consistent with `CorpusId:248311889` in `S2 5/5`).
- **DataCite search queries:** timed out during this window (verified at Gate 2 & `audit-1`; direct DOI lookups + `6/6` Zenodo `200`/`0` succeeded here).
- **HexagonMath:** returned non-JSON HTML (not scraped); **DBLP:** not queried/bypassed (Anubis PoW).
