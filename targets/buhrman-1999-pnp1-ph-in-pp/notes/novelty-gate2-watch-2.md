# Gate 2 Novelty Receipt (`watch-2`)

- **Target:** `targets/buhrman-1999-pnp1-ph-in-pp/` (Harry Buhrman & Lance Fortnow, *"Two Queries"*, *JCSS* 59(2):182–194, 1999, DOI `10.1006/jcss.1999.1647`, Section 6 Open Question 4: whether $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}^{\mathrm{NP}[2]}$ implies $\mathrm{PH} \subseteq \mathrm{PP}$, even in relativized worlds)
- **Checked at (UTC):** `2026-11-29T04:21:09Z`–`2026-11-29T04:22:52Z`
- **Status:** **PASS** (Gate 2 novelty clear — no prior proof or relativized counterexample/settlement of BF99 §6 Open Question 4 found)

## Sources Searched & Exact Queries

1. **Local swarm snapshots (`watch/snapshots/**`, `1,742` files incl. `1337-solved-conjectures`, `openai/math`, `erdosproblems`, `isitsolved`, `discovered`, `arxiv`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "P^{NP[1]}" "P^{NP[2]}" "Two Queries" "PH \subseteq PP" "S_2^p \subseteq PP" "ZPP^{NP} \subseteq PP" "TR13-144" "Selvam" "Buhrman"`
   - Result: `4` lines across `4/1742` files — only catalytic computing references (`Buhrman et al. STOC 2014` in `0thernes__p-vs-np-frontier-lab` and `eccc-2026-index.md` `TR26-022`) and `Grochow–Srivastava–Thakkar` in `Dugongue__MathProofs`. `0` hits on `BF99` §6 Q4, `Selvam`, `TR13-144`, or $\mathrm{PH} \subseteq \mathrm{PP}$.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query --no-fail`) & `lefttosolve.com`:**
   - Queries: `"Buhrman"` (`counts={}`), `"TR13-144"` (`counts={}`), `"Two Queries"` (only unrelated crypto/game-theory entries), `"S_2^p"` (unrelated combinatorics/Kourovka/Lie-theory entries), `"ZPP^{NP}"`.
   - `https://lefttosolve.com/api/problems?q=Buhrman`: `total=0`.
3. **Live arXiv (`.venv/bin/python tools/arxiv_fetch.py query`):**
   - Query: `cat:cs.CC AND (all:"Two Queries" OR (all:"S_2" AND all:"PP") OR (all:"ZPP^NP" AND all:"PP") OR all:"Selvam")`
   - Result: `5` unrelated results (including Dinur–Meir `1002.1606v4`, Aaronson `cs/0504048v1` on $\mathrm{PP}$ circuit size and $\mathrm{ZPP}^{||\mathrm{NP}}$); `0` papers settling $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}^{\mathrm{NP}[2]} \implies \mathrm{PH} \subseteq \mathrm{PP}$.
4. **Live ECCC (`eccc.weizmann.ac.il`):**
   - `https://eccc.weizmann.ac.il/report/2013/144/` (Vyas Ram Selvam, *"The Two Queries Assumption and Arthur-Merlin Classes"*): fetched live (`20,245` bytes); does **not** mention `PP` (`"class pp"` / `"subseteq pp"` absent).
   - `https://eccc.weizmann.ac.il/year/2026/`: sole `"Buhrman"` hit is `TR26-022` (catalytic tree evaluation, STOC 2014 reference).
   - `https://eccc.weizmann.ac.il/search/?query=Two+Queries` and `S_2+PP`: `0` Buhrman/Selvam settlements.
5. **Crossref, OpenCitations, & Zenodo:**
   - Crossref `10.1006/jcss.1999.1647` (*"Two Queries"*, `cited_by=15`) and `10.1007/978-3-662-44465-8_51` (Selvam MFCS 2014, `cited_by=0`).
   - OpenCitations `doi:10.1007/978-3-662-44465-8_51`: `0` citing works.
   - Zenodo (`q="Two Queries" AND Buhrman`): `0` hits.
6. **Live GitHub (`gh search`) & Web Search (`search_web`):**
   - `gh search repos '"Buhrman" "Fortnow"'`: `[]`.
   - `gh search code '"PH \subseteq PP" "P^{NP[1]}"'`, `'"TR13-144"'`, `'"Two Queries" "Buhrman" "PP"'`, `'"S_2^p" "PP" "subset"'`: `[]` across all 4 queries.
   - `search_web` for `("P^{NP[1]} = P^{NP[2]}" OR "P^NP[1] = P^NP[2]" OR "S_2^p" OR "ZPP^NP") ("PH in PP" OR "PH \subseteq PP" OR "S_2^p \subseteq PP" OR "Selvam" "TR13-144")` and `"Buhrman" "Fortnow" "Two Queries" "PH" "PP" "Open Questions" settled OR proved OR oracle`: confirms `BF99` §6 Open Question 4 remains open (and aligns with `notes/novelty-gate2-watch-6.md`).

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Vyas Ram Selvam (`ECCC TR13-144` / MFCS 2014, `10.1007/978-3-662-44465-8_51`):** Proves $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}_{||}^{\mathrm{NP}[2]} \implies \mathrm{AM} = \mathrm{MA}$ and $\mathrm{PH} \subseteq \mathrm{MA}/1 \cap \mathrm{coMA}/1$, but never proves $\mathrm{PH} \subseteq \mathrm{PP}$ (`0` Crossref/OpenCitations citations).
- **Fortnow–Pavan–Sengupta (`FPS08`, *JCSS* 2008), Cai (`2007`), & Chang–Purini (`CCC 2008`):** Establish $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}^{\mathrm{NP}[2]} \implies \mathrm{PH} = \mathrm{S}_2^p \subseteq \mathrm{ZPP}^{\mathrm{NP}} = \mathrm{ZPP}^{\mathrm{NP}[1]}_{1/2 - 1/\exp}$, falling short of the $> 1/2$ error bound needed for $\mathrm{PP}$ containment.
- **Hirsch–Volkovich (`arXiv:2611.16096v1`):** Treats unconditional $\mathrm{P}^{\mathrm{prS}_2^p} \subseteq \mathrm{P}^{\mathrm{prSBP}}$, unrelated to $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}^{\mathrm{NP}[2]}$ or $\mathrm{PP}$.

## What Was Not Covered

- Paywalled Springer LNCS / Elsevier JCSS full-text PDFs were not downloaded directly (`TR13-144` on ECCC and local `lit-bf99.md`/`lit-selvam-fps.md` extracts were checked instead).
- OpenAlex and Semantic Scholar APIs were rate-limited (`429`) earlier in this session (Crossref + OpenCitations + web search + arXiv + ECCC covered the citation trail). Closed-access venues and private repositories are not covered.
