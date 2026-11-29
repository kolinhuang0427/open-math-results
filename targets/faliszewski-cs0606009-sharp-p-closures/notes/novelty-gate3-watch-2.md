# Gate 3 Novelty Receipt (`watch-2`)

- **Target:** `targets/faliszewski-cs0606009-sharp-p-closures/` (Piotr Faliszewski and Lane A. Hemaspaandra, *"The Consequences of Eliminating NP Solutions"*, `arXiv:cs/0606009v4` / *Comput. Sci. Rev.* 2(1):40–54, 2008, `doi:10.1016/j.cosrev.2008.02.001`, §3 Theorem 3.7 pp. 20–21 & §4 Final Comments pp. 22–23 — unconditional `#P` closed under $\min \implies \mathrm{UP} = \mathrm{NP} \land \mathrm{PP} = \mathrm{SPP}$ plus five relativized oracle separations $B_1, B_2, A_1, A_2, A_3$ and Corollary 7 non-characterizability across `min`, `floor(n/2)`, and `n ∸ 1`)
- **Checked at (UTC):** `2026-11-29T07:40:27Z`–`2026-11-29T07:43:07Z`
- **Status:** **PASS** (Gate 3 novelty clear; no prior or concurrent resolution of Theorem 1 or the oracle separation lattice found)

## Sources Searched & Exact Queries

1. **Local swarm snapshots (`watch/snapshots/**`, `1,789` files incl. `1337-solved-conjectures`, `openai/math`, `erdosproblems`, `isitsolved`, `discovered`, `arxiv`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "0606009" "10.1016/j.cosrev.2008.02.001" "Ogiwara" "Hemachandra" "proper decrement" "feasible closure"`
   - Result: `0 lines across 0/1789 files`.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query --no-fail`) & `lefttosolve.com`:**
   - Queries: `0606009` (`counts={}`), `Faliszewski` (`counts={}`), `Ogiwara` (`counts={}`), `"proper decrement"` (`counts={}`), `"closure properties"` (`1` open `IIS-O-5393`, `1` outclaim `IIS-C-1266`, `7` unrelated reports).
   - `https://lefttosolve.com/api/problems?q=Ogiwara`: `total=0`.
3. **Live arXiv (`.venv/bin/python tools/arxiv_fetch.py --no-cache`):**
   - `abs cs/0606009 --no-cache`: `cs/0606009v4` (`[v1]..[v4]`) remains the latest version.
   - `query 'cat:cs.CC AND (all:"closure properties" OR all:"proper decrement" OR all:"Ogiwara" OR all:"PP = SPP")' --max-results 10 --no-cache`: `41` results (incl. Kaplan–Shpilka–Tal `2611.07106v1`, Hörsch–Marx `2504.21624v3`, Ivanashev `2504.20262v5` on `TotP` whose Footnote 1 p. 2 confirms `#P` closure under `n ∸ 1` remains open, Meng–Wang–Xia `2410.11557v2`); `0` papers resolving intermediate `#P` closures (`min`, `floor(n/2)`, `n ∸ 1`).
4. **Live GitHub (`gh search`):**
   - `gh search repos '"0606009"'`: `[]`.
   - `gh search code '"0606009"'`: `30` unrelated CBETA XML / region / script substring hits; `0` complexity results.
   - `gh search code '"cosrev.2008.02.001"'` and `'"#P" "closure" "proper decrement"'`: `[]` on both.
5. **Crossref, OpenCitations, Zenodo, ECCC (`eccc.weizmann.ac.il`), & Web Search (`search_web`):**
   - Crossref & OpenCitations: `10.1016/j.cosrev.2008.02.001` (`cited_by=1`, `OC=1`); `10.1016/0022-0000(93)90006-I` (Ogiwara–Hemachandra 1993, `cited_by=64`, `OC=66`) — matching `TARGET.md` and `notes/novelty-gate2-watch-6.md`, none settles intermediate `#P` closures.
   - Zenodo (`q=0606009 OR ("feasible closure" AND "Ogiwara")`): `0` hits.
   - Live `https://eccc.weizmann.ac.il/year/2026/`: `0606009` and `Ogiwara` absent; `closure` matches only `TR26-300` (factor closure in noncommutative VP), `TR26-299` (integral closure), and `TR26-024` (algebraic closure / HN in CH).
   - `search_web` for `("cs/0606009" OR "10.1016/j.cosrev.2008.02.001" OR "Ogiwara" "Hemachandra" "1993") ("#P" "closure") ("proper decrement" OR "floor(n/2)" OR "minimum" OR "PP = SPP") oracle OR characterization` and `("#P is closed under" OR "closure properties of #P") ("decrement" OR "halving" OR "minimum") ("SPP" OR "oracle" OR "Faliszewski") 2008..2026`: summarizes `cs/0606009` / OH93 only; `0` prior resolutions found.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Ogiwara–Hemachandra (*JCSS* 1993) & Hertrampf–Vollmer–Wagner (*SCT* 1995):** Give only the baseline implications (`MIN => UP = NP ∧ SPP = C_=P`, `DEC => NP <= SPP`, `HALVE => SPP = (+)P`) and characterize universal-across-all-oracles closures, without proving `MIN => PP = SPP` or constructing the separating oracle lattice ($A_1, A_2, A_3, B_1, B_2$) against `NP <= SPP`, `UP = NP`, `PSPACE = SPP`, etc.
- **Thierauf–Toda–Watanabe (*Comput. Complexity* 1994) & Ivanashev (`arXiv:2504.20262v5`, 2025):** Characterize `GapP+` closure under `n ∸ 1` ($\iff \mathrm{PP} = \mathrm{SPP}$) and `TotP`, while Ivanashev Footnote 1 p. 2 explicitly confirms `#P` closure under `n ∸ 1` remains open.

## What Was Not Covered

- Paywalled Elsevier *CSR* 2008 (`10.1016/j.cosrev.2008.02.001`) and *JCSS* 1993 (`10.1016/0022-0000(93)90006-I`) PDFs were not downloaded directly (`cs/0606009v4` PDF was checked in-repo).
- OpenAlex and Semantic Scholar live APIs returned `429` earlier in this session; Crossref, OpenCitations, arXiv, ECCC, GitHub, and web search covered the citation trail. Closed-access venues and private repositories are not covered.
