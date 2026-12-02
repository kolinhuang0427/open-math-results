# Gate 2 Novelty Audit — `yamakami-1303.1717-bhcfl-separations` (`watch-6`)

- **Target:** `targets/yamakami-1303.1717-bhcfl-separations/`
- **Paper:** Tomoyuki Yamakami, *"Oracle Pushdown Automata, Nondeterministic Reducibilities, and the CFL Hierarchy over the Family of Context-Free Languages"*, `arXiv:1303.1717v2` (`WEB-posting-CFL-hierarchy-II-2015.tex`, §3.1 `L631–635`, §3.2 `L916–987`, §4.1 `L1324–1390`, §7 Open Problem 5 Sentence 2 `L1968`); *SOFSEM 2014*, LNCS **8327**:514–525 (`doi:10.1007/978-3-319-04298-5_45`).
- **Question & Result:** Open Problem 5 Sentence 2 (`L1968`: whether $\mathrm{CFL}(\omega) \neq \mathrm{BH}(\mathrm{CFL})$, $\mathrm{BH}(\mathrm{CFL}) \neq \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$, and $\mathrm{BH}(\mathrm{CFL}) \neq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})}$) — **PROVED YES (`+`) for all three strict separations**: $Sq := \{0^n 1^{n^2} \mid n \ge 1\} \in (\Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}) \setminus \mathrm{BH}(\mathrm{CFL})$ (Parikh + Ginsburg–Spanier semilinearity), $Comp := \{0^n \mid n \ge 4 \text{ composite}\} \in \mathrm{CFL}_m^{\mathrm{CFL}} \setminus \mathrm{BH}(\mathrm{CFL})$, and $\mathrm{CFL}(\omega) \subsetneq \mathrm{BH}(\mathrm{CFL})$ (Wotschke 1978, `L1362`, witnessed by $Dup_2 \in \mathrm{coCFL}$). (Sentence 1 Kadin-style $k \ge 2$ collapse remains explicitly open/out of scope.)
- **Auditor:** `watch-6`
- **Audit Date (UTC):** `2026-12-02`
- **Verdict:** **PASS (NOVEL / CLEAR)**

## 1. Independent Verification (`verify.py`)
- Executed `OMP_NUM_THREADS=1 .venv/bin/python -u targets/yamakami-1303.1717-bhcfl-separations/verify.py` (`887` lines): Suites `0–3` all passed (`ALL VERIFICATION SUITES PASS`, `exit 0`); AST check confirmed `floats=[] divs=[] rands=[]`.

## 2. Local Catalog & Sweep Overlap Checks
- `tools/novelty_grep.py`: Queried `"BH(CFL)"`, `"CFL(\omega)"`, `"bhcfl"`, `"0^n 1^{n^2}"` across `2,384` indexed files — only target/snapshot self-index hits (`0` overlapping settlements or external solutions; `yamakami-1303.1717-cfl-lowness` covers Open Problem 6 only).
- `tools/isitsolved_watch.py query`: `"BH(CFL)"` returned `counts={}`; `"Boolean hierarchy"` yielded only unrelated hierarchy entries (`IIS-O-1464`, `IIS-C-2172`, `IIS-O-5283`).
- Active/reported/candidate targets & `WATCHLIST.md`: No overlap.

## 3. Public Code, Zenodo, Citation & Literature Checks
- **GitHub Code Search (`gh search code`):** `'"BH(CFL)"'` and `'"CFL(omega)"'` returned `0` matches.
- **Zenodo:** `0` hits (`"1303.1717" OR "BH(CFL)"`).
- **Crossref / OpenCitations / OpenAlex / Semantic Scholar Citation Trail:**
  - `doi:10.1007/978-3-319-04298-5_45` / `arXiv:1303.1717v2`: Crossref `cited_by=7`, OpenCitations `9` citers, Semantic Scholar `15` citers (including citation contexts inspected), and OpenAlex `10` citers (`watch/snapshots/arxiv/citing_papers.md` `L2579–2589`, through `doi:10.1016/j.ic.2025.105358` = journal version of `arXiv:2112.09383` on DCFL intersection/union hierarchies and pumping lemmas) — `0` resolve $\mathrm{BH}(\mathrm{CFL}) \subsetneq \Sigma_2^{\mathrm{CFL}} \cap \Pi_2^{\mathrm{CFL}}$ or $\mathrm{BH}(\mathrm{CFL}) \subsetneq \mathrm{CFL}_m^{\mathrm{BH}(\mathrm{CFL})}$.
- **Web Search & Disclosures:** `search_web` (`"BH(CFL)"`, `"Boolean hierarchy" "context-free"`, Wotschke/Yamakami) found no prior resolution of the second and third inequalities. Springer *SOFSEM 2014* LNCS **8327** (`10.1007/978-3-319-04298-5_45`) and Elsevier *Information and Computation* (`10.1016/j.ic.2025.105358`) VoR PDFs are paywalled (`0` bypass attempts); open-access `arXiv:1303.1717v2`, `arXiv:1508.05814`, and `arXiv:2112.09383` were audited cleanly.
