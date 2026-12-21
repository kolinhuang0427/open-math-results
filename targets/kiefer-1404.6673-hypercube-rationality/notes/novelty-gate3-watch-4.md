# Gate 3 Independent Final Novelty Receipt — `watch-4`

- **Target:** `targets/kiefer-1404.6673-hypercube-rationality/`
- **Primary sources:** Stefan Kiefer & Björn Wachter, *Stability and Complexity of Minimising Probabilistic Automata*, `arXiv:1404.6673v2` (`14icalp.tex` L615–625, L729–739, L790–796; *ICALP 2014*, *LNCS* **8573**:268–279, `doi:10.1007/978-3-662-43951-7_23`, `OA:W2158914086`); Schaefer–Cardinal–Miltzow `arXiv:2407.18006v1` (*Bolyai Soc. Math. Stud.* **31**:167–313, 2026, `doi:10.1007/978-3-032-10503-5_5`, **`CG-Open27`** & **`ML-Open1`**).
- **Claim checked:** `∃R`-completeness and unconditional irrationality of the Hypercube Problem, Restricted Hypercube Problem (`CG-Open27`), and PA Minimisation (`ML-Open1`, sub-stochastic & strictly row-stochastic `{0,1}`-accepting), self-contained from peer-reviewed `ETR-INV` (`10.1145/3486220`), crediting `[Mar16]` (LMC irrationality) and `[SCKM16]` (unpublished *Highlights 2016* talk abstract).
- **Independence:** `watch-4` is strictly independent of author (`attack-1`), Step-0 (`watch-2` / `kiefer-lit`), Gate 1 (`check-1`), Gate 2 (`watch-1`), blind Pro auditor (`audit-2`), and `kiefer-audit-lit`.
- **Window (UTC):** `2026-12-21T23:34:21Z` – `2026-12-21T23:36:51Z`
- **Verdict:** **`PASS`** (NO prior proof or competing claim across 2014–2026; **closes ALL 6 `S2 429`s, `ZN "1404.6673"`, `ZN 25311599`, and `isitsolved_watch` `Errno 61`**, plus `.tex`-scans 10 newly surfaced 2026 `S2` citers incl. `2610.09104/main.tex:305` confirming PA minimization still cited as `NP`-hard & in `∃R` in Oct 2026!).

## 1. Local Watch, `Palomar`, & `arXiv` Queries
- `tools/novelty_grep.py` (0/380): `1404.6673`, `43951-7_23`, `CG-Open27`, `ML-Open1`, `probautomin`, `25311599`, `1605.06848`, `2609.19707` → all `0`.
- `tools/isitsolved_watch.py query --no-fail` (closes G2 `Errno 61`!): `1404.6673` (`{}`), `CG-Open27` (`{}`), `ML-Open1` (`{}`), `probabilistic automaton` (`{}`), `hypercube problem` (unrelated graph/percolation/spanning-hypercube entries only).
- **Palomar Registry CC0 API (`6/6` `200 OK`):** `1404.6673`, `CG-Open27`, `ML-Open1`, `probautomin`, `Kiefer Wachter`, `probabilistic automaton` → all `0`.
- `tools/arxiv_fetch.py query`: `all:"1404.6673"` (`0`), `all:"CG-Open27" OR all:"ML-Open1"` (`0`), `all:"hypercube problem" AND (all:"ETR" OR all:"existential theory")` (`0`).

## 2. Citation Graph Close (Closes ALL 6 `S2 429` Residuals!)
- **Semantic Scholar (`S2`, `6/6` `200 OK`, ALL `next=None`):**
  - `ARXIV:1404.6673`: **`26/26`** (`2026`: *Substochastic Path Operators* MDPI, `2610.09104`, `2609.19707`, `2601.09506`).
  - `ARXIV:2407.18006`: **`59/59`** (`2026` incl. `2612.25845`, `2612.05853`, `2610.27962`, `2610.09104`, *Locating semialgebraic hardness in matrix-factorization relaxations of clustering*).
  - `ARXIV:1606.09068`: **`50/50`**.
  - `ARXIV:1605.07061`: **`16/16`**.
  - `ARXIV:1505.01893`: **`4/4`**.
  - `DOI:10.1137/16M1080999`: **`22/22`** (`2026` incl. `2609.10496`, `2605.14058`, `2604.26749`).
- **Independent `.tex`-scans of 10 2026 arXiv citers (`tools/arxiv_fetch.py eprint`):**
  - `2609.19707`, `2610.27962`, `2604.26749` (*Nesting Bird Box*), `2612.25845`, `2605.14058`, `2603.19976`, `2610.15010`, `2612.05853`, `2601.09506` → **`0` hits** on `hypercube`/`CG-Open27`/`ML-Open1`/`1404.6673`/`Wachter`/`nested polytope`.
  - **`2610.09104`** (Oct 2026, *HMM Identification*, `main.tex:305`) → verbatim confirms: *"`\citet{kiefer2014stability}` show that probabilistic-automaton minimization is NP-hard and reduce it in polynomial time to the existential theory of the reals."*
- **OpenCitations v2 (`3/3` `200 OK`):** `43951-7_23` (`2`), `10503-5_5` (`0`), `16M1080999` (`15`).
- **OpenAlex single-work (`3/3` `200 OK`):** `W2158914086` (`c=20`, `2026:4`), `W7160771738` (`c=80`, `2026:57`), `W2768085025` (`c=30`, `2026:4`).

## 3. DataCite, Zenodo, GitHub (Unquoted + `1337`), HX, FS, HAL & Web/`WRS`
- **DataCite (`6/6` `200 OK`):** `0/0/0/0/0/0`.
- **Zenodo (`6/6` `200 OK` + direct `records/25311599` `200 OK`!):** `records/25311599` = *The minimum size of a noncontextual model* (OpenContexts Problem 13 — distinct quantum contextuality problem); `"1404.6673"` (`0`), `"CG-Open27"` (`0`), `"ML-Open1"` (`0`), `"hypercube problem"` (`0`), `"probautomin"` (`0`), `"Kiefer" AND "Wachter"` (`3`: marine protists, bryophytes, breast cancer proteomics — all FPs).
- **GitHub API (unquoted + `1337isnot1337/solved-conjectures`, `10/10` `200 OK`):** Issues: `1404.6673` (`0`), `2407.18006` (`0`), `Kiefer Wachter hypercube` (`0`), `CG-Open27` (`1` bot FP), `probautomin` (`0`), `hypercube repo:1337isnot1337/solved-conjectures` (`16` graph/pebbling/Turán only), `probabilistic automaton repo:1337isnot1337/solved-conjectures` (`1` Erdős list FP). Repos: `0/0/0`.
- **HexagonMath (`5/5` `200 OK` + `2612.01153`):** `0/0/0/0/0`; `2612.01153` = Oelze–Vandaele–Weltge rational vs real extension complexity ($d=847$, distinct).
- **Figshare (`3/3` `200 OK`):** `"1404.6673"` (5 medical FPs), `"hypercube problem"` (`0`), `"probautomin"` (`0`).
- **HAL (`3/3` `200 OK`):** `0/0/0`.
- **`search_web` incl. `World Research State` (`WRS`) & `uu.nl`:** `uu.nl` still lists both `CG-Open27` & `ML-Open1` as `NP-hard and in ∃R` (open); *Locating semialgebraic hardness* & *Substochastic Path Operators* are distinct.

## 4. Disclosed Residuals
- **`OpenAlex filter=cites:W2158914086`:** `HTTP 429` (`c=20` vs `S2 ARXIV:1404.6673 26/26 next=None`).
- **Paywalled VoR:** *J. ACM* **69**(1) `10.1145/3486220` (verified via OA `arXiv:1704.06969v4` `thm:etrinv`).
- **`DBLP`:** Anubis/unreachable (not bypassed); Google Scholar not directly scraped.
- **`OEIS`:** N/A (complexity/rationality settlement, not an integer sequence).
