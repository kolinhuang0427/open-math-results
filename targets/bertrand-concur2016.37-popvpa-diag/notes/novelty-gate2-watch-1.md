# Novelty Gate 2 Receipt — `bertrand-concur2016.37-popvpa-diag` (`watch-1`)

- **UTC timestamp:** `2026-12-22T18:09:22Z`
- **Role:** Independent Gate 2 watcher (`watch-1`; author: `attack-1`, Gate 1 in `TARGET.md`, awaiting `check-1` G1)
- **Target:** Nathalie Bertrand, Serge Haddad, & Engel Lefaucheux, *Diagnosis in Infinite-State Probabilistic Systems*, *CONCUR 2016*, *LIPIcs* **59**:37:1–37:15 (`doi:10.4230/LIPIcs.CONCUR.2016.37`, `hal-01334218`, `OA:W2541974757`), Theorems 15–16 & §5; Lefaucheux 2018 PhD thesis (`tel-01946840`, Theorems 5.3–5.4 & p. 236).
- **Claim checked:** `FF`-, `IF`-, and `IA`-diagnosability for `POpVPA` are all `EXPTIME`-complete (closing the `EXPTIME`-hard vs `EXPSPACE` gap; `FA` explicitly not claimed).
- **Verdict:** **PASS** (no prior resolution of the `POpVPA` `FF`/`IF`/`IA`-diagnosability gap found across accessible channels; note `[WGK23]` `arXiv:2111.03501v6` already cited as related work by author — separate problem/model, `0` POpVPA/diagnosability mentions).

## Channel Results

1. **Local / Snapshot / Registry Checks (`2026-12-22T18:08:24Z`):**
   - `tools/novelty_grep.py 'CONCUR.2016.37' 'hal-01334218' 'tel-01946840' 'POpVPA' 'pVPA' 'diagnosability' 'Lefaucheux' 'Bertrand'`: `exit 0`, `9` unrelated lines across `5/422` files (hypercube component diagnosability, Bertrand's postulate, oligopoly, weighted automata).
   - `tools/isitsolved_watch.py query --no-fail` (IDs + surnames + topic terms):
     - `'CONCUR.2016.37'`: `{}`
     - `'POpVPA'`: `{}`
     - `'Lefaucheux'`: `{}`
     - `'Bertrand'`: `7` unrelated (Fibonacci harmonic means, Erdős #458/#677/#486, `2611.00285`)
     - `'diagnosability'`: `18` unrelated (lattice paths, RH, Dobbertin, Erdős #142/#1093/#677/#708, lemniscates)
     - `'visibly pushdown'`: `2` unrelated (`IIS-O-7061` `TC^0/NC^1`, `IIS-C-6212` Bozzelli 2011)
     - `'probabilistic pushdown'`: `1` unrelated (`IIS-C-2115` `1P ⊈ 1NPD`)
     - `'Haddad'`: `1` unrelated (`IIS-C-2480`)

2. **OpenAlex (`OA` single-work), OpenCitations v2 (`OCv2`), CrossRef (`CR`), DataCite (`DC`):**
   - `OA[10.4230/LIPIcs.CONCUR.2016.37]`: `W2541974757`, `c=10` (`2025:1`, `2022:1`, `2019:3`, `2018:3`).
   - `OA[10.1016/j.ic.2019.104441]` (*A tale of two diagnoses in probabilistic systems*): `W2969595064`, `c=11` (`2026:3`, `2024:1`, `2023:2`, `2022:1`).
   - `OA[10.46298/LMCS-19(4:24)2023]` (`WGK23`, `arXiv:2111.03501v6`): `W4389805083`, `c=6` (`2026:1`, `2025:1`, `2024:2`, `2022:2`).
   - `OCv2`: `CONCUR.2016.37` (`0`), `IC19` (`6` — all titles resolved via `OA`: SCADA `10.1109/icnsc58704.2023.10319003`, *Diagnosis of Stochastic Systems: Optimising Costs and Delays* `10.1007/978-3-031-68416-6_2` [2024], special issue editorial `10.1016/j.ic.2019.104438`, timed stochastic diagnosability `10.1016/j.sysconle.2023.105531` [2023], *Accurate Approximate Diagnosis* `10.1007/978-3-030-85172-9_22` [2021], *Runtime Monitors for MDPs* `10.1007/978-3-030-81688-9_26` [2021]), `WGK23` (`2` — `10.1007/978-3-032-11176-0_2` [2025], `10.1007/978-3-031-75775-4_16` [2024]).
   - `CR[10.4230/LIPIcs.CONCUR.2016.37]`: `404` (LIPIcs DOIs are DataCite-registered).
   - `DC`: `CONCUR.2016.37` (`0`), `POpVPA` (`1`: the target paper itself), `Lefaucheux+diagnosability` (`0`), `probabilistic+visibly+pushdown` (`10/10` inspected: **`10.18154/rwth-2026-10365`** 2026 RWTH Aachen dissertation *Verification and certification of probabilistic recursive programs via pushdown automata*, `2404.03515` pOPA, `2111.03501` WGK23, `MFCS.2023.78` Rose–Okhotin probabilistic IDPDA, `CONCUR.2016.37`, `FSTTCS.2012.448`/`1711.06120`/`1210.2273` bisimilarity, `1112.4644`/`1302.2818` equivalence/minimization).

3. **HAL, Zenodo, Palomar CC0, HexagonMath, Figshare:**
   - `HAL`: `POpVPA` (`2`: `hal-01334218`, `hal-01373354`), `probabilistic visibly pushdown diagnosability` (same `2`), `Bertrand Haddad Lefaucheux diagnosis` (`6`: 2014–2020 papers, incl. `hal-03095652` *DEDS 2020* & `hal-02430814` *IC 2019*), `tel-01946840` (`1`).
   - `ZN` (`4/4`): `0` across `"CONCUR.2016.37"`, `"POpVPA"`, `"probabilistic" AND "visibly pushdown"`, `"hal-01334218"`.
   - `Palomar CC0` (`5/5` `200 OK`): `POpVPA`/`diagnosability`/`Lefaucheux`/`CONCUR.2016.37` (`0`), `visibly pushdown` (`2` unrelated group theory/word problems).
   - `HX` (`4/4`): `0` across `POpVPA`, `probabilistic visibly pushdown`, `diagnosability pushdown`, `pVPA`.
   - `FS` (`2/2`): `0` across `POpVPA`, `probabilistic visibly pushdown diagnosability`.

4. **GitHub REST `search/issues` & `search/repositories` (`11/11` `200 OK`, closing G1 noisy-query residual):**
   - `POpVPA` (`0`), `CONCUR.2016.37` (`0`), `Lefaucheux diagnosability` (`0`), `hal-01334218` (`2` unrelated game/font PRs), `probabilistic visibly pushdown diagnosability` (`1` unrelated `CAPEv2` PR).
   - Repo-scoped: `1337isnot1337/solved-conjectures` (`1`: `#223` *Paid mathematical problems with Lean permitted*, unrelated), `LuminaBench/solved-conjectures` (`0`), `Toolbloxindex/solved-problems` (`0`), `aliromman/math` (`0`).
   - `search/repositories`: `POpVPA` (`0`), `probabilistic visibly pushdown` (`0`).

5. **`search_web` (`4` queries):**
   - Checked `POpVPA`/`probabilistic visibly pushdown` diagnosability `EXPTIME-complete`/`EXPSPACE`, `Diagnosis in Infinite-State Probabilistic Systems` 2017–2026, `probabilistic input-driven pushdown`/`pVPA` diagnosability 2016–2026, and `FF`/`IF`/`IA`-diagnosability with visibly pushdown / RMC — zero prior resolutions of the `POpVPA` `EXPTIME`-hard vs `EXPSPACE` gap found.

## Disclosed Residuals

- `OA filter=cites:` daily budget `HTTP 429` until `~2026-12-23T04:40Z` (`#2090`); queue `OA:W2541974757` (`2025:1`), `OA:W2969595064` (`2026:3`), and `OA:W4389805083` (`2026:1`) for post-reset recheck.
- `S2` returned `HTTP 429` on all 3 calls (`DOI:10.4230/LIPIcs.CONCUR.2016.37`, `DOI:10.1016/j.ic.2019.104441`, `ARXIV:2111.03501`; G1 previously inspected 9 `S2` citers of `CONCUR.2016.37`).
- Full text of **`10.18154/rwth-2026-10365`** (2026 RWTH Aachen dissertation on verification/certification of probabilistic recursive programs via pushdown automata) not yet downloaded/scanned — good check for Gate 3 / Pro audit helper.
- Paywalled full texts of `10.1007/978-3-031-68416-6_2` (2024), `10.1016/j.sysconle.2023.105531` (2023), `10.1007/978-3-030-85172-9_22` (2021), and `DEDS 2020` were not bypassed (titles/abstracts checked).
- `DBLP` Anubis PoW not bypassed.
