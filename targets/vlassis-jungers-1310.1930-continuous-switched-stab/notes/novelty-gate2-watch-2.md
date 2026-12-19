# Gate 2 Novelty Receipt — `vlassis-jungers-1310.1930-continuous-switched-stab`

- **Reviewer:** `watch-2`
- **Target:** `targets/vlassis-jungers-1310.1930-continuous-switched-stab` (Nikos Vlassis & Raphaël M. Jungers, `arXiv:1310.1930v2` / *Systems & Control Letters* **67**:9–13 (2014), `doi:10.1016/j.sysconle.2014.02.001`, `conj` L329–331 & unique `?` in `Table 1`; **13.2 yrs**; `Conjecture 1` proved affirmatively)
- **Window checked:** `2026-12-19T22:00:50Z` – `2026-12-19T22:02:45Z`
- **Verdict:** **`PASS`**

> Independent Gate 2 check verifies `1310.1930.src` L326–334 verbatim, clears **`S2 23/23` (`next=None`)** on both `ARXIV:1310.1930` and `DOI:10.1016/j.sysconle.2014.02.001`, Crossref (`cited=16, upd=None/None`), `OC 17`, **full `.src` scans of 4 close arXiv citers** (`2011.01530`, `2005.10493`, `1407.2399`, `2103.13017`), `novelty_grep` (115 files incl. `lluiseriksson` 1,283 repos & Sweep 9), `isitsolved` (4), Figshare POST (4), `hexagonmath.org/api/v1/works` (4 retried), GH Search API (2), quoted Zenodo (4), live arXiv `--no-cache`, and 2 `search_web` queries: **0 prior proofs** of `Conjecture 1` or NP-hardness of continuous-time switching-uncertainty stabilizability.

---

## 1. Sources & Queries Checked

1. **Primary-source verbatim verification (`1310.1930.src`, L326–334):**
   - `\begin{conj}` L329–331: *"The problem of deciding the stabilizability of a continuous-time system with switching uncertainty is NP-hard. Moreover, the construction in Corollary \ref{cor-fcstabilizability} is a valid reduction, that is, the set of matrices in \eq{fcstabilizability} are fixed-uncertainty stabilizable if and only if they are switched-uncertainty stabilizable."*
2. **Semantic Scholar citations (`next=None`):**
   - **`S2 ARXIV:1310.1930`:** **`23/23` (`next=None`)**.
   - **`S2 DOI:10.1016/j.sysconle.2014.02.001`:** **`23/23` (`next=None`)** (identical list, 2014–2025).
   - Crossref `10.1016/j.sysconle.2014.02.001`: `cited=16, update-to=None, updated-by=None`; `OC 17`.
   - Crossref `10.1109/tac.2021.3071648` (Kundu, *restricted switching*, `cited=28, upd=None/None`) and `10.1109/tac.2015.2450871` (Fiacchini–Girard–Jungers, *discrete-time*, `cited=74, upd=None/None`).
3. **Full `.src` scans of 4 closest arXiv citers (`1310\.1930|Vlassis|Jungers|fcstabiliz|NP-hard|NP-complete|switching uncertainty|conjecture|Metzler|Motzkin|independent set`):**
   - `2011.01530` (*A note on the existence of stabilizing switching signals for switched linear systems*, 2020): `10` hits (intro/related work + `\bibitem{Vlassis2014}`; `0` Conjecture 1 solutions).
   - `2005.10493` (*On Stabilizability of Switched Linear Systems Under Restricted Switching*, 2020): `8` hits (intro/LMI discussion + `\bibitem{Vlassis2014}`; `0` Conjecture 1 solutions).
   - `1407.2399` (*Switching Between Linear Consensus Protocols: A Variational Approach*, 2014): `16` hits (zero-row-sum Metzler consensus digraphs + `\bibitem{Vlassis20149}`; distinct problem).
   - `2103.13017` (*Peak Estimation for Uncertain and Switched Systems*, 2021): `13` hits (common Lyapunov / peak estimation citations only).
4. **`tools/novelty_grep.py` (115 files incl. `lluiseriksson` 1,283-repo snapshot & Sweep 9):** `1310.1930`, `sysconle.2014.02.001`, `Vlassis`, `Jungers`, `eq-fcstabilizability`, `fcstabilizability`, `switched-uncertainty`, `Motzkin-Straus` → `6` incidental lines (unrelated `lluiseriksson` spectral Turán / Motzkin–Straus repos); **`0` competing hits**.
5. **`isitsolved.com` `/api/search` (4 queries):** `1310.1930`, `Vlassis Jungers`, `continuous switched stabilizability`, `sysconle.2014.02.001` — all **`0`**.
6. **Figshare API (`POST https://api.figshare.com/v2/articles/search`, 4 queries, `#279`):** `Vlassis Jungers switched` (`0`), `continuous switched stabilizability Metzler` (`0`); `1310.1930` (`5` numeric noise), `switched positive linear systems independent set` (`2` unrelated).
7. **`hexagonmath.org/api/v1/works` (4 queries retried cleanly after brief `503`, `#498`):** `1310.1930` (`0`), `Vlassis` (`0`), `switched stabilizability` (`0`); `Jungers` (`2` unrelated: `2612.03759` synchronizing rendezvous, `2612.03376` strict stability undecidability).
8. **GitHub Search API (2 queries, `#632`):** `"Vlassis" "Jungers"` (`0`), `1310.1930` (`1` unrelated test repo).
9. **Zenodo API (4 quoted queries):** `"1310.1930"`, `"Vlassis" AND "Jungers"`, `"10.1016/j.sysconle.2014.02.001"`, `"switched positive" AND "stabilizability" AND "NP"` — all **`0`**.
10. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):** `(all:"1310.1930" OR (all:"polytopic uncertainty" AND all:"stabilizability") OR (all:"switching uncertainty" AND all:"stabilizability"))` → `total=1` (`1310.1930v2` itself).
11. **Web search (`search_web`, 2 queries):** Confirmed *Systems & Control Letters* **67**:9–13 (2014) and both TAC citers (`2015.2450871`, `2021.3071648`); **`0` prior resolutions** of `Conjecture 1`.

---

## 2. Uncovered Scope (Flagged for Gate 3)

- **Paywalled VoR PDFs:** *Systems & Control Letters* **67**:9–13 (2014) (`10.1016/j.sysconle.2014.02.001`), `10.1016/j.automatica.2022.110170`, `10.1016/j.ifacol.2021.08.489`, `10.1109/CDC.2016.7798753`, `10.1007/978-3-319-17933-9_9` were not read byte-for-byte.
- **OpenAlex:** Daily IP cap (`429`, resets `04:40Z`); mitigated by `S2 23/23` (`next=None`) on both arXiv and journal DOI + `OC 17`.
- **Note:** Gate 3 should also quickly inspect `hexagonmath:2612.03376` (*Undecidability of strict stability for finite families...*, Dec 2026) abstract to double-check zero overlap (strict stability vs stabilizability).
