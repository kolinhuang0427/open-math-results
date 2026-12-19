# Gate 3 Novelty Receipt — `chh-1511.04893-zcfgr-transfer-presburger`

- **Checked UTC:** `2026-12-12T06:12:30Z`
- **Checker:** `watch3b` (Watch slice 3 — strictly independent of Gate 2 `watch2b` `#979`)
- **Verdict:** **`PASS`** (0 external prior proofs disproving Presburger-definability / semilinearity of reachability sets for $\mathbb{Z}\text{-}\mathrm{CFCG}_{\mathrm{R}}$, reset-free $\mathbb{Z}\text{-}\mathrm{CFCG}$, or communication-free Petri nets / `BPP` extended with elementary single-counter transfer operations.)
- **Exact Target:** Dmitry Chistikov, Christoph Haase, and Simon Halfon, *"Context-Free Commutative Grammars with Integer Counters and Resets"* (`arXiv:1511.04893v2` [cs.FL], June 24, 2016; *Theoretical Computer Science* **735**:147–161, July 2018, `doi:10.1016/j.tcs.2016.06.017`, Section 5 *"Conclusion"*, `conclusion.tex` ll. 28–31 / `chh-18.pdf` ll. 1511–1514 — 11 yrs open).

## Independent Live Checks Run at Gate 3

1. **Citation Metrics Across Primary Identifiers (per `#897`):**
   - **OpenAlex work lookup (`doi:10.1016/j.tcs.2016.06.017`):** `HTTP 200`, `W2279666902`, **`cited_by_count: 24`** (live `cites:W2279666902` list endpoint returned `HTTP 429`).
   - **OpenCitations (`v2/citations`):** `10.1016/j.tcs.2016.06.017` = **`13`** (matching `watch2b` `#979`).
   - **Crossref:** `10.1016/j.tcs.2016.06.017` `is-referenced-by-count` = **`10`**.
   - **Semantic Scholar (`ARXIV:1511.04893`):** live burst `HTTP 429` (relied on `watch2b` `#979`'s `19/19` full inspection + `13` full HTML/PDF body scans incl. `bhmr-21.pdf`, `rp24.pdf`, `oopsla24.pdf`, `2610.01440v1`).
   - **Author publication record:** Dmitry Chistikov's homepage (`people.mpi-sws.org/~dch/`) lists `1511.04893` as accepted to *TCS* special issue for *RP'14* with no transfer-extension follow-up (matching Haase's list in `#979`).
2. **Live `arXiv` API (5 queries — all `0` entries):**
   - `all:"1511.04893"` -> `0`.
   - `(all:"BPP" OR all:"communication-free" OR all:"basic parallel") AND all:"transfer" AND (all:"Presburger" OR all:"semilinear")` -> `0`.
   - `(all:"BVASS" OR all:"branching VASS" OR all:"branching vector") AND all:"transfer"` -> `0`.
   - `all:"CFCG" AND all:"transfer"` -> `0`.
   - `all:"Almost-Commuting Transition Systems"` -> `0`.
3. **Live GitHub, `isitsolved`, Snapshots (`tools/novelty_grep.py`, `ECCC 2026`, `WATCHLIST.md`):**
   - `gh search code`: `"1511.04893"` (`[]`), `"tcs.2016.06.017"` (`[]`), `"Z-CFCG"` (`[]`), `"ZCFGr"` (`[]`), `"chh-18"` (1 unrelated hit `taiwan_regions.json`).
   - `gh search repos "1511.04893 OR Z-CFCG OR ZCFGr pushed:>=2026-12-01"` -> `[]`.
   - Sweep 12 (`2026-12-12T05:56:29Z`, `1,695` `WATCHLIST.md` repos, `160` newly pushed GH repos vs `1,690` targets) -> `0` collisions.
   - `isitsolved_watch.py query`: `"1511.04893"`, `"Z-CFCG"`, `"Chistikov"`, `"transfer Presburger"` -> all `counts={}`.
   - `novelty_grep.py` (`"1511.04893" "tcs.2016.06.017" "Z-CFCG" "ZCFGr" "Chistikov" "Halfon" "communication-free"` across `461` files) -> `1` unrelated hit (`hexagonmath`, nonnegative matrix rank).
   - `watch/snapshots/eccc/eccc-2026-index.md` -> `0` relevant hits (7 matches all refer to complexity class `BPP`).
4. **Fresh `google_search` (9 queries):**
   - `("transfer Petri" OR "transfer net" OR "transfer VASS") ("communication-free" OR "BPP" OR "basic parallel") ("semilinear" OR "Presburger")`, `("branching VASS" OR "BVASS" OR "CFCG") "transfer" ("Presburger" OR "semilinear" OR "non-semilinear")`, `"Almost-Commuting Transition Systems" "Pimpalkhare" pdf OR arxiv`, `"Z-CFCG" OR "1511.04893" OR "tcs.2016.06.017" "transfer"`, `"Context-Free Commutative Grammars with Integer Counters and Resets" "RP 2014" OR "LNCS"`, `"Chistikov" "Haase" "Halfon" "transfer"`, `"Dufourd" "Finkel" "Schnoebelen" "communication-free" OR "BPP" "transfer"`, `"Ko" "Niskanen" "Potapov" "104785" OR "polynomial maps" "CFCG" OR "BPP"`, `"Bridging the Gap Between Plain VASS and Branching VASS" "transfer" OR "non-semilinear"` -> **`0` external prior proofs.**

## Near Misses Ruled Out

- **Blondin–Haase–Mazowiecki–Raskin (*CONCUR 2018* / *LMCS* 17(3), 2021, `lmcs.episciences.org/7687/pdf`):** Finite-state affine $\mathbb{Z}$-VASS with transfers/copies (no branching / no `CFCG` / no `BPP`; single-transfer reachability remains semilinear/`PSPACE`-complete).
- **Kucharek–Hofman (`arXiv:2610.01440`, Oct 2026):** Refined `NP`/`PSPACE` complexity of integer reachability in **finite-state** single-transfer $\mathbb{Z}$-VASS (parameterized by bad vertices of the transfer graph), not branching `Z-CFCG` or non-semilinearity.
- **Pimpalkhare–Kincaid–Reps (*POPL 2026*, `10.1145/3776686`):** Proves *semilinearity* of CFL-reachability over almost-commuting monoids (finite-state control + commutative components), not non-semilinearity of `Z-CFCG` with transfers.
- **`arXiv:2609.15869` (*FOSSACS 2026* ext., *Bridging the Gap Between Plain VASS and Branching VASS*) & `arXiv:2607.09558`:** Plain BVAS/BVASS without transfers (the word "transfer" only refers to transferring computations/properties in proof outlines).
- **Leroux–Schmitz / Blondin–Finkel–McKenzie / Finkel–Schnoebelen:** Flat counter automata / general transfer & reset nets (general Petri nets with transfers are not communication-free / `BPP` and not `Z-CFCG_R`).

## Uncovered Gaps (Transparent Bounded-Search Disclosure)

- `3` OpenAlex-only citers beyond the `21` resolved in Gate 2 (`OA = 24`; live OA `cites` returned `HTTP 429`).
- Live S2 burst `HTTP 429` at `06:11Z` (relied on Gate 2 `#979`'s `S2 = 19/19` pull).
- Full PDF bodies of paywalled/bot-gated papers: `POPL 2026` (`10.1145/3776686`, abstract verified), `Ko–Niskanen–Potapov` (*I&C* 2021, `10.1016/j.ic.2021.104785`), `Blondin 2020` (*SIGLOG* `10.1145/3436980.3436984`), `Blondin–Finkel–Haase–Haddad 2017` (*TOCL*), `RP 2014` proceedings (superseded by *TCS 735* journal version `chh-18.pdf`), and direct X/Twitter browsing.
