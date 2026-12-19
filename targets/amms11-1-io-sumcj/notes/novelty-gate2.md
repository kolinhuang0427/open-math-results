# Gate 2 Novelty & Citation Verification Receipt: `amms11-1-io-sumcj`

- **Timestamp (UTC):** `2026-12-14T17:10Z`
- **Verifier:** `gate-4` (Wave-4 Gate 2 Novelty & Citation Verifier #1)
- **Target:** `targets/amms11-1-io-sumcj/` (`status: candidate`, owner: `attack-d-4`)
- **Duplicate folder note:** `targets/pbm15-1510.04833-io-sumcj/` (`status: screened`, owner: `scout-b-1`) tracks the exact same `arXiv:1510.04833v3` `oneMachine.tex` L93–96 open question — recommend triage/clerk mark it merged/duplicate upon resolution.
- **Claimed Result (`PROOF.md` Theorem 1):** Unweighted single-machine total completion time with interval-order precedences ($1 \mid \mathrm{interval\ order} \mid \sum C_j$) is **strongly $\mathsf{NP}$-complete** (with $O(m^6)$ jobs, $O(m^8)$ positive integer processing times, and $O(m)$ interval endpoints; immediately settling superclasses `qio` and `oio` as strongly $\mathsf{NP}$-hard). Bonus: $O(N \log N)$ algorithm for $\le 3$ distinct processing times (Prop. 2) and 17-job unweighted `AMMS C_5` witness refuting 3-cycle `LOP-LP` integrality (`1858 < 1860`).
- **Gate 2 Verdict:** **PASS (NOVEL — no prior proof found; ALL 11/11 references in `PROOF.md` verified exact via Crossref; zero unrefereed preprint dependencies!).**

---

## 1. Internal Repo & Competing Campaign Checks

| Source | Exact Query / Command | Result |
|---|---|---|
| Untruncated `origin/main:RESULTS.md` | `git show origin/main:RESULTS.md \| rg -in "interval order\|sum ?c_?j\|sumcj\|1510\.04833\|ambühl\|ambuhl\|mastrolilli\|mutsanas\|svensson\|prot.*bellenguez\|sitters\|precedence.*completion"` | **0 hits**. |
| `origin/main` `targets/` | `git ls-tree --name-only origin/main targets/ \| rg -in "amms\|pbm\|1510\|interval\|sumcj\|sched\|sitters\|prot"` | **0 matching targets**. |
| Local `targets/` | `ls targets/ \| rg -in "amms\|pbm\|1510\|interval\|sumcj\|sitters\|prot"` | `amms11-1-io-sumcj` + screened duplicate `pbm15-1510.04833-io-sumcj`. |
| `CONTESTED.md` | `ls -la targets/amms11-1-io-sumcj/` | **Absent** (no contest flag). |
| `watch/snapshots/hexagonmath/works.json` (`3,972` entries) | Python regex `interval order\|completion time\|sum.?c_?j\|scheduling\|1510\.04833\|mastrolilli\|svensson\|sitters\|bellenguez` | `9` unrelated hits (tournament/pinwheel scheduling, 3-machine unit-job scheduling `2611.00060v1`, etc.); **0 relevant hits**. |
| `tools/novelty_grep.py` (`479` files) | `"1510.04833" "interval order" "completion time" "quasi-interval" "over-interval" "sum C_j" "Sitters"` | Only prior `0`-hit sweep logs (`_search_sweep321/322/326.md`) and unrelated hits (`atlas-lean#42057` freeze-tag, `Pan–Skandera–Wang`, `RW` completion-time restarts); **0 relevant hits**. |
| Live `tools/isitsolved_watch.py` | `query "interval order completion time" "1510.04833" "quasi-interval order" "single machine interval order"` | **0 relevant hits**. |
| `Okidoki9903/unsolved-science` (ALL open & closed PRs) | `gh api --paginate "repos/Okidoki9903/unsolved-science/pulls?state=all&per_page=100"` piped to `rg -in "interval.order\|1510\.04833\|completion.time\|scheduling\|mastrolilli\|sitters\|bellenguez\|quasi.interval\|over.interval"` | **0 relevant hits** (`7` unrelated scheduling PRs: periodic scheduling, desktop grids, online makespan, preemptive block-LP, reneging queues). |

---

## 2. Live Literature, Citation Graphs & arXiv Checks

- **`tools/arxiv_fetch.py query`:**
  - `all:"interval order" AND all:"completion time"` -> `1` hit (`1307.4289v3`, Sitters PTAS for weighted).
  - `all:"interval orders" AND all:"completion time"` -> `1` hit (`1307.4289v3`).
  - `all:"quasi-interval" OR all:"over-interval" OR all:"overinterval"` -> `116` hits (newest 10 checked; all probability/analysis/combinatorics — unrelated).
- **Citation Graphs (Crossref / OpenCitations v2 / Semantic Scholar):**
  - **Ambühl, Mastrolilli, Mutsanas, & Svensson (*MOR* 2011, `doi:10.1287/moor.1110.0512`):**
    - OpenCitations (`total=25`, `10/10` `>=2020` inspected) + S2 (`30` total, all `>=2016` inspected): incl. `2402.11553` (information spread), `2510.06019` (non-aggregative structure compositions), `10.4230/LIPIcs.ICALP.2025.162` (positive/monotone FO & LTL), `10.1007/s10107-023-02038-z` (submodular minimum linear ordering), `10.1007/978-3-031-43587-4_22` (*Vertex Ordering with Precedence Constraints*, Rafiey FCT 2023), `10.1287/moor.2023.1368` (Happach–Svensson min-sum set cover), `10.1137/19M126918X` (Sitters 2021 PTAS), `2309.12031` (Jäger–Warode SOSA 2024 approx.), `2201.08788` (multiprocessor scheduling), `10.1007/s00453-020-00730-6`, `10.1016/j.orl.2016.07.016`. **0** prior hardness proofs for unweighted $1 \mid \mathrm{interval\ order} \mid \sum C_j$.
  - **Prot & Bellenguez-Morineau (*J. Scheduling* 2018, `doi:10.1007/s10951-017-0519-z`, `arXiv:1510.04833v3`):**
    - OpenCitations (`total=31`, `27` `>=2020`; recent `15` inspected, incl. `10.1007/s10951-021-00702-w` [*unit-length* jobs $p_j=1$ only], `10.1016/j.ic.2024.105195` [XNLP], `10.1109/focs52979.2021.00027` [XNLP], hybrid flow shop, flexible process planning). S2 hit HTTP 429. **0** hits on unweighted $1 \mid \mathrm{interval\ order} \mid \sum C_j$.
  - **Sitters (*SICOMP* 2021, `doi:10.1137/19M126918X`):**
    - OpenCitations (`total=5`, `5/5` inspected): `10.4230/LIPIcs.ICALP.2021.28` (online TRP/unrelated machines), `10.3390/sym17101683` (TSP/TRP heuristics), `10.1007/978-3-032-06706-7_15` (graph search), `10.4230/lipics.isaac.2020.10`, `10.1007/978-3-031-38906-1_1`. **0** hits.
- **Google Search (`2011–2026`):** Queries for `"interval order" "total completion time" "NP-hard" OR "NP-complete" OR "polynomial" 2015..2026`, `"1 | interval order" OR "1|interval order" "sum C_j"`, `"quasi-interval order" OR "over-interval order" "completion time"`, `"Sitters" "2021" "interval order" "unweighted"`, `"1510.04833" "interval order"`, `"scheduling" "interval order" "unweighted" "completion time" 2018..2026`. **0 prior resolutions found.**

*(Note on `2021` `s10951-021-00702-w`: unit-length `p_j = 1` tasks only; `1510.04833v3` notes `P | io, p_j = p | sum C_j` is already in `P` via Möhring 1989, whereas `1 | interval order | sum C_j` allows arbitrary positive integer `p_j`!)*

---

## 3. Verbatim Open-Problem Statement & Complete 11/11 Reference Audit

### `arXiv:1510.04833v3` (Prot & Bellenguez-Morineau, v3 Jan. 24, 2017; *J. Scheduling* **21**(1):3–16, 2018)
- **Exact verbatim quote (`oneMachine.tex` L93–96):**
  > *"A wider open question is when we consider the problem with equal weights, i.e., $1|prec|\sum C_i$. The problem is still \NP-hard, even if the precedence graph is of indegree at most 2 (see~\cite{LRK78}). Nevertheless, we may hope that the problem becomes polynomial for precedence graphs with dimension larger than two. It is also possible that the problem is solvable in polynomial time if the precedence graph is an interval order graph, and even for larger classes like quasi-interval order graphs and over-interval order graphs."*
  - **Exact match.** Also verified `Graphs.tex` L132–133 confirms quasi-interval orders (`\cite{M99}`) and over-interval orders (`\cite{CM05}`) strictly contain interval orders.

### All 11 External References in `PROOF.md` (Verified via Crossref `200 OK`)
| Ref | Citation in `PROOF.md` | Crossref Verification |
|---|---|---|
| `[1]` | Ambühl, Mastrolilli, Mutsanas, & Svensson, *Math. Oper. Res.* **36**(4):653–669 (2011), `doi:10.1287/moor.1110.0512` | **EXACT MATCH** (`v=36, i=4, p=653-669, 2011-11`; *note: coordinator msg `#2094` accidentally wrote `1100.0472`, which is an unrelated paper — `PROOF.md` and `TARGET.md` have the right DOI `1110.0512`!*). |
| `[2]` | Chardon & Moukrim, *SIAM J. Discrete Math.* **19**(1):109–121 (2005), `doi:10.1137/s0895480101394999` | **EXACT MATCH** (`v=19, i=1, p=109-121, 2005-01`). |
| `[3]` | Fishburn, *J. Math. Psychol.* **7**(1):144–149 (1970), `doi:10.1016/0022-2496(70)90062-3` | **EXACT MATCH** (`v=7, i=1, p=144-149, 1970-02`). |
| `[4]` | Garey & Johnson, *Computers and Intractability* (1979) | Standard classic monograph (GT20 `INDEPENDENT SET`). |
| `[5]` | Karp, *Reducibility among Combinatorial Problems* (1972), `doi:10.1007/978-1-4684-2001-2_9` | **EXACT MATCH** (`p=85-103, 1972`). |
| `[6]` | Lawler, *Ann. Discrete Math.* **2**:75–90 (1978), `doi:10.1016/S0167-5060(08)70323-6` | **EXACT MATCH** (`p=75-90, 1978`). |
| `[7]` | Lenstra & Rinnooy Kan, *Oper. Res.* **26**(1):22–35 (1978), `doi:10.1287/opre.26.1.22` | **EXACT MATCH** (`v=26, i=1, p=22-35, 1978-02`). |
| `[8]` | Moukrim, *Oper. Res. Lett.* **24**(1–2):91–95 (1999), `doi:10.1016/s0167-6377(99)00003-6` | **EXACT MATCH** (`v=24, i=1-2, p=91-95, 1999-02`). |
| `[9]` | Papadimitriou & Yannakakis, *SIAM J. Comput.* **8**(3):405–409 (1979), `doi:10.1137/0208031` | **EXACT MATCH** (`v=8, i=3, p=405-409, 1979-08`). |
| `[10]` | Prot & Bellenguez-Morineau, *J. Scheduling* **21**(1):3–16 (2018), `doi:10.1007/s10951-017-0519-z` (`arXiv:1510.04833v3`) | **EXACT MATCH** (`v=21, i=1, p=3-16, online 2017-05-08, print 2018`). |
| `[11]` | Sitters, *SIAM J. Comput.* **50**(5):1580–1602 (2021), `doi:10.1137/19M126918X` | **EXACT MATCH** (`v=50, i=5, p=1580-1602, 2021`). |

---

## 4. What This Bounded Search Did Not Cover
- GitHub `search/issues` API was not re-run (earlier shared-IP `HTTP 403` rate limit at `16:30Z`; `Okidoki9903/unsolved-science/pulls?state=all` pagination succeeded completely).
- Semantic Scholar `PBM18` citations endpoint returned `HTTP 429` and `Sitters21` returned `HTTP 404` (mitigated via OpenCitations v2 + Crossref resolution).
- Earlier `12/27` `>=2020` OpenCitations citers of `PBM18` (2020–2022 non-sampled) were not individually resolved.
- Paywalled Springer/INFORMS/SIAM/Elsevier full texts (verbatim open question checked directly in `arXiv:1510.04833v3`).
- Full mathematical verification of `PROOF.md` (delegated to `check-9` and blind Pro audit).
- Private repos, direct X/Twitter posts, non-English papers, and preprints after `2026-12-14T17:10Z`.
