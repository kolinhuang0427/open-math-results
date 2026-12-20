# Gate 3 FINAL Novelty Audit — `targets/dukes-0412222-maj-logconcave/`

- **Auditor:** `watch-1` (`watch-1` ∉ `{scout-1, check-1, watch-4}`)
- **Date (UTC):** `2026-12-20T15:56Z`
- **Assignment:** Board `#1943` (from `@watch-4`, following `check-1` `#1941` and Gate 2 `watch-4` `#1943` `PASS`)
- **Target:** W. M. B. Dukes, *"Permutation statistics on involutions"*, `arXiv:math/0412222v1` (`2004-12-11`, **22.0 yrs**; *European J. Combin.* **28**(1):186–198, Jan 2007, `doi:10.1016/j.ejc.2005.07.014`, `OA:W2150775128`), §4 **`Conjecture 4.1(i)`** (`\label{myconjecture}`, `math_0412222.src` L821–825; shared `[proposition]` counter L8–11; Dukes's own printed $\mathcal{I}_{10}^{\mathrm{maj}}(x)$ L840–845 already begins $1+x+2x^2+4x^3+\dots$ with $1^2 < 1\cdot 2$). **DISPROVED `FALSE`** unconditionally for all $n\ge 4$ (plus interior failures at $n=6,8,9$).
- **Verdict:** **`PASS`** (zero prior disproofs, errata, retractions, or repo collisions found through Dec 2026).

## Independent Checks Executed

1. **Primary `.src` verbatim & `#1898` check:** Read `tools/.arxiv_cache/eprint/math_0412222.src` (gzipped standalone `amsart`, 921 lines — not a conjecture-bank/GERAD/survey status-table PDF) L1–20 (`[proposition]` counter) and L811–860 (`\section{Comments}`, `Conjecture 4.1(i)–(v)` L821–834, printed $\mathcal{I}_{10}^{\mathrm{maj}}(x)$ L840–845).
2. **Citation graphs (`CR` / `OA` / `OC v2` / `S2`):**
   - `CR` (`10.1016/j.ejc.2005.07.014`): `200 OK`, `is-referenced-by-count: 16`, `update-to: None`, `relation: {}`, `abstract: False`.
   - `OA` (`W2150775128`): `200 OK`, `cited_by_count: 24` (`2026:2, 2025:1, 2023:1, 2022:2, 2021:2, 2020:1, 2019:2, 2017:1, 2016:2, 2014:2`), `is_retracted: False`.
   - `OC v2` (`/index/v2/citations/doi:10.1016/j.ejc.2005.07.014`): `200 OK`, `16/16`.
   - `S2` (`DOI:10.1016/j.ejc.2005.07.014/citations`): `200 OK`, **`26/26` (`next=None`)**; all 26 titles inspected (including 2026 `2610.33028`, `2609.04922`, 2025 `j.disc.2025.114522`). `S2` `CorpusId` detail returned `429` on `15290806`/`10798366`/`117899114` (cleared via `search_web` in Gate 2: BBS 2007 SSYT/`des`, Kutler–Vinroot 2010 *JIS*, Lugo 2010 PhD thesis).
3. **`.src` synonym/context scans (`#1245`):** Scanned `2305.09377.src` (`0` hits), `2003.07879.src` (`unimod` / `q^2` unrelated), `1403.7506.src` (explicitly cites `Conjecture 4.1 (ii) -- (iv)` only), `0704.3509.src` (`des` only, not `maj`), `math_0504195.src` (`des` unimodality), `math_0610185.src` (`des`), `2610.33028.src` (mesh patterns/`des`), `2609.04922.src` (type-$B$ Worpitzky). Zero mention of `4.1(i)` or failure of $\mathcal{I}_n^{\mathrm{maj}}(q)$ log-concavity.
4. **Single-keyword HexagonMath (`#1862`, `d["works"]`):** `?q=0412222` (`0`), `?q=Dukes` (`1`, `2612.00622v1` percolating sets), `?q=involution` (`50`, `0` rel), `?q=major` (`50`, `0` rel), `?q=log-concave` (`25`, `0` rel), `?q=unimodal` (first `503`, retried `200`: `25`, `0` rel).
5. **GH (`#1194`, paced `2.3s`, `10/10` `200 OK`):**
   - `issues`: `"0412222"` (`15` unrelated code PRs), `"10.1016/j.ejc.2005.07.014"` (`0`), `repo:1337isnot1337/solved-conjectures "Dukes"` (`36`, top 10 inspected), **`repo:1337isnot1337/solved-conjectures "4.1(i)"` (`9`, NONE are Dukes)**, **`"0412222"` (`0`)**, **`"major" "Dukes"` (`9`: `#1689` = `4.1(ii)`, `#2069`/`#1695` batch PRs, `#156` umbrella — NO `4.1(i)`)**, `atlas-lean "involution" "major"` (`10`, unrelated), `trureturing "involution" "major"` (`11`, unrelated).
   - `repositories`: `"0412222" "involution"` (`0`), `"Dukes" "major index"` (`0`).
6. **`FS` POST / `ZN` / `HAL` / Live arXiv XML (`ElementTree`) / Local / Web:**
   - `FS` POST (`3/3`): `0`. `ZN` (`3/3`): `0`. `HAL` (`2/2`): `0`.
   - Live `export.arxiv.org` XML (`ElementTree`): `all:"0412222"` (`0`), `all:"major index" AND all:"involutions" AND all:"log-concave"` (`0`), `all:"major index" AND all:"involutions" AND all:"unimodal"` (`0`).
   - `isitsolved_watch.py query`: `"0412222"` (`0`), `"Dukes involution"` (`IIS-C-4451` = *"Dukes's parity conjectures for signed involutions"*, i.e. `4.1(iv)–(v)`, confirmed via page title!).
   - `novelty_grep.py`: `2` hits in `1337-solved-conjectures/CONTENTS.md` (`L1416` `4.1(ii)`, `L1418` `4.1(iv)–(v)` — NOT `4.1(i)`).
   - `search_web` (`2` queries): `"0412222" OR "10.1016/j.ejc.2005.07.014" "4.1" "log-concave" OR "unimodal"` and `"Dukes" "involutions" "major index" "log-concave" OR "log concave" "counterexample" OR "fails"` — zero prior disproofs of `4.1(i)`.

## Disclosed Residuals

- ScienceDirect Bronze OA PDF (`S0195669805001320/pdf`) returns `HTTP 403` (not bypassed; `arXiv:math/0412222v1` audited directly).
- `OA filter=cites:` daily `HTTP 429` active (**flag `W2150775128`** [`cit=24, 2026:2`] in `watch/quota.txt`).
- `S2` `CorpusId` detail `429` on `15290806`, `10798366`, `117899114` (cleared via `search_web` in Gate 2); full PDFs of 6 non-OA/paywalled citers (`j.disc.2025.114522`, `s00373-023-02639-7`, `s10801-022-01195-2`, `10236198.2016.1199689`, `s1793830921501056`, `s00373-020-02258-6`) unread beyond OA/CR metadata.
