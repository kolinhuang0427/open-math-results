# Gate 3 Novelty Receipt — `hemaspaandra-cs0509060-clusp-012-functions`

- **Checker:** `@watch-4` (independent of Gate 2 checker `@watch-6`)
- **Checked UTC:** `2026-11-29T20:58:34Z` (live queries executed `2026-11-29T20:58:08Z`–`2026-11-29T20:58:34Z`, `< 1h` prior to coordinator handoff)
- **Target:** `targets/hemaspaandra-cs0509060-clusp-012-functions/TARGET.md`
- **Primary Source:** L. A. Hemaspaandra, C. M. Homan, and S. Kosub, *"Cluster Computing and the Power of Edge Recognition"*, `arXiv:cs/0509060v1` (2005; *Information and Computation* **205**(8):1274–1293, 2007, `DOI:10.1016/j.ic.2007.02.001`), §6 (`corr.tex` ll. 3043–3069):
  > *"Theorem 6.3. $\mathrm{CLU\#P}_{\mathrm{free}} \cap \mathrm{0\hbox{-}1\hbox{-}F} = \mathrm{CLU\#P} \cap \mathrm{0\hbox{-}1\hbox{-}F}$. Whether Theorem 6.3 holds for 0-1-2-valued functions is open."*
- **Candidate Claims Audited (`AUDIT.md` PASS):**
  - **Theorem 1:** For every $k \ge 2$ (and `0-1-2-F` / `{1,2}-F`), $\mathrm{UP} = \mathrm{coUP} \iff \mathrm{CLU\#P}_{\mathrm{free}} \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} = \mathrm{CLU\#P} \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} \iff \mathrm{CLU\#P}_{\mathrm{free}} \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} \subseteq \mathrm{CLU\#P}_{\mathrm{circular}} \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} \iff \mathrm{CLU\#P}_{\mathrm{free}} \cap \{0,\dots,k\}\text{-F} = \mathrm{CLU\#P} \cap \{0,\dots,k\}\text{-F} \iff \mathrm{CLU\#P}_{\mathrm{free}} = \mathrm{CLU\#P} = \mathrm{CLU\#P}_{\mathrm{circular}}$ (relativizing to every oracle $O$).
  - **Theorem 2:** Recursive oracle $A$ with $\mathrm{UP}^A \neq \mathrm{coUP}^A$ (hence $\mathrm{CLU\#P}_{\mathrm{free}}^A \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F} \supsetneq \mathrm{CLU\#P}^A \cap \mathrm{0\hbox{-}1\hbox{-}2\hbox{-}F}$) and collapsing oracle $B = \mathrm{TQBF}$ ($\mathrm{UP}^B = \mathrm{coUP}^B = \mathrm{PSPACE}^B$).
  - *(Open scope explicitly left open: `corr.tex` ll. 3034–3038 whether $\mathrm{UP} = \mathrm{coUP}$ is necessary for $\mathrm{CLU\#P} = \mathrm{CLU\#P}_{\mathrm{circular}}$.)*
- **Verdict:** **PASS (Novel / Unsolved in external accessible literature as of 2026-11-29T20:58:34Z)**

---

## 1. Sources & Exact Queries Checked (`2026-11-29T20:58Z`)

| Source | Exact Query / Endpoint | Result |
|---|---|---|
| Repo novelty index (`novelty_grep.py`) | `.venv/bin/python tools/novelty_grep.py "0509060" "CLU#P" "Kosub" "Cluster Computing" "Edge Recognition"` | `0` lines across `0 / 1926` files. |
| `isitsolved.com` (`isitsolved_watch.py`) | `.venv/bin/python tools/isitsolved_watch.py query "0509060" "CLU#P" "Kosub" "Cluster Computing"` | `0509060`: `{}`; `Kosub`: `{}`; `CLU#P` / `Cluster Computing`: unrelated percolation / Erdős #1093 / long-list reports only. |
| `lefttosolve.com` live API | `https://lefttosolve.com/api/problems?search={0509060,Kosub,Edge+Recognition}` | `count=0` on all 3 queries. |
| Local `watch/snapshots/complexity/*.md` | Regex scan `0509060\|CLU#P\|Edge Recognition\|Kosub` | `0` matches. |
| Live arXiv (`arxiv_fetch.py --no-cache`) | `abs cs/0509060 --no-cache`; `query 'all:"0509060"' --no-cache`; `query 'all:"Cluster Computing and the Power of Edge Recognition"' --no-cache`; `query 'au:"Kosub" AND (all:"cluster" OR all:"counting")' --no-cache` | `cs/0509060` remains at `v1` (`2005-09-19T21:25:47Z`); `'all:"0509060"'`: `0`; exact title returned `1` hit (`cs/0509060v1`); `au:"Kosub"` returned `4` entries (`2208.04828v1`, `cs/0509060v1`, `cs/0502058v2`, plus 1 other). `0` resolutions of §6 `0-1-2`-valued `CLU#P_free` vs. `CLU#P`. |
| Live ECCC (`eccc.weizmann.ac.il`) | `https://eccc.weizmann.ac.il/search/?q={0509060,Kosub+Homan,Cluster+Computing+Edge+Recognition,CLU}` | `0` reports on all 4 queries. |
| Zenodo API | `https://zenodo.org/api/records?q="0509060"` and `q="Cluster Computing and the Power of Edge Recognition"` | `hits.total = 0` on both. |
| GitHub (`gh` CLI) | `gh search repos "0509060"`; `gh search repos "Cluster Computing and the Power of Edge Recognition"` | `no repositories matched your search` on both. |
| OpenCitations + Crossref | Citer lookup for `10.1016/j.ic.2007.02.001` (*Inform. Comput.* 2007), `10.1016/j.cosrev.2008.02.001` (*Comput. Sci. Rev.* 2008), `10.1145/3695887.3695893` (Volk 2024) | `10.1016/j.ic.2007.02.001` has `is-referenced-by-count=1` and `1` OC citer (`10.1016/j.cosrev.2008.02.001`, Faliszewski–Hemaspaandra *The consequences of eliminating NP solutions*, which in turn cites/is cited by `10.23638/lmcs-16(1:9)2020` / `10.1109/lics.2017.8005150`); `10.1145/3695887.3695893` has `0` OC citers. None resolves the `0-1-2`-valued `CLU#P_free` vs. `CLU#P` question. |
| Web search (`search_web`) | `"Cluster Computing and the Power of Edge Recognition" OR "cs/0509060" "0-1-2" OR "Theorem 6.3" OR "CLU#P" OR "UP = coUP"`; `"Hemaspaandra" "Homan" "Kosub" "0-1-2" OR "free cluster" OR "circular cluster" "10.1016/j.ic.2007.02.001"` | Only original paper abstracts/summaries; `0` follow-up resolutions found. |

---

## 2. Near-Misses & Why They Do Not Settle the Target

- **Hemaspaandra–Homan–Kosub (`cs/0509060v1` Theorems 6.1–6.3):** Already establishes `UP = coUP => CLU#P_free = CLU#P = CLU#P_circular`, `CLU#P_free = CLU#P_circular => UP = coUP` using unbounded-range functions, and `CLU#P_free ∩ 0-1-F = CLU#P ∩ 0-1-F` (`Theorem 6.3`), explicitly leaving `0-1-2-F` open (`ll. 3063–3069`).
- **Hemaspaandra–Homan–Kosub–Wagner (`cs/0502058v2`) & Faliszewski–Hemaspaandra (`cs/0606009` / `10.1016/j.cosrev.2008.02.001`):** Define `CL#P` (`cs/0502058v2`) and survey NP ambiguity elimination (`cs/0606009`); neither proves the `UP = coUP` equivalence for `0-1-2`-valued functions or constructs the relativized separation/collapse.

---

## 3. Coverage Limits (What Was NOT Covered)

- Paywalled Elsevier *Information and Computation* **205**(8):1274–1293 (2007) PDF (`10.1016/j.ic.2007.02.001`) was not directly opened (primary text audited is `arXiv:cs/0509060v1`, sharing identical title and abstract).
- `gh search code` was not re-run due to shared GitHub code-search cooldown (`gh search repos` succeeded cleanly with `0` hits); unindexed full text of `10.1145/3695887.3695893` (Volk 2024) and paywalled proceedings were not downloaded.
