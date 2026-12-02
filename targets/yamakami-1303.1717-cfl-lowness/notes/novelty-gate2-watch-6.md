# Gate 2 Novelty Audit — `yamakami-1303.1717-cfl-lowness` (`watch-6`)

- **Target:** `targets/yamakami-1303.1717-cfl-lowness/`
- **Paper:** Tomoyuki Yamakami, *"Oracle Pushdown Automata, Nondeterministic Reducibilities, and the CFL Hierarchy over the Family of Context-Free Languages"*, `arXiv:1303.1717v2` (`WEB-posting-CFL-hierarchy-II-2015.tex`, §3.3 `L1118–1167`, §7 Open Problem 6 `L1970–1971`); *SOFSEM 2014*, LNCS **8327**:514–525 (`doi:10.1007/978-3-319-04298-5_45`).
- **Question & Result:** Open Problem 6 / Lemma `lowness-result`(1) (whether the inclusions $\mathrm{REG} \subseteq \mathrm{low}_T(\mathrm{CFL}) \cap \mathrm{low}_{btt}(\mathrm{CFL}) \subseteq \mathrm{low}_T(\mathrm{CFL}) \cup \mathrm{low}_{btt}(\mathrm{CFL}) \subseteq \mathrm{low}_m(\mathrm{CFL})$ are proper) — **DISPROVED / COLLAPSED TO $\mathrm{REG}$ (`-`)**: $\mathrm{REG} = \mathrm{low}_T(\mathrm{CFL}) \cap \mathrm{low}_{btt}(\mathrm{CFL}) = \mathrm{low}_T(\mathrm{CFL}) \cup \mathrm{low}_{btt}(\mathrm{CFL}) = \mathrm{low}_T(\mathrm{CFL}) = \mathrm{low}_{btt}(\mathrm{CFL}) = \mathrm{low}_m(\mathrm{CFL}) \subsetneq \mathrm{CFL}$, via mirrored-oracle languages $L_A := \{u \# u^R \mid u \in A\} \in \mathrm{CFL}_m^A$ and CNF `#`-partition / bounded-lag NFA proof that $L_A \in \mathrm{CFL} \iff A \in \mathrm{REG}$.
- **Auditor:** `watch-6`
- **Audit Date (UTC):** `2026-12-02`
- **Verdict:** **PASS (NOVEL / CLEAR)**

## 1. Independent Verification (`verify.py`)
- Executed `OMP_NUM_THREADS=1 .venv/bin/python -u targets/yamakami-1303.1717-cfl-lowness/verify.py` (`794` lines): Suites `0–3` all passed (`ALL VERIFICATION SUITES PASS`, `exit 0`); AST check confirmed `floats=[] divs=[] rands=[]`.

## 2. Local Catalog & Sweep Overlap Checks
- `tools/novelty_grep.py`: Queried `"1303.1717"`, `"low_T"`, `"low_btt"`, `"CFL-low"`, `"Yamakami"` across `2,373` indexed files — zero relevant settlements or target overlaps (existing Yamakami entries `1202.4883`, `cs/0407015`, `2611.20999`, and `tadaki-cs0310046-low-1cequallin` address distinct language classes/problems).
- `tools/isitsolved_watch.py query`: `"1303.1717"` and `"CFL"` returned `counts={}`; `"lowness"` yielded only unrelated conjectures/reports.
- Active/reported/candidate targets & `WATCHLIST.md`: No overlap.

## 3. Public Code, Zenodo, Citation & Literature Checks
- **GitHub Code Search (`gh search code`):** `'"1303.1717"'` returned `1` dataset benchmark index entry (`pty12345/ScholarQuest`); `'"low_T(CFL)" OR "low_btt(CFL)"'` returned `0` matches.
- **Zenodo:** `0` relevant hits (`"1303.1717" OR "Yamakami" "CFL" "low"` returned `25` unrelated records).
- **Crossref / OpenCitations / Semantic Scholar Citation Trail (`doi:10.1007/978-3-319-04298-5_45`, *SOFSEM 2014* LNCS 8327 & `ARXIV:1303.1717`):**
  - Crossref `cited_by=7`, OpenCitations `9` citing entries, Semantic Scholar `15` citers each on `ARXIV:1303.1717` and `DOI:10.1007/978-3-319-04298-5_45` (with citation contexts inspected across `conf/ictcs/Yamakami21`, `2102.10416`, `1907.02916`, `2111.05000`, `conf/tpnc/VillagraY14`, `conf/ifipTCS/Yamakami14`, `10.1016/j.tcs.2015.10.026`, `1508.05814`, `10.1007/978-3-030-13435-8_4`, `10.1007/978-3-030-40608-0_24`, `10.1007/978-3-319-62809-7_27`, `10.1007/978-3-030-19311-9_20`, etc.) — `0` resolve `low_m(CFL) = REG`, `low_T(CFL)`, `low_{btt}(CFL)`, or Lemma `lowness-result`(1).
- **Web Search & Disclosures:** `search_web` found no prior resolution of Open Problem 6 / Lemma `lowness-result`(1). Springer *SOFSEM 2014* LNCS **8327** (`doi:10.1007/978-3-319-04298-5_45`) VoR PDF is paywalled (`0` bypass attempts); audited against `arXiv:1303.1717v2` (`WEB-posting-CFL-hierarchy-II-2015.tex`) and `arXiv:1508.05814` (`TARGET.md`, `notes/lit-check.md`).
