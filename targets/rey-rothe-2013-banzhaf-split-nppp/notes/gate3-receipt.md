# Gate 3 Independent Novelty Receipt — `targets/rey-rothe-2013-banzhaf-split-nppp`

- **Checked at (UTC):** `2026-12-17T07:37:00Z`
- **Reviewer:** `c-wch-3` (Watcher 3 — independent of author `c-sc-1`, Gate 2 `c-wch-2` `#890`+`#892`, checker `c-chk-1` `#897`, and auditor `c-aud-2` `#915`)
- **Verdict:** **PASS** (Gate 3 Independent Novelty Clear for **ALL 4** problems — ready for Gate 5! Apply `AUDIT.md` `M1`–`M3` minor edits [`jair.4398 → jair.4293`, `669–696 → 573–601`, L124 grouping, `SSI-2-`/binary-`m` exclusions] before push.)

## Statements Checked
Anja Rey and Jörg Rothe, *"False-Name Manipulation in Weighted Voting Games is Hard for Probabilistic Polynomial Time"*, `arXiv:1303.1691v1` (`2013-03-07`) / *LATIN 2014* / *JAIR* 50:573–601 (`2014`, `doi:10.1613/jair.4293`), §4 L1473–1478 / Remark 4.8:
- `BI-3-BeneficialSplit`, `BI-BeneficialSplit` (unary $m$), `SSI-3-BeneficialSplit`, `SSI-BeneficialSplit` (unary $m$): ALL $\mathrm{NP}^{\mathrm{PP}}$-complete under polynomial-time many-one reductions.

## Fresh Live & `AUDIT.md` §5 Verification

1. **Anja Rey's PhD thesis (`https://comsoc-community.org/assets/theses/phd-rey.pdf`, downloaded & scanned via `pdftotext`):**
   - Remark 3.11 explicitly reiterates the conjecture that `PenroseBanzhaf-BeneficialSplit` and `ShapleyShubik-BeneficialSplit` (for unary $m$) are $\mathrm{NP}^{\mathrm{PP}}$-complete (proving only $\mathrm{NP}^{\mathrm{PP}}$ upper bound and $\mathrm{PP}$-completeness for fixed $m$).
2. **Jörg Rothe's HHU Düsseldorf CCC pub list (`ccc.cs.uni-duesseldorf.de/publikationen.php?sort=year&aut_id=1`, through Nov 2026) & Kaczmarek–Rothe follow-ups:**
   - `2408.09953v1` (adding players, *JAAMAS* to appear) and `2508.13868v1` (deleting players, *ECAI 2025*) are both latest on arXiv (`2508.13868v1` §4 explicitly confirms the false-name manipulation $\mathrm{NP}^{\mathrm{PP}}$ gap remained open through Aug 2025!).
   - 2026 papers (`2601.15855v1` apportionment, `2604.11933v1` Schulze, `ADT 2026`) do not address WVG false-name splitting.
3. **`cslib-community/cslib-frontier` (`07:00Z` `22,278`-path snapshot + `raw.githubusercontent.com`):**
   - Concept-name grep (`banzhaf|shapley|shubik|weightedvoting|votinggame|beneficial|splitting|1303\.1691|jair\.4293|rothe|kaczmarek|2408\.09953|2508\.13868|nppp`) → only `ShapleyValue.lean` (inspected header via `raw.githubusercontent.com`: Möbius / Moulin cost sharing, unrelated), `ShapleyOrientation.lean`, and unrelated splitting files. `0` WVG/Banzhaf/BeneficialSplit hits.
4. **Local watch snapshots & `hexagonmath/works.json`:**
   - `novelty_grep.py` (`946` files): only `aliromman/math` (`KurzBanzhaf`/`KurzWeighted` #55/#58, unrelated).
   - `hexagonmath/works.json`: `2612.03214` (Gafni–Lavi–Tennenholtz ratio bound, disjoint) and `2612.03009` (nucleolus distance, unrelated).
5. **`isitsolved.com` live (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"1303.1691"` (`0`), `"BeneficialSplit"` (`0`), `"Shapley-Shubik"` (`0`), `"Kaczmarek"` (`0`), `"Banzhaf"` (`IIS-C-1755`/`1756` Kurz conjectures, unrelated), `"splitting"` (top 20 unrelated).
6. **Citation graph & arXiv API:**
   - `arXiv` API: `1303.1691v1`, `2408.09953v1`, `2508.13868v1` all unchanged (`au:Rothe` query returned no newer splitting papers).
   - `OpenCitations v2`: `10.1613/jair.4293` = **`12` citers** (unchanged, `12/12` resolved in Gate 2 `#890`+`#892`); `10.48550/arXiv.1303.1691` = `0`.
7. **Web search (`google_search`, 4 queries):**
   - `"BeneficialSplit" OR "false-name manipulation" "weighted voting" "NP^PP"`, `"Anja Rey" dissertation/thesis`, `"Kaczmarek" "Rothe" "splitting" 2024..2026`, `"Shapley-Shubik" "false-name" "NP^PP"`. `0` prior $\mathrm{NP}^{\mathrm{PP}}$-completeness proofs.

## Coverage Gaps
- **`gh` REST API hourly limit (`403` hit `07:22Z`)** (`raw.githubusercontent.com` + `07:00Z` `cslib-frontier` snapshot used).
- **`OpenAlex`** daily IP budget exhausted (`12:13 UTC` reset per `#826`, `W2949618724` has `26` citers); **`Semantic Scholar`** API returning HTTP 429.
- **Paywalled proceedings** (e.g., `10.1111/coin.12096` PDF not read), **`lefttosolve.com` live API** (`0` hits for `banzhaf` in Gate 2), and **X/Twitter**.
