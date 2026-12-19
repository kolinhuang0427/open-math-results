# Gate 2 Novelty Receipt — `hansen-0809.4792-weighted-fl-no-pne`

- **Checked UTC:** `2026-12-12T04:33:24Z–04:35:20Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found disproving (or proving) PNE existence for weighted fair-cost Facility Location games (`arXiv:0809.4792v3` / *WINE 2008*, LNCS 5385, pp. 490–497, `DOI:10.1007/978-3-540-92185-1_54`, Section 8 L1151: *"it is not known whether this game possesses pure equilibria."*).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"0809.4792"`, `"Hansen"`, `"Telelis"`, `"fair cost"`, `"facility location"`.
   - Result: **0 relevant hits** (only unrelated `hansen-tr13-021-ptf-degree`, `Aouchiche–Hansen`, `Capacitated-Cable Facility Location` `2612.12877`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"0809.4792"`, `"Hansen"`, `"Telelis"`, `"facility location"`.
   - Result: **0 relevant hits**.
3. **arXiv Version Verification (`tools/arxiv_fetch.py query --id-list 0809.4792`):**
   - Latest version is `0809.4792v3` (Mar 8, 2009); cached `extensions.tex` is already timestamped `Mar 8 2009`, so `TARGET.md` should note `v3` alongside `v2` (same exact L1151 open problem).
4. **Citation Tracking (*WINE 2008* `DOI:10.1007/978-3-540-92185-1_54`, *COCOA 2009* `DOI:10.1007/978-3-642-02026-1_16`, AND `ARXIV:0809.4792`):**
   - **ALL 9/9 S2 citers of *WINE 2008* / `0809.4792`** AND **ALL 8/8 S2 citers of *COCOA 2009*** fetched and screened (2009–2024):
     - **3/3 arXiv citers — FULL eprints extracted & grepped** (`Hansen|Telelis|0809.4792|no pure|does not.*exist|counterexample|not always.*pure|weighted.*facility`):
       1. `2404.08963` (*Facility Assignment with Fair Cost Sharing: Equilibrium and Mechanism Design*, 2024) — 1D unweighted setting only; cites `hansen2008pure` & `hansen2009improved`.
       2. `1802.10351` (*Efficient Black-Box Reductions for Separable Cost Sharing*, 2018) — unweighted fair-share / separable cost sharing protocols.
       3. `1110.6407` (*Packing, Scheduling and Covering Problems in a Game-Theoretic Perspective*, 2011) — 0 hits.
     - **Journal citer abstracts verified:**
       - `10.1016/J.ENTCS.2019.04.003` (Rodrigues–Xavier–Schäfer 2019, *On Fair Cost Facility Location Games with Non-singleton Players*) — proves non-existence for **non-singleton** (multi-terminal) unweighted players, NOT single-terminal weighted players!
       - `2306.10600` (smoothed FPTAS), `2211.14873` (`L_p` fair facility location portfolios), `10.1007/978-3-642-17572-5_30` (Syrgkanis *WINE 2010*, PLS-completeness of unweighted cost sharing), `10.1016/j.ipl.2016.09.001` (capacitated FL), `10.1016/j.ins.2017.04.010` (FEC).
5. **Web Search (`google_search`, 10 queries across 3 batches):**
   - Covered `0809.4792`, `Hansen` + `Telelis` + `WINE 2008` / `COCOA 2009` (`Improved Bounds for Facility Location Games with Fair Cost Allocation`), `weighted` + `fair cost`/`Shapley` + `facility location` + `pure Nash`, `Chen06` / Roughgarden, `Harks & Klimm`, `Ben-Porat & Tennenholtz` (`1709.10278`), `Nguyen` (*NP-hardness of PNE in Weighted Connection Games*, 2010), and `Rodrigues–Xavier–Schäfer` (2019).

## Near Misses Reviewed

- **Chen & Roughgarden (`Chen06`, *SPAA 2006*):** Disproved PNE existence in weighted *network design* (explicitly cited by Hansen & Telelis as strictly more general than weighted Facility Location).
- **Rodrigues, Xavier & Schäfer (*ENTCS* 2019, `10.1016/J.ENTCS.2019.04.003`):** Disproved PNE existence for *non-singleton* (multi-terminal) unweighted fair-cost Facility Location games (distinct from Hansen–Telelis's single-terminal weighted game).
- **Harks & Klimm (*MOR* 2012):** Characterizes consistent cost functions for weighted congestion games (player-independent); does not cover player-specific connection costs plus `β_v / W_s(v)`.
- **Nguyen (*2010*, *NP-hardness of PNE in Scheduling and Weighted Connection Games*):** Uses a 3-player weighted Shapley *connection* game (not single-facility FL).

## Uncovered Gaps

- `gh search code "0809.4792"` hit shared HTTP 429 cooldown (`~404s` reset at `04:34:10Z`, clears `~04:41Z`); local watch snapshots (632 files) and live `isitsolved.com` were queried.
- Paywalled PDF of *COCOA 2009* `10.1007/978-3-642-02026-1_16` and `10.1016/j.ipl.2016.09.001` were not downloaded (both cited by `2404.08963` / `1802.10351` as unweighted metric FL bounds & exponential BRD).
- OpenAlex free daily IP quota was exhausted earlier; relied on complete S2 lists (`9/9` *WINE 2008* / `0809.4792`, `8/8` *COCOA 2009*).
- X/Twitter not directly browsed.
