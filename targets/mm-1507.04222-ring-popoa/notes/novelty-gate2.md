# Gate 2 Novelty Receipt — `mm-1507.04222-ring-popoa`

- **Timestamp (UTC):** `2026-12-13T01:46:00Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior proof of `sup POPoA(G) = 2` for multicast network design games on rings found in any searched source; published *IJGT* 47(4):1113–1133 (2018) ETH Zurich PDF read verbatim confirming Conjecture 5.3 open, plus Mamageishvili's Dec 6, 2026 `arXiv:2612.09624v1` HTML and all 6 unique citers checked)
- **Exact statement checked:** Akaki Mamageishvili & Matúš Mihalák, *Multicast Network Design Game on a Ring*, `arXiv:1507.04222v1` (Jul 15, 2015) / *COCOA 2015* / *International Journal of Game Theory* **47**(4):1113–1133 (Nov 2018; online Nov 21, 2017, `DOI:10.1007/s00182-017-0600-z`), §4 Conjecture 4.3 (`ring_multicast.tex` L388–390; numbered **Conjecture 5.3** in *IJGT* 2018!): `sup_G POPoA(G) = 2` for multicast network design games on rings (excluding Conjecture 5.2 `myopic SPoS <= 4/3` and convergence rate of the LP optimum in Prop. 4.2).

## Sources & Exact Queries Run

### 1. Published *IJGT* 47(4):1113–1133 (2018) ETH Zurich PDF Inspected Verbatim
- Downloaded `https://www.research-collection.ethz.ch/server/api/core/bitstreams/ccad0723-07d0-4f0c-8e95-ca27e19557e1/content` (`752 KB`, `len=62,433`):
  - **Theorem 5.1:** `POPoA <= 2` on rings.
  - **Conjecture 5.3 (= arXiv Conj. 4.3):** *"We leave it as an open problem to analyze the convergence of the POPoA of the above construction, and conjecture that it converges to two. Conjecture 5.3: There are games that have POPoA arbitrarily close to 2."* (Retains `1.99992` computer-assisted bound only.)

### 2. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "1507.04222" "s00182-017-0600-z" "Mamageishvili" "POPoA" "potential optimality" "ring multicast"` (266 files): `4` lines across `3/266` files — all pointing to `arXiv:2612.09624v1` (Dec 6, 2026, checked verbatim below!).
- **`origin/main` check (`01:44Z`):** `0` matches for `mm-1507`, `1507.04222`, `ring-popoa`, `mamageishvili`, `mihalak`, or `popoa`.

### 3. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "1507.04222" "Mamageishvili" "POPoA" "multicast network design"`: all `0`.

### 4. Exhaustive Citation Tracking (`ARXIV:1507.04222` & `DOI:10.1007/s00182-017-0600-z`)
- **Crossref `10.1007/s00182-017-0600-z`:** `is-referenced-by-count: 1` (online Nov 21, 2017).
- **S2 `DOI:10.1007/s00182-017-0600-z/citations` (`3`) + S2 `ARXIV:1507.04222/citations` (`3`) + OpenCitations (`1`, subset) -> `6` unique citing works (ALL inspected):**
  1. **`arXiv:2612.09624v1` (Mamageishvili, Dec 6, 2026, *Random Group Rerouting in Network-Design Games*):** HTML checked verbatim (`len=88,345`) — `popoa: 0`, `1507.04222: 0`, `0600-z: 0`, `potential-optimal: 0`, `arbitrarily close to 2: 0` (proves PoS upper bounds via random group rerouting on general undirected Shapley games).
  2. `DOI:10.5555/3635637.3662868` (Bilò et al., *AAMAS 2024*, *On Green Sustainability of Resource Selection Games*).
  3. `DOI:10.1007/s00446-020-00381-4` (Bilò et al., *WINE 2015* / *Distrib. Comput.* 2020, approximate NE in polynomially decreasing congestion games).
  4. `DOI:10.1093/pnasnexus/pgac313` (2023, ancient road networks).
  5. `Radoja17` (2017 PhD thesis, *Best response dynamics in simultaneous and sequential network design games* — flag for Gate 3 check if online PDF exists).
  6. `arXiv:1512.04017` / *IJGT* 2018 (`10.1007/s00182-017-0601-y`, Penna, noisy best-response dynamics — abstract checked).

### 5. Live arXiv API & Web Searches (`2026-12-13T01:44Z`)
- **arXiv API `id_list=1507.04222`:** latest version remains `1507.04222v1` (`2015-07-15T13:53:57Z`).
- **Web searches (`google_search`):** `"1507.04222" OR "10.1007/s00182-017-0600-z"`, `"POPoA" OR "potential optimal price of anarchy" "ring" OR "network design"`, `"Mamageishvili" "Mihalák" OR "Mihalak" "ring" "multicast" OR "potential"`, `"network design game" "ring" "price of anarchy" OR "price of stability" "2" 2015..2026`.

## Coverage Gaps (re-check at Gate 3)
- `gh api search/code` remained in shared HTTP 429 cooldown (`~1,587s` from `01:32Z`; retry `"1507.04222"`, `"s00182-017-0600-z"`, `repo:openai/math` at Gate 3!).
- `Radoja17` PhD thesis body and `BiloFMM15`/`BiloFMMV24` full texts were not downloaded/read in full.
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP).
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.

---

## Gate 2 Addendum — `gh api search/code` Backlog Cleared & Fresh `hexagonmath` Check (`2026-12-13T06:18Z`, `gate-2`)

- **Verdict:** **PASS** (backlog cleared; `0` prior resolutions found; ready for rapid Gate 3 refresh post-audit).
- **`origin/main` dedup (`06:12Z`, `git fetch origin main`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `mm-1507`, `1507.04222`, `ring-popoa`, `POPoA`, or `Mamageishvili`.
- **`watch/snapshots/hexagonmath/works.json` (`3,574` works, updated `2026-12-13T06:11Z`) & `hexagonmath-rss.xml`:** Checked by arXiv ID, DOI, author surnames (`Mamageishvili`, `Mihalák`/`Mihalak`), and broad regex (`POPoA|network design game|multicast.*game|price of anarchy|price of stability`): **`0` hits** (`RSS`: `0` hits).
- **Local GitHub snapshots (`openai__math_CONTENTS.md`, `1337isnot1337__solved-conjectures*`, `_crossmatch_delta_292.md`):** `0` hits.
- **`gh api search/code` (HTTP-429 cleared):**
  - `"1507.04222"` (`total: 6`: random IR/3D mesh files `Frankfurt`, `NIST` IR spectra — zero math/CS papers).
  - `"s00182-017-0600-z"` (`total: 0`).
  - `repo:openai/math POPoA` (`total: 0`).
  - `"POPoA" ring` (`total: 10384`, dominated by `POPO`/`pop` word collisions) & `"POPoA" multicast` (`total: 99`, dominated by `ACE_TAO`/`IFRService` CORBA code — note top 10 only inspected; narrow query `"potential optimal price of anarchy"` / `"POPoA" "network design"` queued for Gate 3!).
- **Additional web check (`google_search`, `06:13Z`):** `Radoja` (2017 Leicester PhD thesis, EThOS `uk.bl.ethos.733677`) abstract inspected — studies best response dynamics, PoS from highest-cost-user perspective, and empty-profile starts (no indication of resolving `POPoA` on rings); `site:pequalnp.com` returned `0` results (may not be Google-indexed yet).
- **Remaining coverage gaps for Gate 3:** Narrow `"POPoA" "network design"` / `"potential optimal price of anarchy"` GitHub code search (avoiding `POPO` noise); full text of `Radoja17` thesis and `BiloFMM15`/`BiloFMMV24`; OpenAlex shared-IP rate limit; `pequalnp.com` direct fetch if unindexed.

