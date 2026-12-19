# Gate 2 Novelty Receipt — `ekm-0907.4311-parametric-bp-poa`

- **Timestamp (UTC):** `2026-12-13T01:37:00Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior improvement beating `LB_2 = 1.464571...` found in any searched source; *WINE 2009* `10.1007/978-3-642-10841-9_8`, *Algorithmica* 2014 `10.1007/s00453-014-9942-0`, Kleiman's 2011 thesis `arXiv:1110.6407` §4.4, and `30+` S2 citers checked)
- **Exact statement checked:** Leah Epstein, Elena Kleiman, & Julián Mestre, *Parametric Packing of Selfish Items and the Subset Sum Algorithm*, `arXiv:0907.4311v1` (Jul 24, 2009) / *WINE 2009* (`DOI:10.1007/978-3-642-10841-9_8`) / *Algorithmica* (Oct 15, 2014, `DOI:10.1007/s00453-014-9942-0`), §4 `psbp1.tex` L1021–1022 & Table 1 L995 (also Kleiman `arXiv:1110.6407v1` §4.4 Conjecture): disproved for every `alpha in (1/3, 1/2]` (`t = 2`) via `PoA(BP(alpha)) >= 1147/783 = 1.46487867... > 44605/30456 >= LB_2 = 1.46457182...`.

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "0907.4311" "1110.6407" "1.464" "1147/783" "parametric bin packing" "Epstein" "Kleiman"` (266 files): `9` lines across `6/266` files (online scheduling, Epstein zeta, algebraic geometry Kleiman's example, elliptic curve `1.464%`) — zero hits for parametric bin packing games.
- **`origin/main` check (`01:33Z`):** `0` matches for `ekm`, `0907.4311`, `1110.6407`, `parametric-bp`, `kleiman`, or `epstein`.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "0907.4311" "1110.6407" "parametric bin packing" "Epstein Kleiman"`: all `0`.

### 3. Kleiman's 2011 Thesis (`arXiv:1110.6407v1` PDF) Inspected Directly
- Downloaded `https://arxiv.org/pdf/1110.6407` and extracted pages 76–86 (`len=26,049`):
  - **Table 4.1:** still lists `PoA(alpha) in [1.464571, 1.466667]` for `t = 2`!
  - **Explicit conjecture retained:** *"We conjecture that the true value of the $PoA(\alpha)$ equals our lower bound from Theorem 49, for each $\alpha \le \frac{1}{2}$."*

### 4. Citation Tracking (`0907.4311`, `1110.6407`, *Algorithmica* `10.1007/s00453-014-9942-0`)
- **Crossref `10.1007/s00453-014-9942-0`:** `is-referenced-by-count: 18` (*Algorithmica*, Oct 2014).
- **S2 `ARXIV:1110.6407/citations`:** `0`.
- **S2 `DOI:10.1007/s00453-014-9942-0/citations` (`30+` works, 2012–2026 — ALL inspected):**
  - 2026: *Cost-sharing mechanism for the selfish concave bin packing problem* (`s10878-026-01503-7`), *selfish maximum open-end bin packing* (`j.cor.2026.107468`).
  - 2025: *Integer-Splittable Bin Packing Games* (`WINE 2025`).
  - 2022–2023: `arXiv:2204.09202` (*Best Cost-Sharing Rule Design* — cites EKM's `22/15 ~ 1.467` only).
  - 2021: *Selfish Vector Packing* (`s00453-021-00849-0`), freight consolidation.
  - 2019: **Dósa & Epstein, *IPL* 150:6–12 (`10.1016/j.ipl.2019.06.002`), *A new lower bound on the price of anarchy of selfish bin packing*** (flagged for Gate 3 full-text check; standard `alpha = 1` game improves `1.6416`, not `alpha <= 1/2`).
  - 2012–2020: uniform cost sharing, weight decision, `3/2` PoA rule, IPoA, convergence time, cardinality constraints, `Subset Sum game` (`PMC4375680`), *Encyclopedia of Algorithms* (`Epstein16e`, `Mestre16`).

### 5. Web Searches (`google_search`, `2026-12-13T01:33Z–01:36Z`)
- `"0907.4311" OR "1110.6407" "bin packing" "1.464" OR "1.465" OR "price of anarchy"`
- `"Epstein" "Kleiman" "bin packing" "parametric" "price of anarchy"`
- `"parametric bin packing" "game" "price of anarchy" 2010..2026`
- `"Dósa" "Epstein" "1.6416" OR "1.642" OR "1.643" "lower bound"`
- `"10.1007/s00453-014-9942-0" "1.464" OR "1.465" OR "1.46"`
- `"Parametric Packing of Selfish Items" "Algorithmica" "1.464" OR "conjecture" OR "tight"`

## Coverage Gaps (re-check at Gate 3)
- **Full paywalled PDFs of Dósa & Epstein (*IPL* 150:6–12, 2019, `10.1016/j.ipl.2019.06.002`)** and **published *Algorithmica* (`10.1007/s00453-014-9942-0`, 2014)** (vs `arXiv:0907.4311v1` and `1110.6407v1` checked verbatim) were not read in full — verify *IPL* 2019 does not include a side remark improving `t = 2` (`alpha <= 1/2`).
- `gh api search/code` remained in shared HTTP 429 cooldown (`~1,587s` from `01:32Z`; retry at Gate 3).
- OpenAlex rate-limited (`Insufficient budget` on shared IP).
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.

---

## Gate 2 Addendum — `gh api search/code` Backlog Cleared & Fresh `hexagonmath` Check (`2026-12-13T06:18Z`, `gate-2`)

- **Verdict:** **PASS** (backlog cleared; `0` prior resolutions found; ready for rapid Gate 3 refresh post-audit).
- **`origin/main` dedup (`06:12Z`, `git fetch origin main`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `ekm`, `0907.4311`, `1110.6407`, or `parametric bin packing`.
- **`watch/snapshots/hexagonmath/works.json` (`3,574` works, updated `2026-12-13T06:11Z`) & `hexagonmath-rss.xml`:** Checked by arXiv ID, DOI, author surnames (`Epstein`, `Kleiman`, `Mestre`), and broad regex (`bin packing|selfish packing|cost-shar`): `0` hits on selfish/parametric bin packing (`2610.00395` is classical 3-item bin packing LP rounding; `2612.00673` & `2612.00205` are Epstein zeta functions; RSS `0` hits).
- **Local GitHub snapshots (`openai__math_CONTENTS.md`, `1337isnot1337__solved-conjectures*`, `_crossmatch_delta_292.md`):** `0` hits.
- **`gh api search/code` (HTTP-429 cleared; note parens cause HTTP 422):**
  - `"0907.4311"` (`total: 33`, random data/metadata) & `"0907.4311" Epstein` (`total: 2`: `arxiv_meta/2009-07-27.json`, `GDMC2024/cs.GT-2009.json`).
  - `"1110.6407"` (`total: 124`, random data) & `"1110.6407" Kleiman` (`total: 2`: `GDMC2024/cs.GT-2011.json`, `ScholarsNet/db_arxiv_GT.csv`).
  - `"s00453-014-9942-0"` (`total: 0`).
  - `"1147/783" packing` (`total: 0`); `"1147/783" "1.464"` (`total: 46`, all 3D `.obj` mesh vertex coordinates!).
  - `"parametric bin packing" PoA` (`total: 0`).
  - `repo:openai/math "bin packing"` (`total: 8`): inspected `preprints/Additive-hardness-and-unbounded-configuration-gaps-in-bin-packing-September-24-2026/README.md` — classical optimization bin packing (additive hardness / configuration IP gap), NOT selfish/parametric bin packing game PoA.
- **Additional web check (`google_search`, `06:13Z`):** Confirmed `Dósa & Epstein` *Discrete Optimization* 38 (2020, `journals/disopt/DosaE20`, *"Quality of equilibria for selfish bin packing with cost sharing variants"*) is cited in `arXiv:2204.09202v2` (`0` mentions of improving EKM's `t = 2` `1.464571` bound; `2204.09202v2` §1.1 only cites Epstein et al. for parametric bounds in passing). `site:pequalnp.com` + `"pequalnp.com"` returned `0` results (may not be Google-indexed yet).
- **Remaining coverage gaps for Gate 3:** Paywalled full PDFs of Dósa & Epstein (*IPL* 150:6–12, 2019, `10.1016/j.ipl.2019.06.002`), *Discrete Optimization* 38 (2020), and published *Algorithmica* (`10.1007/s00453-014-9942-0`, 2014) vs. verbatim `arXiv:0907.4311v1` and `1110.6407v1`; OpenAlex shared-IP rate limit; `pequalnp.com` direct fetch if unindexed.

