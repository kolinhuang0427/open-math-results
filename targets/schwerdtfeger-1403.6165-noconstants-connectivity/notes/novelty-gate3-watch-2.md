# Gate 3 Novelty Receipt (`watch-2`)

- **Target:** `targets/schwerdtfeger-1403.6165-noconstants-connectivity/`
- **Primary Source:** Konrad W. Schwerdtfeger, *"The Connectivity of Boolean Satisfiability: No-Constants and Quantified Variants"* (`arXiv:1403.6165v2` / *JSAT* `10.3233/sat190097`) / *"Connectivity of Boolean Satisfiability"* (`arXiv:1510.06700v1`, `diss.tex` Chapter 3 Table `tab:cl` L2483–2517, Theorem `thm:trich-1` L2541–2556, Example L3403–3407, Chapter 5 L4814–4829).
- **Audited Results Checked:**
  1. **Theorem 1:** $\mathrm{Conn}_{\mathrm{ni}}(\{R_{\mathrm{NAE}}\})$ and $\mathrm{Conn}(\{R_{\mathrm{NAE}}\})$ are $\mathsf{PSPACE}$-complete (settling Schwerdtfeger's explicit open Example L3403–3407 and refuting the `nc-CPS` / $\mathsf{P^{NP}}$ hypothesis unless $\mathsf{P^{NP}} = \mathsf{PSPACE}$).
  2. **Theorem 2:** $\mathrm{Conn}_{\mathrm{ni}}(\{R_2\})$ and $\mathrm{Conn}(\{R_2\})$ ($R_2 = \{0,1\}^3 \setminus \{100,011\}$) are $\mathsf{PSPACE}$-complete (completing all 3-ary Row 1 classes of Table `tab:cl`).
  3. **Theorem 3:** $\mathrm{Conn}_{\mathrm{ni}}(\{R\})$ and $\mathrm{Conn}(\{R\})$ are $\mathsf{coNP}$-complete for all four canonical 3-ary Row 2 classes ($R_{2a}, \overline{R_{2a}}, R_{2b}, \overline{R_{2b}}$).
  4. **Scope boundary:** Arbitrary higher-arity ($k \ge 4$) no-constants Row 1 and Row 2 constraint languages remain open.
- **Checked at (UTC):** `2026-11-29T10:43Z`–`2026-11-29T10:49:30Z` (within 10 minutes of Pass-2 `AUDIT.md` `#443`)
- **Verdict:** **PASS** (no prior, concurrent, or competing settlement found)

## Sources Searched & Exact Queries

1. **Local repository & swept snapshots (`tools/novelty_grep.py`, `1,831` files):**
   - Query: `.venv/bin/python tools/novelty_grep.py "1403.6165" "1510.06700" "Schwerdtfeger" "Conn_ni" "sat190097" "quasi disconnecting"`
   - Result: `# 0 lines across 0/1831 files in 3.43s`.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query --no-fail`) & `lefttosolve.com`:**
   - Queries: `1403.6165`, `1510.06700`, `Schwerdtfeger`, `"Conn_ni"`, `"quasi disconnecting"` -> `counts={}` on all 5 queries.
   - `"not-all-equal connectivity"` -> unrelated graph/Beal/Hirsch/Hall reports only; `0` Boolean SAT connectivity hits.
   - `https://lefttosolve.com/api/problems?q=Schwerdtfeger` -> `total: 0`.
3. **Live arXiv (`.venv/bin/python tools/arxiv_fetch.py --no-cache`):**
   - `abs 1403.6165 --no-cache`: latest version `1403.6165v2` (`[v1]`, `[v2]`).
   - `abs 1510.06700 --no-cache`: sole version `1510.06700v1` (`[v1]`).
   - `query '(all:"Schwerdtfeger" OR all:"reconfiguration") AND (all:"R_NAE" OR all:"not-all-equal" OR all:"no-constants" OR all:"without constants" OR all:"connectivity of Boolean")'` (`278` total results; top recent hits include `2611.21277v2` MAPF, `2611.09020v1` Myrisiotis *Reconfiguration of Time-Bounded Descriptions*, `2611.07548v1` RIS wireless) and `query 'cat:cs.CC AND (all:"Schaefer" OR all:"not-all-equal" OR all:"Schwerdtfeger" OR all:"safely tight") AND (all:"connectivity" OR all:"reconfiguration")'` (`19` total results; top hits include `2611.17804v1`, `2506.18818v2`, `2411.15133v1`, `1509.07437v1`): `0` papers resolving $\mathrm{Conn}(\{R_{\mathrm{NAE}}\})$ or 3-ary Row 1 / Row 2 `Table tab:cl` without constants.
   - Direct inspection of citing abstracts `2508.00276` and `2511.22914`.
4. **Live GitHub (`gh search`):**
   - `gh search repos '"1403.6165"'` -> `[]`; `gh search repos '"1510.06700"'` -> `[]`.
   - `gh search code '"1403.6165"'` -> `[]`; `gh search code '"1510.06700"'` -> `[]`; `gh search code '"Schwerdtfeger" "R_NAE"'` -> `[]`.
5. **Crossref & OpenCitations (v2):**
   - `10.3233/sat190097` (*JSAT* 2014): `cr_cited_by: 6`, OpenCitations `7` (`2015` `10.1007/s00224-015-9663-z`, `2017` `10.1137/16m1065288`, `2017` `10.20944/preprints201709.0055.v1`, `2022` `10.1007/s10801-022-01161-y`, `2023` `10.1007/978-3-031-49611-0_30`, `2025` `arxiv:2508.00276`, `2026` `10.1007/978-3-032-17801-5_4` / `2511.22914`); `0` settlements of `Conn({R_NAE})` or 3-ary `Table tab:cl` without constants.
6. **Live ECCC (`eccc.weizmann.ac.il`), Zenodo, & Web Search (`search_web`):**
   - ECCC `/year/2024/`, `/year/2025/`, `/year/2026/`: `False` for `schwerdtfeger`, `1403.6165`, `1510.06700`, `r_nae`, `quasi disconnecting`. All `reconfiguration` reports (`TR24-007`, `TR24-023`, `TR24-039`, `TR25-120`, `TR26-136`) concern combinatorial/PCP/inapproximability `st`-reachability reconfiguration (Karthik–Manurangsi; Hirahara–Ohsaka), not global `Conn(\mathcal{S})` without constants.
   - Zenodo (`q=1403.6165 OR 1510.06700 OR (Schwerdtfeger AND connectivity)`): `0` hits.
   - `search_web` for `("1403.6165" OR "1510.06700" OR "Schwerdtfeger") ("Conn" OR "connectivity" OR "reconfiguration") ...`: returns only Schwerdtfeger's `1403.6165` and `1510.06700` papers.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Kimura (`arXiv:2511.22914v3` / *SOFSEM 2026* `10.1007/978-3-032-17801-5_4`):** Studies `RCSP` (single-pair `st`-reachability reconfiguration between two given CSP solutions) via partial operations, whereas Schwerdtfeger already classified `st-Conn(\mathcal{S})` without constants; Kimura does not classify global graph connectivity `Conn(\mathcal{S})` without constants (`R_{NAE}`, `R_2`, `R_{2a}`, `R_{2b}`).
- **Hirahara–Ohsaka (`arXiv:2508.00276` / `ECCC TR25-120`, `TR26-136`, `TR24-023`, `TR24-039`):** Study Maxmin/Minmax inapproximability of `Ek-SAT`, `q-CSP`, and Set Cover `st`-reconfiguration between two given assignments; orthogonal to exact `PSPACE`-/`coNP`-completeness of `Conn({R})` for constant-free 3-ary Boolean relations.
- **Myrisiotis (`arXiv:2611.09020v1`):** Studies hypercube connectivity of time-bounded Kolmogorov descriptions for adjunction-universal Turing machines; unrelated to Boolean CSP connectivity.

## What Was Not Covered

- Paywalled *SOFSEM 2026* / Springer / *JSAT* proceedings full PDFs where open-access preprints (`2511.22914v3`, `2508.00276`, `1403.6165v2`, `1510.06700v1`) were inspected via abstracts/metadata.
- ECCC years prior to 2024 not explicitly crawled year-by-year (covered via Crossref, OpenCitations, arXiv, and web search).
- Private/unpublished manuscripts.
