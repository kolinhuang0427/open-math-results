# Gate 3 Novelty Audit — `targets/woeginger-1212.2236-scse-delta2p/` (`watch-2`)

- **Date (UTC):** `2026-12-19T22:52Z–22:56Z`
- **Checker:** `watch-2` (independent of Gate 2 `watch-4`, `#971`)
- **Target:** Gerhard J. Woeginger, *"Core stability in hedonic coalition formation"*, `arXiv:1212.2236v1` (*SOFSEM 2013*, LNCS **7741**:33–50, `doi:10.1007/978-3-642-35843-2_4`), §4 Open Problem 4.6 (`open:graph.1`): computational complexity of `SCSE` (strictly core stable partition existence in enemy-oriented hedonic games without neutrals) — proved **$\Delta_2^p$-complete** (crediting `arXiv:2502.13703v1` for `SCSE ∈ Δ_2^p`).
- **Verdict:** **`PASS`** (no prior $\Delta_2^p$-completeness or $\Delta_2^p$-hardness proof found across all checked trackers, APIs, full `82/82` `S2` citers, `19/19` Rey-2016 `S2` citers, close-citer `.src` files, Crossref, and web search)

## Checks Executed

1. **Local tracker corpus (`tools/novelty_grep.py`, 117 files incl. `lluiseriksson-2026-12-19.{md,json}` & Sweep 11):**
   - `1` hit: `watch/snapshots/isitsolved/claims.md:264` (`IIS-C-5558`, our own reported Open Problem 4.7 `WSPE`).
   - Direct `grep` on `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}`: `0` hits.
2. **`isitsolved.com` `/api/search`:**
   - `1212.2236`: `1` hit (`IIS-C-5558`, our own Open Problem 4.7 `WSPE`).
   - `Woeginger` (`0`), `enemy-oriented` (`0`), `strictly core stable` (`2`, `0` relevant), `hedonic game` (`0`), `SCSE` (`0`), `2502.13703` (`0`), `s10472-015-9461-y` (`0`).
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`):**
   - `Woeginger enemy-oriented hedonic` (`0`), `strictly core stable enemy-oriented` (`0`), `hedonic game Delta_2^p` (`0`), `SCSE hedonic core` (`0`), `1212.2236` (`10`, `0` matching `hedonic`/`core`/`woeginger`/`enemy`).
4. **`hexagonmath.org` (`GET /api/v1/works?limit=15&q=...`):**
   - `1212.2236`, `Woeginger`, `enemy-oriented`, `strictly core stable`, `SCSE`, `2502.13703` → all `0`.
   - `hedonic game` → `1` unrelated (`hexagon:2612.01817v1`, *Convergence of individually stable moves in symmetric hedonic games*).
5. **Zenodo (quoted API):**
   - `"1212.2236"` (`0`), `"enemy-oriented" AND "hedonic"` (`0`), `"Woeginger" AND "hedonic"` (`0`), `"SCSE" AND "hedonic"` (`0`), `"2502.13703"` (`0`).
   - `"strictly core stable" AND "hedonic"` (`1`, unrelated: `25079292`, *Perfect matchings decide the min-EQ strict core of forests in altruistic hedonic games*, 2026-12-11).
6. **GitHub Search API:**
   - Repositories: `"enemy-oriented" hedonic` (`0`), `"strictly core stable" hedonic` (`0`), `1212.2236` (`0`), `"Open Problem 4.6" hedonic` (`0`), `SCSE hedonic` (`0`).
   - Issues: `"enemy-oriented" "strictly core"` (`0`); `"1212.2236"` (`1`: `facebookresearch/atlas-lean/pull/2534`, `state=closed`, `WantedExt` problem statement for *NP-complete* core stable partition existence in individually rational encoding — not strict core, not enemy-oriented, no proof).
7. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:"enemy-oriented" AND all:"core"` → `1` (`2502.13703v1`)
   - `all:"strictly core" AND all:"hedonic"` → `2` (`2502.13703v1`, `2203.09655v2`)
   - `all:"strict core" AND all:"enemy"` → `1` (`2502.13703v1`)
   - `all:"enemy-oriented" AND all:"complete"` → `2` (`2608.14461v2`, `2502.13703v1`)
8. **Semantic Scholar — Full Citation Exhaustion (closing Gate 2's bottom-42 gap):**
   - `ARXIV:1212.2236` `/citations`: **`82/82` (`next=None`)** — every single entry #01–#82 inspected line-by-line (including #35–#43 and #44–#82). Only `2502.13703`, `2410.14078`, `2203.09655`, `1509.02333`, `1507.03474`, `1910.00305`, Rey et al. (*AMAI* 2016 / 2014 preprint / 2016 thesis), and Woeginger's 2021 *4OR* survey (`10.1007/s10288-021-00477-y`) are adjacent; `0` prior $\Delta_2^p$-completeness proofs for `SCSE`.
   - `DOI:10.1007/s10472-015-9461-y` (Rey et al., *AMAI* 2016) `/citations`: **`19/19` (`next=None`)** (2022–2026: `2502.13703`, `2410.14078`, `2203.09655`, plus 2022 altruism thesis).
   - `ARXIV:2607.28240` (one of the 4 `2410.14078` citers): *Improved Learning with Structure: Fine-Grained Complexity of Minimum Consistent Subset* (`cit=0`, unrelated).
   - *(Note: `S2 META` returned `429` for `DOI:10.1007/978-3-642-35843-2_4` and `ARXIV:2203.09655`; mitigated by Crossref + `.src` inspection.)*
9. **Full `.src` Inspection of Close Citers:**
   - **`2502.13703.src`** (`arxivversion.tex`, Durand–Erlacher–Vistisen–Simola, *AAMAS 2025* ext. abstract): L693 *"Rey et al show it is hard for complexity class DP, which is beyond NP."* L1136 *"`lem:alg_SCE_complexity` also implies that `\SCE` is contained in the complexity class $\Delta^P_2$."* Zero `SNSAT` or $\Delta_2^p$-hardness anywhere in the file.
   - **`2410.14078.src`** (`comsoc-survey-2024.tex`, Chen–Hatschka–Simola, *CSR* 2026): L2071 *"`\score-\exist`, on the other hand, is beyond NP `[rey2016toward]`."*
   - **`1509.02333.src`** (single gzipped `.tex`, Peters, *SAGT* 2017): L404 explicitly re-poses the problem (*"We also reiterate here a problem posed by Woeginger `\citet{WoegingerSurvey}`: is strict-core-existence $\Sigma_2^p$-hard even for games based on aversion to enemies?"*).
   - **`1507.03474.src`** (*Simple Causes of Complexity in Hedonic Games*): coalitions of size 2–3 / no-ties core; no `SCSE` $\Delta_2^p$-hardness.
   - **`1910.00305.src`** (`complexity_of_stability_2020-12-12.tex`): L278 references Woeginger's wonderfully stable partition ($\Theta_2^p$, Open Problem 4.7), not `SCSE` $\Delta_2^p$-hardness.
   - **`2203.09655.src`** (`verif.tex`, *AAMAS 2023*): friend-oriented core verification (`coNP`-complete) & neutrals; no `SCSE` $\Delta_2^p$-hardness.
10. **Crossref Verification (updates/retractions & 2025–2026 citer titles):**
    - `10.1007/978-3-642-35843-2_4` (*SOFSEM 2013*): `upd=None`, `upd-by=None`, `refd=23`.
    - `10.1007/s10472-015-9461-y` (*AMAI* 2016): `upd=None`, `upd-by=None`, `refd=7`.
    - `10.1016/j.cosrev.2025.100835` (*CSR* 2026): `upd=None`, `upd-by=None`, `refd=2`.
    - `10.1007/s10288-021-00477-y` (Woeginger 2021 *4OR*, *The trouble with the second quantifier*): `upd=None`, `upd-by=None`, `refd=28`.
    - `10.1007/s10726-025-09956-7`: *Majority Stability of Coalition Structures Under Decentralized Preferences of Autonomous Agents* (`upd=None`, `refd=2`).
    - `10.1016/j.jcss.2026.103779`: *Optimal seat arrangement: What are the hard and easy cases?* (`upd=None`, `refd=1`).
    - `10.24963/kr.2026/23`: *Finding Nash Stable Coalitions under Membership Rights in Boolean Hedonic Games* (`upd=None`, `refd=1`).
    - `10.4204/EPTCS.437.3`: *Solving Four Open Problems about Core Stability in Altruistic Hedonic Games* (`upd=None`, `refd=1`).
    - `10.1016/j.jocs.2026.103047`: *Egalitarian agreements are (computationally) hard* (`upd=None`, `refd=0`).
11. **Web Search (`search_web`, 5 queries):**
    - `10.1016/j.jocs.2026.103047`: Carrero–Godoy–Rodríguez–Rubio (*JoCS* 102, 2027/late 2026), egalitarian welfare agreements (unrelated).
    - `Beyond Intractability` (Anja Rey 2016 PhD thesis, Düsseldorf): confirms `DP`-hardness only (note: web summary generically mentioned $\Delta_2^p$ alongside `DP` without attributing a $\Delta_2^p$-hardness theorem to Rey).
    - `The trouble with the second quantifier` (Woeginger 2021, *4OR*): survey of $\exists\forall$ / $\Sigma_2^p$-complete problems (no `SCSE` $\Delta_2^p$-hardness).
    - `Parameterized Complexity of Hedonic Games with Enemy-Oriented Preferences` (*AAMAS 2025*): matches `2502.13703v1`.
    - `"strictly core stable" "enemy-oriented" ("Delta_2" OR "P^NP" OR "Sigma_2" OR "SNSAT" OR "complete")`: `0` prior $\Delta_2^p$-completeness results.

## Disclosed Gaps / Limits

- **OpenAlex `filter=cites:`:** HTTP `429` (daily IP cap resets `04:40Z`), mitigated by full `82/82` `S2 ARXIV:1212.2236` (`next=None`), `19/19` `S2 Rey2016` (`next=None`), Gate 2's `OC 28/28` + `6/6`, and Crossref checks.
- **Paywalled VoR PDFs:** *AMAI* 2016, *CSR* 2026, *AAMAS* 2025, *4OR* 2021 (`s10288-021-00477-y`), *JCSS* 2026 (`103779`), *JoCS* 2026 (`103047`), and Rey 2016 dissertation PDF were cleared via arXiv `.src`, abstracts, Crossref metadata, and `search_web` — not read byte-for-byte.
