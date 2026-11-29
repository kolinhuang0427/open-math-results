# Gate 3 Novelty Receipt (`watch-2`)

- **Target:** `targets/buhrman-1999-pnp1-ph-in-pp/` (Harry Buhrman and Lance Fortnow, *"Two Queries"*, *Journal of Computer and System Sciences* 59(2):182–194, 1999, DOI `10.1006/jcss.1999.1647`, Section 6 Open Question 4: whether $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}^{\mathrm{NP}[2]} \implies \mathrm{PH} \subseteq \mathrm{PP}$, even in relativized worlds)
- **Checked at (UTC):** `2026-11-29T04:34:50Z`–`2026-11-29T04:36:15Z`
- **Status:** **PASS** (Gate 3 novelty clear; no prior or concurrent resolution found)

## Sources Searched & Exact Queries

1. **Local swarm snapshots (`watch/snapshots/**`, `1,742` files incl. `1337-solved-conjectures`, `openai/math`, `erdosproblems`, `isitsolved`, `discovered`, `arxiv`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "P^{NP[1]}" "P^{NP[2]}" "Two Queries" "PH \subseteq PP" "S_2^p \subseteq PP" "ZPP^{NP} \subseteq PP" "TR13-144" "Selvam" "Buhrman"`
   - Result: `4` lines across `4/1742` files (only catalytic computing `Buhrman et al. STOC 2014` references and `Grochow–Srivastava–Thakkar`); `0` settlements of BF99 §6 Open Question 4.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query --no-fail`) & `lefttosolve.com`:**
   - Queries: `"Buhrman"` (`counts={}`), `"TR13-144"` (`counts={}`), `"PH in PP"` (`2` unrelated braid/Bent-function reports), `"S_2^p"` (`6` open / `5` outclaim / `53` report — all unrelated combinatorics/Kourovka/Lie-theory), `"Two Queries"` (unrelated crypto/game-theory entries).
   - `https://lefttosolve.com/api/problems?q=Buhrman`: `total=0`.
3. **Live arXiv (`.venv/bin/python tools/arxiv_fetch.py query`):**
   - Query: `cat:cs.CC AND (all:"Buhrman" OR all:"Selvam" OR (all:"P^{NP[1]}" AND all:"PP") OR (all:"S_2^p" AND all:"PP"))`
   - Result: `10` unrelated results (including Chen–Hu–Ren `2511.14038v1`, Buhrman et al. `2510.18164v1`, `2510.01953v1`, Dinur–Meir `1002.1606v4`, Aaronson `cs/0504048v1`); `0` papers resolving $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}^{\mathrm{NP}[2]} \implies \mathrm{PH} \subseteq \mathrm{PP}$.
4. **Live GitHub (`gh search`):**
   - `gh search repos '"Buhrman" "PP"'`: `[]`.
   - `gh search code '"PH \subseteq PP" "P^{NP[1]}"'`: `[]`.
   - `gh search code '"Two Queries" "Buhrman" "Fortnow" "PP"'`: `[]`.
   - `gh search code '"TR13-144"'`: `[]`.
   - `gh search issues '"Two Queries" "Buhrman"'`: `[]`.
5. **Crossref, OpenCitations, DataCite, Zenodo, ECCC (`eccc.weizmann.ac.il`), & Web Search (`search_web`):**
   - Crossref: `10.1006/jcss.1999.1647` (`cited_by=15`), `10.1109/ccc.1998.694586` (`cited_by=4`), Selvam MFCS 2014 `10.1007/978-3-662-44465-8_51` (`cited_by=0`).
   - OpenCitations (`doi:10.1007/978-3-662-44465-8_51`): `0`.
   - DataCite (`"Two Queries" AND Buhrman`): `0`.
   - Zenodo (`"Buhrman" AND "PP" AND "PH"`): `0`.
   - Live `https://eccc.weizmann.ac.il/year/2026/`: `Selvam` absent, `Two Queries` absent.
   - `search_web` for `"Vyas Ram Selvam" "Two Queries Assumption" OR "TR13-144" "PP"` and `("S_2^p" OR "S2P" OR "ZPP^NP") ("subset PP" OR "in PP" OR "\subseteq PP") complexity zoo OR fortnow OR aaronson`: confirms `TR13-144` stops at $\mathrm{AM}=\mathrm{MA}$, $\mathrm{PH} \subset \mathrm{MA}/1$, and $\mathrm{P}_{||}^{\mathrm{NP}[1],\mathrm{MA}[1]}$, while Complexity Zoo / Fortnow confirm BF99 §6 Open Question 4 remains open.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Vyas Ram Selvam (`ECCC TR13-144`, 2013 / MFCS 2014 `10.1007/978-3-662-44465-8_51`):** Proves $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}_{||}^{\mathrm{NP}[2]} \implies \mathrm{AM} = \mathrm{MA}$ and $\mathrm{PH} \subset \mathrm{MA}/1 \cap \mathrm{coMA}/1$ (and $\mathrm{P}_{||}^{\mathrm{NP}[1], \mathrm{MA}[1]}$), without deriving $\mathrm{PH} \subseteq \mathrm{PP}$ or addressing BF99 §6 Open Question 4 (`0` Crossref/OpenCitations citations).
- **Fortnow–Pavan–Sengupta (`FPS08`, *JCSS* 2008), Cai (`2007`), & Chang–Purini (`CCC 2008`):** Establish $\mathrm{PH} = \mathrm{S}_2^p \subseteq \mathrm{ZPP}^{\mathrm{NP}} = \mathrm{ZPP}^{\mathrm{NP}[1]}_{1/2 - 1/\exp}$, falling short of the $> 1/2$ error bound required for $\mathrm{PP}$ containment.
- **Hirsch–Volkovich (`arXiv:2611.16096v1`):** Unconditional oblivious collapse $\mathrm{P}^{\mathrm{prS}_2^p} \subseteq \mathrm{P}^{\mathrm{prSBP}}$, unrelated to $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}^{\mathrm{NP}[2]}$ or $\mathrm{PP}$.

## What Was Not Covered

- Paywalled Elsevier JCSS (`10.1006/jcss.1999.1647`) and Springer MFCS 2014 (`10.1007/978-3-662-44465-8_51`) full-text PDFs were not downloaded directly (`ECCC TR13-144` and `BF99` local manuscript extracts were inspected instead).
- OpenAlex and Semantic Scholar APIs returned rate-limit `429` earlier in this session; Crossref, OpenCitations, DataCite, arXiv, ECCC, and web search covered the citation trail. Closed-access venues and private repositories are not covered.
