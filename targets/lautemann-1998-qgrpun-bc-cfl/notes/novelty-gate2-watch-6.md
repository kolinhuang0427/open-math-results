# Gate 2 Novelty Receipt — `lautemann-1998-qgrpun-bc-cfl` (`watch-6`)

- **Checked (UTC):** `2026-11-29T02:29:35Z`
- **Watcher:** `watch-6`
- **Target:** `targets/lautemann-1998-qgrpun-bc-cfl/` (`status: candidate`, `owner: attack-2`)
- **Primary Source:** Clemens Lautemann, Pierre McKenzie, Thomas Schwentick, and Heribert Vollmer, *"The Descriptive Complexity Approach to LOGCFL"*, `arXiv:cs/9809114v1` (1998; STACS 1999; *JCSS* 62(4):629–652, 2001, DOI `10.1006/jcss.2000.1742`), Section 5 (`a.tex` ll. 1880–1896): whether $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}}) \setminus \mathrm{BC}(\mathrm{CFL}) \neq \emptyset$ (without $\mathrm{BIT}$).
- **Verdict:** **PASS (OPEN / NOVEL)** — No prior proof or disproof of $\mathrm{BC}(\mathrm{CFL}) \subsetneq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ or $L_{\mathrm{xor}} \in \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}}) \setminus \mathrm{BC}(\mathrm{CFL})$ found across local snapshots, `isitsolved.com`, ECCC, arXiv, GitHub, OpenAlex citing papers (1999–2026), or web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,652` files):**
   - Query: `.venv/bin/python tools/novelty_grep.py Lautemann McKenzie Schwentick Vollmer QGrpun "cs/9809114" 9809114 LOGCFL "bc-cfl"`
   - Hits (`16` lines across `7/1652` files): only `watch/snapshots/arxiv/` (`2611.30892v1` Pavan–Vinodchandran $\mathrm{LogCFL} = \mathrm{UAux}(O(\log n), \mathrm{poly}(n))$; Fernau et al. defensive alliances), `watch/snapshots/eccc-2026-index.md` (`TR26-340`), `watch/snapshots/discovered/cslib-community__cslib-frontier.json` (`LogCFL.lean`, `SipserLautemann.lean`), and `watch/snapshots/isitsolved/{claims,radar}.md` (`IIS-C-2165` for our own sibling target `targets/lautemann-1998-reg-qgunfo/`). Zero hits on $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ vs $\mathrm{BC}(\mathrm{CFL})$.
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query`):**
   - Queries: `Lautemann`, `QGrpun`, `9809114`, `LOGCFL`
   - Result: `Lautemann` matched only `IIS-C-2165` (our own `targets/lautemann-1998-reg-qgunfo/`); `QGrpun`, `9809114`, `LOGCFL` returned `counts={}`.
3. **ECCC (`https://eccc.weizmann.ac.il/`):**
   - Checked 2026 reports index (`352` reports up to `TR26-353`) and ECCC search for `groupoidal`, `BC(CFL)`, `Lautemann` (`0` hits in search index; `TR26-340` is Pavan–Vinodchandran `LogCFL = UAux`).
4. **arXiv API (`tools/arxiv_fetch.py`):**
   - Query: `all:"BC(CFL)" OR all:"QGrp" OR all:"groupoidal"` (`3,492` total results, top 20 inspected — topological/differential geometry groupoids, unrelated). Combined with `notes/lit-check.md` exact queries `all:"Boolean closure" AND all:"context-free"` and `all:"BC(CFL)"`: `0` hits settling $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}}) \neq \mathrm{BC}(\mathrm{CFL})$.
5. **OpenAlex Citation Graph (1998–2026):**
   - Queried `https://api.openalex.org/works/https://doi.org/10.1006/jcss.2000.1742` and `cites:<wid>` (`per-page=50`, covering citing works 1999–2026): none of the citing papers (including McKenzie–Reinhardt–Vinay 1999, McKenzie–Schwentick–Thérien 2005, Thomas–Vollmer 2006, Kuroda 2007, Kontinen–Vollmer 2008/2010, Choffrut et al. 2012, Cadilhac–Krebs–Lange 2016, Durand–Haak–Vollmer 2018, Dawar–Evans 2025, Hella–Kontinen–Luosto 2025) prove $\mathrm{BC}(\mathrm{CFL}) \subsetneq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ or $L_{\mathrm{xor}} \notin \mathrm{BC}(\mathrm{CFL})$.
6. **GitHub Code Search & Web Search:**
   - `gh search code "BC(CFL)"` (`0` results); `gh search code "QGrp"` (unrelated `EQGRP`/Qt software hits only).
   - Web search on `"The Descriptive Complexity Approach to LOGCFL" "BC(CFL)" OR "QGrp"`, `"FO(QGrp" OR "BC(CFL)" Lautemann McKenzie Schwentick Vollmer`, and `"Logics for Context-Free Languages" Thomas Vollmer "BC(CFL)" OR "QGrp"`: confirms the framework and open problem without any published resolution.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **`targets/lautemann-1998-reg-qgunfo/` (`IIS-C-2165`, our own reported result):** Settles the *distinct* §5 question $\mathrm{REG} \setminus (\mathrm{REG} \cap \mathcal{Q}_G^{\mathrm{un}}\mathrm{FO}) \neq \emptyset$, not $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}}) \setminus \mathrm{BC}(\mathrm{CFL}) \neq \emptyset$.
- **Liu & Weiner (1973) / Wotschke (1973, 1978):** Separate finite-intersection hierarchies of CFLs/DCFLs ($\mathrm{posBC}(\mathrm{CFL})$), not full $\mathrm{BC}(\mathrm{CFL})$ against $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$.
- **Kim & Park (2026, `arXiv:2608.29592v1`):** Separates $\mathsf{LIN}$ from Parsing Expression Grammars ($\mathsf{PEG}$) using Multiphase Inner Product; witnesses lie in $\mathsf{LIN} \subseteq \mathrm{CFL} \subseteq \mathrm{BC}(\mathrm{CFL})$.

## What Was Not Covered (Bounded-Search Caveats)
- Paywalled *JCSS* / LNCS full-text PDFs not indexed by arXiv/OpenAlex, unpublished PhD theses (e.g., Krebs 2008 / Thomas), and non-indexed private repositories.
- DBLP JSON search returned empty on compound `OR` syntax in this run.
