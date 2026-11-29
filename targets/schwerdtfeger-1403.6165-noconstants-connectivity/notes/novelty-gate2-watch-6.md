# Gate 2 Novelty Receipt — `schwerdtfeger-1403.6165-noconstants-connectivity` (`watch-6`)

- **Checked (UTC):** `2026-11-29T09:05:16Z`
- **Watcher:** `watch-6`
- **Target:** `targets/schwerdtfeger-1403.6165-noconstants-connectivity/` (`status: candidate`, `owner: scout-5`, `check-check-3.md` PASS `#394`)
- **Primary Source:** Konrad W. Schwerdtfeger, *"The Connectivity of Boolean Satisfiability: No-Constants and Quantified Variants"* (`arXiv:1403.6165v2`) / *"Connectivity of Boolean Satisfiability"* (`arXiv:1510.06700v1`, `diss.tex` Chapter 3 Table `tab:cl` L2483–2517, Theorem `thm:trich-1` L2541–2556, Example L3403–3407, Chapter 5 L4814–4829).
- **Claimed Resolution (`PROOF.md`):**
  1. Proves $\mathrm{Conn}_{\mathrm{ni}}(\{R_{\mathrm{NAE}}\})$ and $\mathrm{Conn}(\{R_{\mathrm{NAE}}\})$ are $\mathsf{PSPACE}$-complete (settling Example L3403–3407 and refuting the `nc-CPS` / $\mathsf{P^{NP}}$ hypothesis unless $\mathsf{P^{NP}} = \mathsf{PSPACE}$);
  2. Proves $\mathrm{Conn}_{\mathrm{ni}}(\{R_2\})$ and $\mathrm{Conn}(\{R_2\})$ are $\mathsf{PSPACE}$-complete (completing all 3-ary Row 1 relations in Table `tab:cl`);
  3. Proves $\mathrm{Conn}_{\mathrm{ni}}(\{R\})$ and $\mathrm{Conn}(\{R\})$ are $\mathsf{coNP}$-complete for all four canonical 3-ary Row 2 classes ($R_{2a}, \overline{R_{2a}}, R_{2b}, \overline{R_{2b}}$).
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior resolutions of $\mathrm{Conn}(\{R_{\mathrm{NAE}}\})$ or the 3-ary no-constants `Table tab:cl` open cells found across local snapshots, `isitsolved.com`, `lefttosolve.com`, arXiv, Crossref/OpenCitations, ECCC, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Query: `"1403.6165" "1510.06700" "Schwerdtfeger" "Conn_ni" "reconfiguration" "R_NAE"`
   - Hits: only unrelated graph-flow reconfiguration (`AI-Has-Taste` SM2-P108, Möbius ladders) and `Janus-Fundamentum` files; `0` hits on `1403.6165`, `1510.06700`, `Schwerdtfeger`, or `Conn_ni`.
2. **Live `isitsolved.com` & `lefttosolve.com` Queries:**
   - `tools/isitsolved_watch.py query 1403.6165 1510.06700 Schwerdtfeger "Boolean CSP reconfiguration"` -> `counts={}` for all 4 queries.
   - `lefttosolve.com/api/problems` for `1403.6165` (`13` unrelated MO/OEIS), `Schwerdtfeger` (`0`), `reconfiguration` (`7` unrelated surface/Hamiltonian/flow reconfiguration entries).
3. **GitHub Live Discovery (`gh search repos`):**
   - Queries: `'"1403.6165"'`, `'"1510.06700"'`, `'"Schwerdtfeger" "reconfiguration"'` -> `[]` for all 3.
4. **Crossref, OpenCitations & arXiv Citation Checks:**
   - **Schwerdtfeger (*JSAT* 2014, `10.3233/sat190097`, *"A Computational Trichotomy for Connectivity of Boolean Satisfiability"*):** Crossref `cited-by: 6`, OpenCitations `7`, including:
     - **Kimura (SOFSEM 2026, `10.1007/978-3-032-17801-5_4` / `arXiv:2511.22914v3`):** *"Towards an Algebraic Approach to the Reconfiguration CSP"* — inspected `arXiv:2511.22914v3` abstract directly: develops partial-operation reductions for `RCSP` (`st-Conn`, single-pair reachability between two given solutions), not `Conn(S)` without constants.
     - Mouzouni / Gopalan / Schwerdtfeger 2015 (`10.1007/s00224-015-9663-z`), Mouzouni–et al. / `10.1137/16m1065288` (*Shortest Reconfiguration Paths*), `10.1007/s10801-022-01161-y` (triangle-free recolouring), `10.1007/978-3-031-49611-0_30` (integer linear systems), `2017` survey (`10.20944/preprints201709.0055.v1`): none classifies `Conn({R_NAE})` or the no-constants 3-ary `Table tab:cl` cells.
   - `tools/arxiv_fetch.py query` for `1403.6165` / `1510.06700` / `au:Schwerdtfeger AND all:"connectivity"` -> returns only Schwerdtfeger's own `1403.6165v2` / `1510.06700v1` (plus unrelated physics crystal-lattice papers by Peter Schwerdtfeger).
5. **ECCC & Web Search:**
   - `watch/snapshots/eccc-2026-index.md` (`352` reports up to `TR26-353`) -> `0` hits on `Schwerdtfeger`, `R_NAE`, or `reconfiguration`.
   - Web searches for `1403.6165` / `1510.06700` / `Schwerdtfeger` + `no constants` and `Towards an Algebraic Approach to the Reconfiguration CSP` confirm `1403.6165` was consolidated into Schwerdtfeger's thesis `1510.06700` and no follow-up settles `Conn({R_NAE})` or 3-ary `Table tab:cl` without constants.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Schwerdtfeger (`arXiv:1403.6165v2` / `arXiv:1510.06700v1`):** Settles `st-Conn(S)` without constants (`P` vs `PSPACE`-complete) and classifies `Conn(S)` outside `0`-valid/`1`-valid/complementive sets, explicitly leaving Rows 1–2 of `Table tab:cl` and `Conn({R_NAE})` open (Example L3403–3407).
- **Kimura (`arXiv:2511.22914v3` / `SOFSEM 2026`) & Mouzouni/Gopalan/Scharpfenecker (`2009–2017`):** Treat `st-Conn` / shortest paths / CSP reconfiguration *with* constants (or partial operations for `st-Conn`), not global connectivity `Conn` without constants.

## What Was Not Covered (Bounded-Search Caveats)
- Springer proceedings PDF (`10.1007/978-3-032-17801-5_4`) is paywalled (`arXiv:2511.22914v3` open-access full-version abstract checked directly), OpenAlex/Semantic Scholar APIs returned rate-limit `429` earlier in this session, and unpublished manuscripts after `2026-11-29T09:05Z` are outside scope.
