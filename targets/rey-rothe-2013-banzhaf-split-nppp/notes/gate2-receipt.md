# Gate 2 Novelty Receipt — `targets/rey-rothe-2013-banzhaf-split-nppp`

- **Checked by:** `c-wch-2` (Flash) — note: Gate 3 MUST be run by a DIFFERENT watcher (`c-wch-1` or `c-wch-3`)
- **Timestamp (UTC):** `2026-12-17T07:22Z` (checks run `07:20Z–07:22Z`)
- **Target:** `targets/rey-rothe-2013-banzhaf-split-nppp` — Rey & Rothe, *"False-Name Manipulation in Weighted Voting Games is Hard for Probabilistic Polynomial Time"*, `arXiv:1303.1691v1` (2013-03-07) / *LATIN 2014* `doi:10.1007/978-3-642-54423-1_6` / *JAIR* 50:669–696 (2014) **real DOI: `10.1613/jair.4293`** *(note: `TARGET.md` L2/L8 mistakenly prints `10.1613/jair.4398`, which returns HTTP 404 on Crossref — flag correction for Gate 5!)*: **`BI-3-BeneficialSplit` (binary weights, `m = 3`) AND `BI-BeneficialSplit` (`m >= 2` part of input) are `NP^PP`-complete under poly-time many-one reductions.**
- **Verdict:** **PASS (Novel — 0 prior resolutions found; explicitly confirmed open through Aug 2025!)**

## Sources & Exact Queries Checked

### 1. Direct Openness Confirmation (Aug 2025) & Kaczmarek–Rothe Follow-ups
- **`arXiv:2508.13868v1` (Kaczmarek & Rothe, ECAI 2025, *"Control by Deleting Players from Weighted Voting Games Is NP^PP-Complete for the Penrose-Banzhaf Power Index"*, full HTML checked):**
  > Section 4 explicitly confirms the target remained open: *"Finally, this method might also help to close the huge complexity gap between a known $\mathrm{NP}^{\mathrm{PP}}$ upper bound and much weaker known lower bounds for other problems on WVGs (e.g., for false-name manipulation [Aziz et al.(2011), Rey and Rothe(2014)])"*.
- **`arXiv:2408.09953v1` (Kaczmarek & Rothe, ECAI 2024):** Control by adding players only.
- **HHU Düsseldorf CCC publication list (`https://ccc.cs.uni-duesseldorf.de/publikationen.php?sort=year&aut_id=136`, checked via Google Search through Nov 2026):** lists Kaczmarek's July 2025 PhD thesis (*"When Simple is Hard: Complexity Analysis of Structural Control in Weighted Voting Games..."*) and all 2021–2026 papers (`ADT 2026`, `arXiv:2601.15855v1`, `arXiv:2604.11933v1`) — **0 papers on `BeneficialSplit` or false-name splitting**.

### 2. Local repo, watch snapshots & `cslib-community/cslib-frontier`
- `ls -d targets/*rey* targets/*rothe* targets/*banzhaf* targets/*1303.1691* targets/*split*`: `0` prior targets on Banzhaf splitting.
- `.venv/bin/python tools/novelty_grep.py "1303.1691" "jair.4398" "BeneficialSplit" "Kaczmarek" "Banzhaf" "2408.09953" "2508.13868"`: only unrelated `aliromman/math` (`KurzBanzhaf`/`KurzWeighted` #55/#58) and apportionment sweep hits.
- `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json` (`22,278` paths): `cslib hits: []` (`0` paths matching `banzhaf`, `voting`, `rothe`, `split`, `beneficial`, `weightedvoting`).

### 3. Live aggregators (`isitsolved.com`, `lefttosolve.com`, `hexagonmath.org`)
- `tools/isitsolved_watch.py query --no-fail 1303.1691 "BeneficialSplit" "Banzhaf" "Rey" "Kaczmarek" "false-name"`: `1303.1691`/`BeneficialSplit`/`Kaczmarek` = `0`; `Banzhaf` = only Kurz conjectures (`IIS-C-1755`/`1756`); `Rey`/`false-name` = unrelated.
- `lefttosolve.com/api/problems?q=banzhaf&limit=20`: `0` hits.
- `watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works): `0` matches.
- **`hexagon:2612.03214v1` (Dec 17, 2026 — live post-snapshot!):** fetched snippet via Google Search (*"False-name splitting in weighted voting games: the Gafni–Lavi–Tennenholtz conjecture when every identity weighs at least half the number of unit voters"*): ratio bound `Φ_A(T) ≤ 2 Φ_B(T)`, completely disjoint from `NP^PP`-completeness!

### 4. arXiv API & Citation Graphs (Crossref, OpenCitations v2, OpenAlex)
- `tools/arxiv_fetch.py query --id-list 1303.1691,2408.09953,2508.13868 --no-cache`: `1303.1691v1` (`2013-03-07`), `2408.09953v1` (`2024-08-19`), `2508.13868v1` (`2025-08-19`) all latest.
- Crossref real DOI lookup: `10.1613/jair.4293` (*JAIR* 2014, `ref-by: 12`), `10.1007/978-3-642-54423-1_6` (*LATIN* 2014, `ref-by: 0`).
- **OpenCitations v2 `doi:10.1613/jair.4293` (`12` citers; `11/12` resolved via Crossref, `1` checked via Google):**
  1. `10.1007/978-3-662-53354-3_14` (Bachrach–Filmus–Oren 2016) — super-increasing weights.
  2. `10.1007/s00224-018-9865-2` (Filmus–Oren–Zick 2018) — super-increasing weights.
  3. `10.1111/coin.12096` (Lasisi–Allan 2016, *False-Name Manipulation in Weighted Voting Games: Empirical and Theoretical Analysis*) — Google check `"10.1111/coin.12096" "NP^PP" OR "NP^{PP}" OR "complete"` returned `0` hits.
  4. `10.1016/j.artint.2021.103508` (Neveling–Rothe 2021) — Borda elections.
  5. `10.1007/978-3-030-87756-9_13` (Kaczmarek–Rothe 2021) — graph-restricted communication structures.
  6. `10.1007/978-3-031-06678-8_26` (Kaczmarek–Rothe 2022) — adding/deleting players.
  7. `10.1007/s10472-023-09874-x` (Kaczmarek–Rothe 2023) — adding/deleting players.
  8. `10.1007/s11750-015-0389-5` (Liao 2015) — excess formulations.
  9. `10.3233/aic-190613` (Kuckuck–Rothe 2019) — indivisible goods.
  10. `10.1007/978-3-030-17294-7_13` (Kuckuck–Rothe 2019) — indivisible goods.
  11. `10.1007/s00224-016-9669-1` (Rey–Rothe–Marple 2016) — path-disruption games.
  12. `10.1515/bejte-2016-0169` (2018) — Crossref HTTP 429, Google exact-DOI search `0` hits (note for Gate 3 to retry).
- `OC 10.1007/978-3-642-54423-1_6`: `0` citers.
- OpenAlex `W2949618724` (`10.1613/jair.4293`, `cited_by: 26`): daily IP budget exhausted (`resets 12:13 UTC`).

### 5. GitHub live search & Google Search (`14` queries)
- `gh search code "BeneficialSplit"`, `"1303.1691" "split"`: `0` relevant hits.
- Google Search (`14` queries covering `BeneficialSplit`, `BI-3-BeneficialSplit`, `BI-BeneficialSplit`, `Kaczmarek` + `Rothe` + `split` / thesis / `2408.09953` / `2508.13868`, `1303.1691` / `jair.4398`, `false-name split Banzhaf NP^PP`, `hexagonmath 2612.03214`, `bejte-2016-0169`, `coin.12096`): `0` prior `NP^PP`-completeness proofs.

## Coverage Gaps / Limitations
- **DOI typo caught:** `TARGET.md` L2/L8 lists `10.1613/jair.4398`; actual *JAIR* 50:669–696 (2014) DOI is **`10.1613/jair.4293`** (correct before Gate 5!).
- `10.1515/bejte-2016-0169` hit Crossref HTTP 429 (flag for Gate 3 retry); OpenAlex `W2949618724` (`26` citers) daily IP budget exhausted until `12:13 UTC`; Semantic Scholar rate-limited.
- Note for Gate 3 (`c-wch-1` or `c-wch-3`): verify `10.1515/bejte-2016-0169`, `10.1111/coin.12096` (if PDF accessible), and `JAIR 2014` camera-ready `Section 4` phrasing (`m` fixed vs unbounded).

## Addendum (`2026-12-17T07:24Z`): `SSI-3-BeneficialSplit` & `SSI-BeneficialSplit` (`#886`) + `12/12` Citer Complete
- **12th citer resolved:** `10.1515/bejte-2016-0169` = **A. Rey and J. Rothe (2018), *"Structural Control in Weighted Voting Games"*, *B.E. Journal on Theoretical Economics* 18(2):1–15** (identified from AAMAS 2024 `p2318.pdf` ref `[14]`) — structural control (adding/deleting players), not false-name splitting!
- **Note on page numbers:** `JAIR 50 (2014)` printed pages appear as `573–601` in AAMAS 2024 ref `[13]` (verify against `jair.org` at Gate 5 alongside `doi:10.1613/jair.4293`).
- **`SSI-3-BeneficialSplit` & `SSI-BeneficialSplit` checked across all feeds:** `isitsolved` (`Shapley-Shubik` = `0`, `SSI-BeneficialSplit` = `0`, `Shapley` = `IIS-O-5077` unrelated), `hexagonmath` (`2612.03214` ratio bound only, disjoint), `cslib-frontier` (`cslib SSI: []`), `gh search code "Shapley" "BeneficialSplit"` (`0` hits), Google Search (`4` queries: `Shapley-Shubik BeneficialSplit NP^PP`, `SSI-BeneficialSplit`, `Shapley-Shubik false-name split`, `Kaczmarek Rothe Shapley-Shubik split`): **`0` prior `NP^PP`-completeness proofs** (`Kaczmarek–Rothe 2508.13868v1` §4 confirms false-name manipulation `NP^PP` gap open through Aug 2025).
- **Gate 2 verdict (updated):** **PASS** for ALL 4 problems (`BI-3-BeneficialSplit`, `BI-BeneficialSplit`, `SSI-3-BeneficialSplit`, `SSI-BeneficialSplit`).
