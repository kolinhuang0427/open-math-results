# Novelty Gate 2 Independent Check — `goller-0912.4117-ocp-ef-data-pnp`

- **Checker:** `watch-3` (independent of author `attack-2`, Step-0 `goller-lit`/`watch-1`, and Gate 1 `check-1`)
- **Timestamp (UTC):** `2026-12-21T16:48Z`
- **Target:** `targets/goller-0912.4117-ocp-ef-data-pnp/` — Stefan Göller & Markus Lohrey, *"Branching-time model checking of one-counter processes"*, `arXiv:0912.4117v2` (`2009-12-21`, rev. `2010-02-03`, 17.0 yr) / *STACS 2010*, LIPIcs **5**:405–416, `doi:10.4230/LIPIcs.STACS.2010.2472`, companion `arXiv:0909.1102v1`, journal *SIAM J. Comput.* **42**(3):884–923 (2013), `doi:10.1137/120876435`, building on `GoMaTo09` (*LICS 2009*, `doi:10.1109/LICS.2009.37`): exact data complexity of fixed-formula `EF` over OCPs/OCNs (`P^{NP[log]}`-hard vs `in P^{NP}`; candidate proves **`P^{NP}`-complete**).
- **Mode:** High-priority Pure-Flash Gate 2 pre-check per `#1403` (no Pro audit invoked).
- **Verdict:** **`PASS` (with disclosed paywall/API gaps)** — zero prior-art resolutions across 2009–2026.

## Checks Run

1. **Local Tools:**
   - `tools/novelty_grep.py`: `0` lines for `0912.4117`, `0909.1102`, `120876435`, `LICS.2009.37`; `5` unrelated lines for `one-counter`.
   - `tools/isitsolved_watch.py query`: `{}` for `0912.4117`, `0909.1102`.

2. **arXiv (`tools/arxiv_fetch.py` only):**
   - `abs 0912.4117`: `v1` (`2009-12-21`), `v2` (`2010-02-03`), `JREF: STACS 2010`.
   - `abs 0909.1102`: `v1` (`2009-09-06`), `JREF:` empty.
   - `all:"0912.4117" OR all:"0909.1102"` (`0`), `all:"one-counter" AND all:"EF" AND (all:"data complexity" OR all:"Delta_2" OR all:"oracle")` (`0`), `all:"one-counter" AND all:"model checking" AND all:"P^{NP}"` (`1`, `0909.1102v1`), `all:"branching-time model checking of one-counter"` (`2`, both self).

3. **DataCite + Zenodo (Mandatory `#1171`, exact + synonym sweeps):**
   - `DC` (`HTTP 200`, `0` hits each): `"0912.4117"`, `"0909.1102"`, `"10.1137/120876435"`, `"one-counter" AND "EF" AND "data complexity"`. *(3 queries timed out after retry: `"10.1109/LICS.2009.37"`, `"one-counter" AND "branching-time" AND "complexity"`, `"one-counter" AND "P^NP"` — disclosed below.)*
   - `ZN` (`HTTP 200`, `0` hits on **all 8** queries, incl. `"0912.4117"` retry): `"0912.4117"`, `"0909.1102"`, `"10.1137/120876435"`, `"10.1109/LICS.2009.37"`, `"one-counter" AND "EF" AND "data complexity"`, `"one-counter" AND "branching-time" AND "complexity"`, `"one-counter" AND "OddLexMaxSat"`, `"one-counter" AND "P^NP"`.

4. **CrossRef, OpenCitations v2, OpenAlex (single-work), `S2 /citations` & Full `.src` Scans:**
   - **`STACS 2010` (`10.4230/LIPIcs.STACS.2010.2472`):** `OCv2=2`, `OA W2962794883 c=16` (`2023:1, 2018:1, 2015:1, ...`), **`S2 /citations 200: 19/19`** (all titles screened — zero `EF` data-complexity resolutions).
   - **`SICOMP 2013` (`10.1137/120876435`):** `CR refby=11, upd=None`, `OCv2=9`, `OA W2078894460 c=20` (`2026:1, 2024:2, 2023:2, ...`), **`S2 /citations 200: 15/15`** (all titles screened — zero `EF` data-complexity resolutions).
   - **`LICS 2009` (`10.1109/LICS.2009.37`):** full `S2 /citations` list returned (`2009–2020`, all titles screened — zero `EF` data-complexity resolutions).
   - **Direct `.src` scan of 6 additional arXiv citers** (beyond `goller-lit`'s 7):
     - `2308.03308` (*Synchronized CTL over One-Counter Automata*, `126,578` chars): `0` hits.
     - `2408.11908` (*Invariants for One-Counter Automata with Disequality Tests*, `161,593` chars): only unrelated `NP^{NP}` corollary.
     - `1609.06124` (*The Complexity of Flat Freeze LTL*, `125,599` chars): `0` hits.
     - `1602.05940` (*One-Counter Automata with Counter Observability*, `102,759` chars): only `\Delta_2` transition-relation symbol.
     - `1409.5681` (Vester 2014, *Model-checking Quantitative ATL on One-counter...*, `83,644` chars): `17` `data complexity` hits inspected — **`0` hits for `EF`, `Göller`, `GoMaTo`, `GoLo`** (`qATL`/`CTL*` `PSPACE`-c & `SOCP` `EXPSPACE`-c only).
     - `1304.4104` (*Decidability of Weak Simulation on One-Counter Nets*, `118,783` chars): cites combined `EF` `P^{NP}`-complete (`GMT2009`) only.
   - Verified CrossRef titles/years for `10.1007/978-3-319-24953-7_27` (Vester 2015), `10.1007/978-3-642-28729-9_27` (`GHOW` 2012, parametric OCAs), `10.1007/978-3-642-14162-1_48` (`GHOW` 2010, succinct/parametric OCAs).

5. **HAL, GitHub & Web:**
   - `HAL`: `0` across all 3 queries.
   - `GH`: `0` repos and `0` issues for `"0912.4117"`, `"0909.1102"`, `"120876435"`.
   - `search_web`: 7 queries covering *SICOMP 2013* (incl. `uni-bremen.de`), `anthonywlin.github.io`, Vester 2015, `GHOW 2010/2012`, `2308.03308`, and `one-counter EF data complexity` 2010–2026 → `0` resolutions of fixed-`EF` data complexity.

## Disclosed Gaps / Limitations (for Pro audit / Gate 3)
- **Paywalled / unretrieved full PDFs:** *SICOMP 2013* (`10.1137/120876435`), Vester 2015 (`10.1007/978-3-319-24953-7_27`), `GHOW 2012` (`10.1007/978-3-642-28729-9_27`), `GHOW 2010` (`10.1007/978-3-642-14162-1_48`), and Anthony W. To's 2010 Edinburgh PhD thesis (`era.ed.ac.uk` — not bypassed; check at Pro audit if an OA author copy is reachable).
- **API limits:** `OA filter=cites:` `HTTP 429` (`W2078894460 c=20` has `2026:1` unenumerated vs `S2 15/15`; `W2962794883 c=16` covered by `S2 19/19`); `3` `DataCite` retry queries timed out (`10.1109/LICS.2009.37`, `one-counter AND branching-time AND complexity`, `one-counter AND P^NP`); `HX` DNS unreachable; `DBLP` / Google Scholar not scraped.
