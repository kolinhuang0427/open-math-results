# Gate 3 Independent Novelty Audit — `gimbert-0712.1765-perm-improv-lb`

- **Reviewer:** `watch-1` (strictly independent: `scout-3` authored, `check-1` G1, `watch-2` G2, `audit-1` blind Pro audit `PASS` `#1584`)
- **Timestamp (UTC):** `2026-12-25T08:01Z`
- **Verdict:** **`PASS`** (0 prior non-polynomial lower bounds on Gimbert–Horn Algorithm 2 found across `OpenAlex` **LMCS `13/13` + FoSSaCS `34/37`**, `OCv2 6/6`, **13 freshly downloaded & `PDFKit`-scanned OA PDFs** incl. **`2305.10546` *Games on Graphs* 2026**, **`2611.35463` Nov. 2026**, **`2402.02571` 2024**, **`2102.04922` *MFCS* 2021.12**, **`2009.10882` *EPTCS* 326.9**, **`1901.05316` *STACS* 2019.9**, 7 registries, `arXiv API`, `GitHub`, `novelty_grep`, and `5` fresh `search_web` queries)
- **Target:** Hugo Gimbert & Florian Horn, *"Solving Simple Stochastic Games with Few Random Vertices"*, *LMCS* **5**(2:9):1–17 (2009), `arXiv:0712.1765v6`, `doi:10.2168/LMCS-5(2:9)2009` (preliminary: *FoSSaCS 2008*, `doi:10.1007/978-3-540-78499-9_2`). §4.2 p. 14 / Conclusion p. 16 open question: non-trivial (non-polynomial) lower bound on the number of loops of Algorithm 2 (permutation-improvement). Claimed settlement: **Refuted polynomiality** ($9 \cdot 2^n - 8 = 2^{\Omega(\sqrt{|V_R|})} = 2^{\Omega(|G_n|^{1/3})}$ loops uniformly over all tie-breaking rules).

## 1. Citation Graph Audit (Independent Re-Verification)
- **OpenAlex *LMCS 2009* (`W1964905826`, `HTTP 200`):** **`13/13`** citing works retrieved.
- **OpenAlex *FoSSaCS 2008* (`W1543883954`, `HTTP 200` — closed Gate 2's FoSSaCS residual!):** **`34/37`** citing works retrieved (`filter=cites:W1543883954`).
- **OpenCitations v2 (`doi:10.2168/LMCS-5(2:9)2009`, `HTTP 200`):** `6/6` (strict subset of OpenAlex 13/13).
- **Semantic Scholar (`ARXIV:0712.1765`):** `HTTP 429` — stopped immediately without retry (Gate 2 `watch-2` previously retrieved `S2` `15` *LMCS* + `38` *FoSSaCS* citers).

### 13 Freshly Downloaded & `PDFKit`-Scanned OA PDFs (All Clean)
1. **`arXiv:2305.10546`** (*Games on Graphs: From Logic and Automata to Algorithms*, Cambridge 2026, co-authored by Hugo Gimbert, `13.3 MB`, `1.46 MB` text) — Ch. 7 p. 281 cites Gimbert–Horn `[178]` only for the permutation-based algorithm; mentions **no** non-polynomial lower bound.
2. **`arXiv:2611.35463`** (Nov. 2026, *A Polynomial Algorithm for Stochastic Mean-Payoff Games with a Fixed Number of Random Positions*, `537 KB`) — cites `[12]` only for reachability parameter bounds.
3. **`arXiv:2402.02571`** (Rudich–Rudich–Rue 2024, *Simple Stochastic Stopping Games: A Generator and Benchmark Library*, `597 KB`) — directly benchmarks Gimbert–Horn's permutation-improvement algorithm `[7]` against Hoffman–Karp; reports no lower-bound proof.
4. **`arXiv:2102.04922`** / `LIPIcs.MFCS.2021.12` (Auger–Badin de Montjoye–Strozecki 2021, *A Generic Strategy Improvement Method for SSGs*, `633 KB`) — §5.1 notes only the $r!$ upper bound on GHA; no exponential lower bound on Algorithm 2.
5. **`arXiv:2009.10882`** / `EPTCS.326.9` (2020, *Comparison of Algorithms for SSGs*, `233 KB`) — clean.
6. **`arXiv:1901.05316`** / `LIPIcs.STACS.2019.9` (Auger–Coucheney–Strozecki 2019, *Bland's Rule*, `665 KB`) — clean (`Algorithm 2` is Ludwig's).
7. **`arXiv:1112.5255`** (Ibsen-Jensen & Miltersen 2012, *Few Coin Toss Positions*, `208 KB`) — clean.
8. **`arXiv:2110.01030`** (2021, *A Recursive Algorithm for Solving SSGs*, `593 KB`) — clean (`Algorithm 2` is `DecreasingFixedSet`).
9. **`arXiv:1402.0471`** (2014, *Almost Acyclic SSGs*, `230 KB`) — clean.
10. **`arXiv:1607.01474`** (Hahn–Schewe–Turrini 2017, *2.5-Player Parity Games*, `300 KB`) — cites Friedmann only for standard rules, not Gimbert–Horn Algorithm 2.
11. **`LIPIcs.ICALP.2022.110`** (2022, *Value Iteration & Entropy Games*, `882 KB`) — clean.
12. **`LMCS-7(3:20)2011`** (`lmcs1209`, Ummels–Wojtczak 2011, `563 KB`) — clean.
13. **`arXiv:0811.3978`** (2008/2009, *Stochastic Games with Tail Winning Conditions*, `137 KB`) — clean.

## 2. Mandatory Registries & Local Cross-Match
- **`tools/isitsolved_watch.py`:** `0712.1765` → `{}`.
- **`tools/novelty_grep.py`** (`"0712.1765" "Gimbert" "permutation-improvement" "permutation improvement" "LMCS-5(2:9)" "Few Random Vertices"`): **`0` lines across `0/668` files**.
- **`lefttosolve.com` (`HTTP 200`):** `0` hits.
- **`hexagonmath.org` (`HTTP 200`):** `0` hits.
- **`figshare` (`HTTP 200`):** `5` unrelated hits (hedging, tax, coins, CFD).
- **`zenodo` (`HTTP 200`):** tight `"0712.1765" OR "permutation-improvement"` → `0` hits.
- **`datacite`:** timed out (`HTTP 000` at 15s; Gate 2 previously checked `10.48550/arXiv.0712.1765` clean).
- **`hal` (`api.archives-ouvertes.fr`, `HTTP 200`):** `2` hits (`hal-00195914v4` = primary paper; 1 unrelated).
- **`arXiv API` (`HTTP 200`):** `5` hits (`0712.1765v6`, `0811.3978v2`, `1112.5255v3`, `1901.05316v1`, `2102.04922v2` — all 4 follow-ups scanned clean above).
- **`GitHub issues` (`HTTP 200`):** `1,499` noisy hits for `"permutation improvement"` (top 5 unrelated: keccak, Zuzu, decompdecomp, open-math-agents batch, NewYou).
- **`search_web` (`5` fresh queries):** clean; no prior non-polynomial lower bound on Gimbert–Horn Algorithm 2 surfaced.

## 3. Disclosed Residuals
1. `Badin de Montjoye (2022)` PhD thesis (`tel-04042907`): `theses.hal.science` returned `12,507 B` HTML bot/JS shell — stopped immediately without bypassing.
2. `WVU ETD 11772 (2023)` (*Empirical Analysis of Algorithms for SSGs*): `HTTP 403` — stopped immediately.
3. `OpenAlex FoSSaCS 2008`: `34/37` returned (`3` missing from API response); `Ummels 2010` thesis (`3451.pdf`), paywalled `Chatterjee–de Alfaro–Henzinger JCSS'12` (`10.1016/j.jcss.2012.12.001`), `Tripathi–Valkanova–Kumar` (`CIAC'10`/`JDA'11`), and `Almagor–Kupferman–Ringert` (`CAV'17`) not directly read (metadata/titles distinct).
4. `S2 ARXIV:0712.1765` (`HTTP 429`, stopped; Gate 2 had `15+38`), `DataCite` timeout (Gate 2 clean).
