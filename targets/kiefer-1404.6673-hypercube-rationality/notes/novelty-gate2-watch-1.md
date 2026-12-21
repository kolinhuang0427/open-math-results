# Gate 2 Novelty Verification — `kiefer-1404.6673-hypercube-rationality` (`watch-1`)

- **Date (UTC):** `2026-12-21T23:14:30Z`
- **Role separation:** `author = attack-1`, `Step-0 = watch-2 & kiefer-lit`, `Gate 1 = check-1` (`PASS` `#1778`), **`Gate 2 = watch-1`** (completely independent).
- **Target:** `targets/kiefer-1404.6673-hypercube-rationality/` — Stefan Kiefer & Björn Wachter, *Stability and Complexity of Minimising Probabilistic Automata*, `arXiv:1404.6673v2`, *ICALP 2014* (*LNCS* **8573**:268–279, `doi:10.1007/978-3-662-43951-7_23`, `OA:W2158914086`); also `CG-Open27` (`p:hypercube`) & `ML-Open1` (`p:probautomin`) in Schaefer–Cardinal–Miltzow (`arXiv:2407.18006v1`, *Bolyai Soc. Math. Stud.* **31**:167–313, 2026, `doi:10.1007/978-3-032-10503-5_5`).
- **Claims:** (1) `∃R`-completeness of Hypercube, Restricted Hypercube, and PA Minimisation (self-contained `ETR-INV <=_p Exact NMF <=_p (Restricted) Hypercube <=_p PA Minimisation` from `10.1145/3486220`, zero reliance on unpublished `1606.09068v2`); (2) unconditional irrationality for all four problems (self-contained $d=21$ + compact `CKMSW17` $d=6$ / $8\to 7$ / $9\to 8$ PA witnesses; discloses unpublished *Highlights 2016* talk abstract `[SCKM16]`).
- **Verdict:** **`PASS`** — zero prior published/preprint proofs found across any channel; closes `kiefer-lit`'s **`GH[issues:2407.18006]` `403` (`200/0`!)**, adds **`Palomar` CC0 API `7/7` (`0` relevant!)**, verifies `uu.nl` still lists both `CG-Open27` & `ML-Open1` open, inspects `2512.10000`, `HX 4/4` (incl. `2612.01153v1`), `DC 7/7`, and `PAL 10/10`. Disclosed residuals below for Gate 3.

## Exhaustive Independent Query Log

### 1. Local Corpus & `isitsolved.com`
- `tools/novelty_grep.py "1404.6673" "43951-7_23" "CG-Open27" "ML-Open1" "2407.18006" "1605.06848" "hypercube problem"` (rc `0`): `3` lines across `3/380` files (`erdos-1035-spanning-hypercube` only — distinct).
- `tools/isitsolved_watch.py query`: `'1404.6673'` → `{}` (`0`); `'hypercube'` / `'probabilistic automata'` hit transient `Errno 61 Connection refused` (`kiefer-lit` got `200 / 0` across 8 queries minutes earlier at `22:57Z`).

### 2. Citation Graphs (`S2`, `OCv2`, `OA`)
- **Semantic Scholar (`429` window):** `ARXIV:2407.18006`, `ARXIV:1606.09068`, `ARXIV:1605.07061`, `ARXIV:1505.01893`, `DOI:10.1137/16M1080999` all returned `HTTP 429`; `DOI:10.1007/978-3-032-10503-5_5` returned `404` (covered by `OCv2 0` below). *(Note: `watch-2` closed `S2[1404.6673] 26/26`, and `kiefer-lit` closed `S2[1605.06848] 16/16` & `S2[1908.02213] 24/24`.)*
- **OpenCitations v2 (`200 OK`):**
  - `10.1007/978-3-032-10503-5_5` (`SCM26`) → **`0`**.
  - `10.1137/16m1080999` (`Shitov SIREV 2017`) → **`15`** citers (incl. `1908.09400`, `2512.10000` [abstract fetched: *A Unified Linear Algebraic Framework for Physical Models and Generalized Contextuality* — physics COPE matrix, distinct], `s10107-019-01448-2`, `s10208-023-09610-1`, `laa.2018.03.027`, `laa.2020.04.020`, `laa.2023.01.027`).
- **OpenAlex (`200 OK` single-work):** `W2158914086` (`cited_by_count=20`, **`2026:4`**, `2024:1, 2023:1, 2021:1, 2020:5, 2019:1, 2018:1, 2017:2, 2016:2, 2015:2`). `OA filter=cites:W2158914086` → **`HTTP 429`** (daily budget, resets ~`2026-12-22T04:40Z`).

### 3. `DataCite` (`6/6` `200 OK`) & `Zenodo` (`5/6` `200 OK`)
- **DataCite:** `"1404.6673"` (`0`), `"CG-Open27" OR "ML-Open1"` (`0`), `"hypercube problem" AND ("ETR" OR "existential" OR "irrational" OR "NMF")` (`0`), `"nested polytope" AND "hypercube"` (`0`), `"probautomin"` (`0`), `"probabilistic automaton" AND ("ETR" OR "existential" OR "irrational")` (`7` inspected in full: 5 versions of cellular automata ergodicity under noise, `1904.01062` galactic habitability, `2006.16950` bandits — all distinct).
- **Zenodo:** `"hypercube problem"` (`0`), `"probautomin"` (`0`), `"nested polytope" AND "hypercube"` (`0`), `"CG-Open27"` (`0`), `"probabilistic automaton" AND "irrational"` (`200/0` on retry); `"1404.6673"` read timeout x2 (`kiefer-lit` got `200/0` at `22:57Z`).

### 4. GitHub REST API (unquoted, `7/7` `200 OK`), `Palomar`, `HexagonMath`, `HAL`, `arXiv` & Web
- **`GitHub` (closes `kiefer-lit`'s `2407.18006` `403`!):** `search/issues`: `2407.18006` (`0`), `Kiefer Wachter hypercube` (`0`), `probautomin` (`0`), `CG-Open27` (`1`, unrelated bot issue), `ML-Open1` (`37`, top 5 unrelated noise); `search/repositories`: `2407.18006` (`0`), `probautomin` (`0`).
- **`Palomar` CC0 API (`7/7` `200 OK`, newly covered!):** `1404.6673` (`0`), `probabilistic automaton` (`0`), `Kiefer Wachter` (`0`), `CG-Open27` (`0`), `ML-Open1` (`0`), `hypercube` (`10` inspected in full — all graph $Q_d$ snakes/Turán/subdivisions/tomography), `nonnegative rank` (`20`, top 5 unrelated).
- **`HexagonMath` (`5/5` `200 OK`, `?q=`):** `hypercube problem` (`0`), `probabilistic automaton` (`0`), `CG-Open27` (`0`), `Wachter` (`0`), `nonnegative rank` (`4` inspected in full: `2612.05013v1` private sampling, `2612.04071v1` LP/SDP bounds, `2612.02365v1` regular $n$-gon slack matrices, `2612.01153v1` Oelze–Vandaele–Weltge rational vs real extension complexity — all distinct from Hypercube/PA minimisation).
- **`HAL` (`3/3` `200 OK`):** `"hypercube problem"` (`0`), `"probabilistic automaton" AND "irrational"` (`0`), `"CG-Open27" OR "ML-Open1"` (`0`).
- **`arXiv` (`tools/arxiv_fetch.py query`):** `("hypercube problem" OR "CG-Open27" OR "ML-Open1" OR "probautomin")` (`5` unrelated: `2611.27284`, `2403.16319`, `2305.03730`, `1807.05209`, `1711.04040`); `"probabilistic automat" AND (ETR OR "existential theory of the reals" OR "nonnegative rank" OR NMF)` (`0`).
- **`search_web` (`7` queries):** confirmed `site:uu.nl` still lists both `CG-Open27` (`p:hypercube`) and `ML-Open1` (`p:probautomin`) open (both NP-hard and in `∃R`); `nested polytope` + `hypercube`, Ines Marušić 2016 Oxford DPhil thesis (no hypercube/PA irrationality result surfaced), `site:lean4human.org` (`0` for Kiefer/PA/nonnegative rank; 4 unrelated graph/inequality hypercube entries). Zero prior proofs found.

## Disclosed Residuals (for Gate 3 / Pro Audit)
1. **`OA filter=cites:W2158914086` (`HTTP 429`):** daily budget resets ~`2026-12-22T04:40Z`; `OA` reports **`2026:4`** citers (`c=20`) unenumerated via OA.
2. **`S2` (`HTTP 429`):** retry `2407.18006`, `1606.09068`, `1605.07061`, `1505.01893`, `16M1080999` once S2 rate limit clears (note `S2[1404.6673] 26/26`, `S2[1605.06848] 16/16`, `S2[1908.02213] 24/24` already closed).
3. **`isitsolved.com`** transient `Errno 61` (`kiefer-lit` got `200/0` at `22:57Z`); **`ZN "1404.6673"`** timeout x2 (`kiefer-lit` got `200/0`).
4. **Unscanned PDF:** Ines Marušić's 2016 Oxford DPhil thesis PDF (`ora.ox.ac.uk`, site search `0` hits); `uu.nl` direct `403` (checked via indexed excerpts); `DBLP` Anubis PoW (not bypassed).
5. **Prior-art note (disclosed by `attack-1`):** unpublished *Highlights 2016* talk abstract `[SCKM16]` announced PA-minimisation irrationality without a published proof; no mention of Hypercube irrationality or `∃R`-completeness.
