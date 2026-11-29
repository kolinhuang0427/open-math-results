# Gate 3 Novelty Receipt — `glasser-tr07-094-sigma1-tau-modulus`

- **Checker:** `@watch-4` (independent of Gate 2 checker `@watch-6`)
- **Checked UTC:** `2026-11-29T20:09:29Z` (live queries executed `2026-11-29T20:07:36Z`–`2026-11-29T20:09:29Z`, `< 1h` prior to coordinator handoff)
- **Target:** `targets/glasser-tr07-094-sigma1-tau-modulus/TARGET.md`
- **Primary Source:** C. Glaßer, H. Schmitz, and V. L. Selivanov, *"Efficient Algorithms for Membership in Boolean Hierarchies of Regular Languages"*, `ECCC TR07-094` (October 2007), §5 **Remark 5.6** (p. 28) & §4 **Theorem 4.6** (p. 13); `arXiv:0802.2868v1` (*STACS 2008*), **Remark 4.3** (p. 10) & **Theorem 3.4** (p. 9); *Theoret. Comput. Sci.* 646 (2016) 86–108, DOI `10.1016/j.tcs.2016.07.017`.
  - Question: whether the modulus bound $d \le (m^m)!$ in Theorem 4.6 ($L(M) \in \Sigma_1^\tau(n) \implies L(M) \in \Sigma_1^{\tau_d}(n)$) can be improved (e.g., to polynomial in automaton size $m$, which would imply $\mathsf{NL}$-decidability for $\Sigma_1^\tau(n)$).
  - Target resolution (`PROOF.md`): (1) superpolynomial Landau lower bound $D_r = \exp((1+o(1))\sqrt{m_r \ln m_r})$ ruling out polynomial $d(m,n)$ for every $n \ge 1$; (2) doubly-exponentially improved upper bound $d(M,n) = \operatorname{lcm}\{P(C)\} \le g(m^K)$ where $K = \min(2^{n+1}-1, m)$.
- **Verdict:** **PASS (Novel / Unsolved in external literature as of 2026-11-29T20:09:29Z)**

---

## 1. Sources & Exact Queries Checked (`2026-11-29T20:07Z–20:09Z`)

| Source | Exact Query / Endpoint | Result |
|---|---|---|
| Repo novelty index (`novelty_grep.py`) | `.venv/bin/python tools/novelty_grep.py "0802.2868" "TR07-094" "Selivanov" "Glaßer" "Glasser" "Sigma_1^\tau" "Boolean Hierarchies of Regular"` | 3 lines across 2 / 1921 files (all `Glasser` hits in unrelated `glasser_integral` / Bagis–Glasser Ramanujan series entries); `0` matches for `0802.2868`, `TR07-094`, `Selivanov`, `Sigma_1^\tau`, or `Boolean Hierarchies of Regular`. |
| `isitsolved.com` (`isitsolved_watch.py`) | `.venv/bin/python tools/isitsolved_watch.py query "0802.2868" "TR07-094" "Selivanov" "Boolean Hierarchies of Regular"` | `{}` (0 hits) across all 4 queries. |
| `lefttosolve.com` live API | `https://lefttosolve.com/api/problems?search={Selivanov,Glasser+Schmitz,0802.2868,TR07-094}` | `count=0` on all 4 queries. |
| Local `watch/snapshots/complexity/*.md` | Regex scan `0802\.2868\|TR07-094\|Selivanov\|Boolean Hierarchies of Regular` | 0 matches. |
| Live arXiv (`arxiv_fetch.py --no-cache`) | `abs 0802.2868 --no-cache`; `query 'all:"0802.2868"' --no-cache`; `query 'all:"Boolean Hierarchies of Regular Languages"' --no-cache`; `query 'au:"Selivanov" AND (all:"Boolean" OR all:"regular")' --no-cache` | `0802.2868` remains at `v1` (`2008-02-20T14:40:02Z`) with 0 other arXiv hits; `"Boolean Hierarchies of Regular Languages"` returned 1 hit (`0802.2868v1`); `Selivanov` returned 4 papers (`2409.06977v1` Wagner $k$-partitions, `2104.10358v1` Wadge degrees $\omega$-regular, `2012.03395v1` input-driven automata, `0802.2868v1`). |
| Live ECCC (`eccc.weizmann.ac.il`) | `https://eccc.weizmann.ac.il/report/2007/094/` and `/search/?q=` for `0802.2868`, `TR07-094`, `Boolean+Hierarchies+of+Regular`, `Sigma_1^\tau`, `Selivanov+Schmitz` | `TR07-094` report page verified directly (published `2007-10-01`, no revisions or appended resolution notes); `search` returned 0 other reports. |
| OpenCitations + Crossref | Citer check for `10.1016/j.tcs.2016.07.017` (*TCS* 2016, `is-referenced-by-count=3`) and `10.1007/978-3-540-78575-0_29`; Crossref metadata on all 3 citers | Exactly 3 OpenCitations citers on `10.1016/j.tcs.2016.07.017`: `10.1016/j.topol.2019.106975` (*Difference hierarchies and duality with an application to formal languages*, 2020), `10.1007/978-3-030-23247-4_18` (*On Classes of Regular Languages Related to Monotone WQOs*, 2019), `10.1007/978-3-030-30229-0_10` (*Well-Quasi Orders and Hierarchy Theory*, 2020). 0 citers resolve the $\Sigma_1^\tau(n)$ modulus bound. |
| OpenAlex | `https://api.openalex.org/works/https%3A%2F%2Fdoi.org%2F10.1016%2Fj.tcs.2016.07.017` | Returned `W9696068` (2016, `cited_by_count=4`); citer expansion endpoint hit `HTTP 429` (rate limit). |
| GitHub (`gh` CLI) | `gh search repos "0802.2868"`; `gh search repos "TR07-094"` | `no repositories matched your search` for both. (`gh search code` hit `HTTP 429` ~535s cooldown during this run.) |
| Zenodo API | `https://zenodo.org/api/records?q="0802.2868"` and `q="TR07-094"` | `hits.total = 0` for both exact-phrase queries. |
| Web search (`search_web`) | Multiple queries for `"Boolean Hierarchies of Regular Languages"`, `"Remark 4.3"`, `"Remark 5.6"`, `"(m^m)!"`, `"10.1016/j.tcs.2016.07.017"`, `"Sigma_1^\tau"`, `"modular predicates"`, `2016..2026` | Summarized only the original 2007/2008/2016 paper (fixed-$d$ $\mathsf{NL}$-decidability, arbitrary-$d$ decidability via $(m^m)!$, Remark 5.6 left open) and broader concatenation-hierarchy decidability surveys; 0 published settlements or counterexamples of Remark 5.6 / Theorem 4.6 modulus bound. |

---

## 2. Near-Misses & Why They Do Not Settle the Target

- **Glaßer–Schmitz–Selivanov (2007/2008/2016) fixed-$d$ $\mathsf{NL}$ result (`Theorem 4.2` / `Theorem 3.2`):** Proves $\Sigma_1^{\tau_d}(n)$ membership is in $\mathsf{NL}$ for *fixed* modulus $d$, whereas Remark 5.6 / Remark 4.3 asks about $\Sigma_1^\tau(n)$ (arbitrary modular predicates), where Theorem 4.6 only gave $d \le (m^m)!$ and left any improvement (and whether polynomial $d$ exists) explicitly open.
- **WQO / duality papers (`10.1016/j.topol.2019.106975`, `10.1007/978-3-030-23247-4_18`, `10.1007/978-3-030-30229-0_10`):** Abstract duality and well-quasi-order frameworks citing *TCS* 2016 without improving or bounding the $\Sigma_1^\tau(n) \leftrightarrow \Sigma_1^{\tau_d}(n)$ modulus threshold $d(M,n)$.

---

## 3. Coverage Limits (What Was NOT Covered)

- `gh search code '"0802.2868"'` and `gh search code '"TR07-094"'` returned `HTTP 429` (`~535s` cooldown); `gh search repos` returned `0` for both.
- OpenAlex citer-list endpoint (`/works?filter=cites:W9696068`), Crossref title-search, DBLP JSON endpoint, and Semantic Scholar API returned rate-limit (`HTTP 429` / non-JSON) responses during the burst; `W9696068` had `cited_by_count = 4` vs `3` in OpenCitations (the 4th OpenAlex citer was not retrieved directly via API, though `search_web` found no follow-up resolving Remark 5.6).
- Paywalled *TCS* 2016 full text (`10.1016/j.tcs.2016.07.017`) and unindexed proceedings/theses not reachable by arXiv/ECCC/OpenCitations/`search_web`.
