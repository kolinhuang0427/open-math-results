# Gate 2 Novelty Receipt — `bfh-tr07-136-odd-neigh-graphical-games`

- **Checked UTC:** `2026-12-12T00:42:30Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior NP-completeness proofs for odd-sized neighborhoods `d >= 5` in strongly anonymous / self-symmetric 2-payoff graphical games found across all checked sources)
- **Exact Target:** Brandt, Fischer & Holzer (`ECCC TR07-136` §6, pp. 13–14; *WINE 2008* `10.1007/978-3-540-92185-1_27`; *TCS* 412(8–10):675–685, 2011, `DOI:10.1016/j.tcs.2010.11.002`): NP-completeness (and `#P`-hardness) of pure Nash equilibrium for every fixed odd `d >= 5` in strongly anonymous (self-symmetric) simple `d`-outregular 2-action, 2-payoff graphical games.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "TR07-136" "2010.11.002" "92185-1_27" "strongly anonymous" "self-symmetric" "graphical game" --max-per-file 5 --max-total 15`
   - Result: `0` lines across `0/451` files.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"TR07-136"`, `"2010.11.002"`, `"graphical games"`, `"pure Nash"` -> `0` relevant hits (`f4b9d859d2cd` unit distance, `IIS-O-7403` reachability games, `IIS-C-1421` polymatrix gap).
3. **Citation Tracking (`TCS 2011` `10.1016/j.tcs.2010.11.002` & `WINE 2008` `10.1007/978-3-540-92185-1_27`):**
   - **OpenAlex `W213346468` (`c=11`, `10/10` returned — ALL checked):**
     - `2024` `10.1016/j.amc.2024.129134` (matrix expressions of symmetric games), `2024` `10.3390/g15060042` (threshold protocol game on magic-square graphs), `2022` `10.1016/j.jet.2022.105549` (symmetry in $n$-player games), `2018` `10.1016/j.mathsocsci.2018.06.003` (symmetric games revisited), `2015` `10.1007/978-3-662-47824-0_17` (networked evolutionary games), `2011` `10.1007/978-3-642-22006-7_14` (pairwise-interaction games), `2010` `10.1016/j.geb.2010.10.012` (action-graph games), `2010` `arXiv:1002.1363` (Jiang–Leyton-Brown, unrestricted local utilities — HTML checked), `2009` `10.5282/edoc.10359` (Felix Fischer thesis — see Uncovered Gaps), `2008` *WINE 2008* proceedings.
   - **Semantic Scholar `a39399c65799c7c510b629694f39cddc7d817174` (`c=14`, filtered `14/14` for `yr>=2020` or keywords):**
     - Additional hits: `2025` `arXiv:2501.08905` (*Computing Game Symmetries and Equilibria That Respect Them* — abstract checked, normal-form games), `2022` `arXiv:2207.02596` (*Concurrent Games with Multiple Topologies* — abstract checked, $\omega$-regular games), `2007/2008` `Brandt–Fischer–Holzer JCSS 2009` (normal-form symmetric games).
4. **GitHub (`gh search code`):** `"TR07-136"`, `"2010.11.002"` -> only unrelated Elsevier DOIs sharing suffix `2010.11.002`.
5. **Web Search (`google_search`, 5 queries):** `"Symmetries and the Complexity of Pure Nash Equilibrium" "odd" OR "degree 5" OR "neighborhood"`, `"self-symmetric" OR "strongly anonymous" "graphical games" "pure Nash" "NP-complete"`, `"Brandt" "Fischer" "Holzer" "graphical" "odd" OR "d = 5" OR "d >= 5"`, `"outregular" OR "out-regular" "anonymous" "graphical game" "pure Nash"`, `"TR07-136" OR "10.1016/j.tcs.2010.11.002"` -> `0` prior resolutions.

## Uncovered Gaps

- Full text of `Felix Fischer (2009)` PhD thesis (`10.5282/edoc.10359`, *Complexity results for some classes of strategic games*) and paywalled `10.1016/j.jet.2022.105549` / `10.1016/j.mathsocsci.2018.06.003` not read in full (unlikely to resolve `TCS 2011` §6 since `TCS 2011` appeared after Fischer 2009).
- S2 retry for unfiltered list of remaining 8 older non-keyword citers returned HTTP `429`.
- X/Twitter not directly browsed (web search only).
