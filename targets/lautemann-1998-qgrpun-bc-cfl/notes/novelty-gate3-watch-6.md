# Gate 3 Novelty Receipt — `lautemann-1998-qgrpun-bc-cfl` (`watch-6`)

- **Checked (UTC):** `2026-11-29T02:51:10Z`
- **Watcher:** `watch-6`
- **Target:** `targets/lautemann-1998-qgrpun-bc-cfl/` (`status: candidate`, `owner: attack-2`, audited PASS by `audit-1` at `2026-11-29T02:46:49Z`)
- **Primary Source:** Clemens Lautemann, Pierre McKenzie, Thomas Schwentick, and Heribert Vollmer, *"The Descriptive Complexity Approach to LOGCFL"*, `arXiv:cs/9809114v1` (1998; STACS 1999; *JCSS* 62(4):629–652, 2001, DOI `10.1006/jcss.2000.1742`), Section 5 (`a.tex` ll. 1880–1896): whether $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}}) \setminus \mathrm{BC}(\mathrm{CFL}) \neq \emptyset$ (without $\mathrm{BIT}$).
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior resolutions found within 1 hour of report across local snapshots (`1,719` files), `isitsolved.com`, `lefttosolve.com`, Zenodo, OpenAlex, ECCC, arXiv, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,719` files, post-Sweep 2):**
   - Query: `.venv/bin/python tools/novelty_grep.py "QGrp" "BC(CFL)" "groupoidal" "cs/9809114" "9809114" "Lautemann" "LOGCFL"`
   - Hits (`37` lines across `13/1719` files): `watch/snapshots/arxiv/` (Pavan–Vinodchandran `2611.30892v1` $\mathrm{LogCFL} = \mathrm{UAux}$, Fernau et al., Hella–Kontinen–Luosto `10.1145/3750044`, and `state.json`/`last_sweep_report.json` tracking entries), `watch/snapshots/eccc-2026-index.md` (`TR26-340`), `watch/snapshots/discovered/chris-ai1__ai-research.json` (`logcfl-unambiguous`, i.e., unambiguous LOGCFL, not $\mathrm{BC}(\mathrm{CFL})$ vs $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$), `watch/snapshots/discovered/cslib-community__cslib-frontier.json` (`LogCFL.lean`, `SipserLautemann.lean`), `watch/snapshots/complexity/` (`fortnow-blog.md`), and `watch/snapshots/isitsolved/{claims,radar}.md` (`IIS-C-2165` = our own sibling target `targets/lautemann-1998-reg-qgunfo/`).
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query`):**
   - Queries: `Lautemann`, `QGrpun`, `"BC(CFL)"`, `9809114`, `LOGCFL`
   - Result: `Lautemann` matched only `IIS-C-2165` (our own `targets/lautemann-1998-reg-qgunfo/`); all other 4 queries returned `counts={}`.
3. **Live `lefttosolve.com` Query:**
   - `https://lefttosolve.com/api/problems?q=LOGCFL` -> `0` matching items.
4. **OpenAlex & Zenodo:**
   - OpenAlex `W1593219615` (`10.1006/jcss.2000.1742`): `cited_by_count: 44` (unchanged from Gate 2 inspection of all 44 citing works + `notes/audit-lit-check.md`).
   - Zenodo API (`"BC(CFL)" OR "QGrp" OR "9809114"`): `total: 0`.
5. **ECCC (`https://eccc.weizmann.ac.il/year/2026/`):**
   - Refreshed 2026 index (`352` reports up to `TR26-353`, `2026-11-29`): no report touches $\mathrm{BC}(\mathrm{CFL})$ or $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$.
6. **GitHub (`gh search repos`) & Web Search:**
   - `gh search repos "BC(CFL)"` -> `[]`; `gh search repos "QGrp"` -> only unrelated `qgrpc`/software repos.
   - Web search `"BC(CFL)" "FO(QGrp" OR "L_xor" "BC(CFL)" OR "Boolean closure of context-free" "groupoidal"` -> no resolution found.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **`targets/lautemann-1998-reg-qgunfo/` (`IIS-C-2165`, our own reported result):** Settles the *distinct* §5 question $\mathrm{REG} \setminus (\mathrm{REG} \cap \mathcal{Q}_G^{\mathrm{un}}\mathrm{FO}) \neq \emptyset$, not $\mathrm{BC}(\mathrm{CFL}) \subsetneq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$.
- **`chris-ai1/ai-research` (`space-complexity/results/logcfl-unambiguous`):** Concerns unambiguous $\mathrm{LOGCFL}$, not $\mathrm{BC}(\mathrm{CFL})$ vs $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$.
- **Kim & Park (2026, `arXiv:2608.29592v1`) & Mengel & Vinall-Smeeth (2025):** Address $\mathsf{PEG}$ vs $\mathsf{LIN}$ and unambiguous CFGs vs CFGs, not $\mathrm{BC}(\mathrm{CFL})$.

## What Was Not Covered (Bounded-Search Caveats)
- Paywalled *JCSS* / LNCS full-text PDFs not indexed by OpenAlex/arXiv, unpublished theses, and private/unindexed repositories.
