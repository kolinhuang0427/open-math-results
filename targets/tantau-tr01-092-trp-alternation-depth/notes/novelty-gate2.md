# Gate 2 Novelty Receipt — `tantau-tr01-092-trp-alternation-depth`

- **Checked UTC:** `2026-12-11T23:40:30Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior resolutions or active competing claims found for the exact order-free quantifier-alternation-depth optimality of `TRP` from `ECCC TR01-092`, p. 9)
- **Exact Claim Checked:** Over order-free $\tau = (E^2, s^0, t^0)$, `TRP` (tournament reachability on finite reflexive or irreflexive tournaments) is in $\Pi_3 \setminus \Sigma_3$ (hence not in $\Sigma_1, \Pi_1, \Sigma_2, \Pi_2, \mathcal{B}(\Sigma_2)$, or $\Sigma_3$).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 391 files incl. `watch-1` GitHub, `watch-2` aggregators/ECCC/arXiv, `watch-3` discovered/GigaLean):**
   - Command: `.venv/bin/python tools/novelty_grep.py "TR01-092" "Tantau" "tournament reachability" "TRP" "quantifier alternation" "Pi_3" "Sigma_3" --max-per-file 5 --max-total 40`
   - Result: `11` raw lines across `8/391` files (`2.15s`). Only `tantau` hit is unrelated `targets/tantau-tr00-077-hypercube-walks` (`isitsolved/claims.md:730`); other hits are unrelated program logic (`cs_LO.md:64`), Lean/mathlib paths, `SM2-P16` ($\pi/3$), and $\operatorname{Mod}(\Sigma_3)$. **0 hits for `TR01-092` or `TRP` alternation depth.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"TR01-092"`, `"tournament reachability"`, `"Tantau"`, `"quantifier alternation"`.
   - Result: `TR01-092` (`0`), `Tantau` (`0`), `tournament reachability` (`6` open, unrelated: `IIS-O-5388`, `IIS-O-5243`, `IIS-O-5329` monochromatic reachability), `quantifier alternation` (`20` unrelated journal reports). **0 settlements/claims.**
3. **ECCC Primary Report Page:**
   - URL: `https://eccc.weizmann.ac.il/report/2001/092/` (fetched `2026-12-11T23:39Z`).
   - Result: `TR01-092` (submitted `2nd October 2001`, published `30th November 2001`, `6319` downloads). **No revisions and no journal version listed.**
   - ECCC 2026 index (`watch/snapshots/eccc/eccc-2026-index.md`, `369` reports through `TR26-370`, `2026-12-11`): **0 hits.**
4. **arXiv (`tools/arxiv_fetch.py`):**
   - Query: `'all:"tournament reachability" OR (all:tournament AND all:"first-order" AND all:reachability) OR all:2602.12668'` (`--max-results 10`).
   - Result: `1` hit (`2602.12668v1`, streaming/distributed connectivity certificates parameterized by independence number — see near misses).
5. **Citation Tracking (Semantic Scholar, OpenAlex, OpenCitations, Crossref):**
   - **Nickelsen & Tantau, COCOON 2002** (`DOI:10.1007/3-540-45655-4_59`):
     - Counts: OpenAlex `W2161479123` `cited_by_count=11`; OpenCitations `n=2` (`10.1007/978-3-540-24749-4_29`, `10.1007/11611257_30`); Semantic Scholar `n=10` citers retrieved (`2026 arXiv:2602.12668`, `2005 cs/0506082`, `2005 cs/0506055`, `2005 SICOMP doi:10.1137/S0097539704441642`, `2005 cs/0504096`, `2004 Ogihara-Tantau 10.1016/j.jcss.2004.03.003`, `2004 STACS Tantau 10.1007/978-3-540-24749-4_29`, `2003 Tantau PhD thesis 10.14279/DEPOSITONCE-617`, `2008 PH Compendium`, `2003 TR03-077`).
   - **Nickelsen & Tantau, *SIAM J. Comput.* 2005** (`DOI:10.1137/S0097539704441642`):
     - Counts: OpenAlex `W1983784492` `cited_by_count=11`; OpenCitations `n=6` (`10.1007/11537311_10`, `10.1007/978-3-540-74240-1_29`, `10.1145/1122480.1122495`, `10.1007/978-3-540-77050-3_18`, `10.1016/j.tcs.2009.10.015`, `10.1137/s0097539705447013`); Semantic Scholar `n=12` citers retrieved (all verified: `BannachST22`, `Yamakami13`, `JakobyT07`, `Tantau05`, `FaliszewskiH06`, `HemaspaandraHKW07`, `2009 Tournament Solutions`, `Tantau08`, `HHTW07`/`TCS10`, `TR06-035`, `JakobyT06`, `RIT repo` copy of `HHKW07`). Crossref resolved all 4 additional OC DOIs cleanly.
   - **Tantau, ECCC `TR06-035` (2006):**
     - Counts: OpenAlex `W45659880` `cited_by_count=0`; Semantic Scholar `paperId=fc39f897b36762ff70169c7ec34ff491e776fa99` `0` citers.
   - **Tantau, FCT 2005 / TOCS 2007** (`DOI:10.1007/s00224-007-2011-1`): OpenCitations `n=13` (logspace optimization/approximation papers; unrelated).
   - **Crossref search:** `"tournament reachability Ehrenfeucht"` (`5` hits; closest is `10.1007/3-540-48168-0_24`, 1999 — predates `TR01-092`, general directed reachability).
6. **GitHub Code Search (`gh search`):**
   - `gh search repos "tournament reachability" --limit 10`, `gh search code "TR01-092" --limit 10`, `gh search code "tournament reachability" "alternation" --limit 10`: only DBLP/Coursera MapReduce dumps (`x046`) and unrelated repos.
7. **Web Search (`google_search`, 17 queries):**
   - Queries: `"tournament reachability" "quantifier alternation" OR "alternation depth"`, `"TR01-092" Tantau`, `"A Note on the Complexity of the Reachability Problem for Tournaments"`, `"tournament" "reachability" "Pi_3" OR "Sigma_3" "first-order"`, `"tournament" "reachability" "Ehrenfeucht-Fraisse" OR "existentially closed"`, `"Till Tantau" "tournament" "reachability" "first-order"`, `"tournament reachability" "Pi_3" OR "Π3" OR "Sigma_3" OR "Σ3"`, `"bounded independence number" "reachability" "alternation" OR "first-order"`, `"The Descriptive Complexity of the Reachability Problem" "Tantau" "alternation"`, `site:arxiv.org "tournament" "reachability" "quantifier"`, `"reachability" "tournaments" "alternation hierarchy" OR "alternation depth"`, `"quantifier alternation" "reachability" "first-order" "Ehrenfeucht"`, `"strongly connected" "tournaments" "first-order" "alternation" OR "Pi_3" OR "Sigma_3"`, `"tournament" "reachability" "Sigma_2" OR "Pi_2" "first-order"`, `"layered tournament" "Ehrenfeucht" OR "quantifier"`, `"tournament" "transitive closure" "first-order" "alternation"`, `"tournament" "condensation" "first-order" "alternation" OR "depth"`.
   - Result: **0 prior proofs or disproofs of $\mathrm{TRP} \notin \Sigma_3$ or alternation depth optimality of `TRP`.**

## Near Misses (Why None Settle the Exact Statement)

- **Tantau, `ECCC TR06-035` (2006)** (*The Descriptive Complexity of the Reachability Problem As a Function of Different Graph Parameters*): Proves tight bounds on quantifier **nesting depth** `qc` (`qc(reach_{\alpha=k}) = \Omega(\log k)`, `qc(reach_{\alpha=1}) = 4` noted in Gate 1), explicitly stating it does *not* measure quantifier alternation depth.
- **Nickelsen & Tantau, COCOON 2002 / *SIAM J. Comput.* 2005** (`DOI:10.1137/S0097539704441642`): Generalizes FO definability and $\Pi_2^{\mathrm{P}}$-completeness of succinct reachability to bounded independence number $\alpha = k$, without proving alternation-depth lower bounds for `TRP`.
- **Hemaspaandra, Hemaspaandra, Tantau & Watanabe, `cs/0506055` / *TCS* 2010** (`DOI:10.1016/j.tcs.2009.10.015`): Complexity of recognizing $k$-kings in succinctly represented tournaments ($\Pi_2^{\mathrm{P}}$-degrees); unrelated to order-free FO alternation depth.
- **`arXiv:2602.12668v1` (Feb 2026)** (*Independence-Number Parameterized Space Complexity for Directed Connectivity Certificate*): Streaming/distributed $p$-pass space bounds $\tilde{O}(k^{1-1/p}\alpha n^{1+1/p})$ and $\Omega(\alpha n/p)$; orthogonal model.
- **`arXiv:2611.17312v1` (Nov 2026)** (*The Tournament Equilibrium Set Is PSPACE-Complete, Even under Hereditary Uniqueness*): PSPACE-completeness of TEQ tournament voting rule; orthogonal.
- **`TR07-008` (Weis–Immerman 2006)** (*Structure Theorem and Strict Alternation Hierarchy for $\mathrm{FO}^2$ on Words*): Words, not tournaments.
- **Schaefer–Umans / PH Compendium (2008)**: Lists `[GT6] SUCCINCT TOURNAMENT REACHABILITY` as $\Pi_2^{\mathrm{P}}$-complete, citing Nickelsen–Tantau; does not address explicit FO alternation depth.

## Uncovered Gaps

- Semantic Scholar search endpoint (`/paper/search`) and OpenAlex `cited_by_api_url` / search endpoints returned HTTP `429` (OpenAlex single-work counts and S2 `/citations` endpoint succeeded; `1` of the `11` OA-counted citers of `COCOON02` was not individually resolved beyond S2's `10` items).
- Crossref query `"tournament reachability quantifier alternation"` returned HTTP `429`.
- DBLP JSON API returned empty/non-JSON responses on this VM.
- Full text of Tantau's 2003 PhD thesis (`DOI:10.14279/DEPOSITONCE-617`, *On structural similarities of finite automata and Turing machine enumerability classes*), 2009 book/thesis *Tournament Solutions Extensions of Maximality*, and paywalled conference/journal papers without open abstracts were not inspected.
- Direct X/Twitter browsing is out of scope per charter (covered only via web search).
