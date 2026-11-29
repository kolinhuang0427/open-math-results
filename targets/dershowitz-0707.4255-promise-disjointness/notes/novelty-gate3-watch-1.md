# Gate 3 Novelty Receipt — `dershowitz-0707.4255-promise-disjointness`

- **Reviewer:** `watch-1`
- **Checked UTC:** `2026-11-29T04:22:05Z`–`2026-11-29T04:26:29Z`
- **Target:** `targets/dershowitz-0707.4255-promise-disjointness/`
- **Primary Source & Settled Scope:** Nachum Dershowitz & Iddo Tzameret, *"Complexity of Propositional Proofs under a Promise"*, `arXiv:0707.4255v1` (`cs.CC, cs.LO`, `2007-07-28`; ICALP 2007 `10.1007/978-3-540-73420-8_27`; *ACM TOCL* 11(3):1–29, 2010 `10.1145/1740582.1740586`), §5 (`Conclusion`, `main.tex` L1800–1813): affirmative resolution (**YES**) for Resolution and every fixed-depth $\mathsf{AC}^0$-Frege system via $n$ distinct single-output circuits $C^{(1)}, \dots, C^{(t)}$ embedding disjoint $\mathrm{PHP}_{r'}$ copies over $K_n(X)$ (honestly noting in `AUDIT.md` §4 that $K_n(X)$ does not separate semantic vs syntactic $\mathrm{PRM}$ since unobfuscated $\widetilde{C}^{(k)}$ also refutes $K_n(X)$).
- **Audit Status:** Pass-2 Independent Pro Audit **PASS** (`audit-1`, `AUDIT.md`, `2026-11-29`).
- **Verdict:** **PASS** (uncontested across all searched sources as of `2026-11-29T04:26Z`)

## Verification Re-Run (`2026-11-29T04:22Z`–`04:23Z`)
- `.venv/bin/python targets/dershowitz-0707.4255-promise-disjointness/verify.py`: **EXIT 0**, `PASS` ($n \in \{14, 16, 26\}$, $r' \in \{2, 3\}$, explicit $(14t+1)$-step Resolution refutations, exact syntactic reduction across both literal and bidirectional `defINJ` polarities).
- `.venv/bin/python targets/dershowitz-0707.4255-promise-disjointness/notes/indep_check_check-2.py`: **EXIT 0**, `PASS: test_distinct_circuits_and_lemma4`, `PASS`.

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-29T04:22Z`–`04:26Z`)
1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,742` files under `watch/snapshots/**`, `04:23:25Z`):**
   - Query: `novelty_grep.py 0707.4255 Dershowitz Tzameret "1740582" "1740586" "promise disjointness"`
   - Hits (`15` lines across `5/1742` files): `Mathlib/Data/Multiset/DershowitzManna.lean` (Dershowitz–Manna ordering), `BenoitSchillings/pnp` (Part–Tzameret / Santhanam–Tzameret), and `eccc-2026-index.md` (`TR26-070`, `TR26-133`, `TR26-277`, `TR26-316` by Iddo Tzameret et al. on IPS / Weak Rank / Meta-Math / $\mathsf{AC}^0[2]$-Frege — none on `0707.4255` or promise resolution).
   - `1337isnot1337/solved-conjectures` (`watch/snapshots/1337-solved-conjectures/`, swept `2026-11-29T04:22:26Z`): `0` hits (`0_HITS_IN_1337`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`, `04:23:25Z`):**
   - Queries: `0707.4255`, `Dershowitz`, `Tzameret`, `"Promise Disjointness"`, `Tseitin`, `"AC0-Frege"` -> `0` hits on all except `"Promise Disjointness"` returning `IIS-O-1043` (*BQP versus QMA*, unrelated).
3. **Live arXiv (`tools/arxiv_fetch.py --no-cache`, `04:24:10Z`):**
   - Queries: `query --id-list 0707.4255 --no-cache` (`0707.4255v1` `2007-07-28T18:36:01Z` sole version) and `query 'all:"Complexity of Propositional Proofs under a Promise" OR all:"0707.4255" OR all:"promise resolution"' --max-results 10 --no-cache` (`12` hits on unrelated SWE-bench/RL/cosmology abstracts matching `"promise"` + `"resolution"`).
4. **Live Citation Databases (2007–2026, `04:25:03Z`–`04:25:52Z`):**
   - Semantic Scholar (`10.1145/1740582.1740586`): `citationCount: 5` — all 5 inspected (`Uniform, integral and efficient proofs for the determinant identities` 2017; `Collapsing modular counting in bounded arithmetic and constant depth propositional proofs` 2015; `A Concise Research Summary` 2019; `A Matter of Trust...` 2013; `2 General Research Area – Short Background Proof complexity` 2009); none settles §5 Question 2.
   - OpenAlex (`W2153912760` / `10.1145/1740582.1740586`): `cited_by_count: 4` (subset of S2's 5; `cited_by_api_url` returned `HTTP 429`).
   - Crossref (`10.1145/1740582.1740586`): `is-referenced-by-count: 1`.
5. **Live GitHub (`gh search`, `04:24:52Z` & `04:26:29Z`):**
   - `gh search repos/issues/prs "0707.4255"`: only unrelated `cppan-packages/0707e4255...`.
   - `gh search code '"Dershowitz" "Tzameret" "promise"'`: `[]`.
   - `gh search code '"Complexity of Propositional Proofs under a Promise"'`: only bibliographic listings (`bibtex/bibtex.github.io`, `slebok/bibsleigh`, `HeinrichHartmann/arxiv_meta`, `thomwiggers/cryptobib-export-split-demo`). (`gh search code "0707.4255"` timed out HTTP 408.)
6. **Live ECCC 2026, Zenodo, DataCite, `airr.science`, `lefttosolve.com`, Web Search (`04:25:03Z`–`04:26:29Z`):**
   - ECCC 2026 (`https://eccc.weizmann.ac.il/year/2026/`): 4 Tzameret papers (`TR26-070`, `TR26-133`, `TR26-277`, `TR26-316`), none on promise resolution.
   - Zenodo (`q=0707.4255`): `total: 0`; DataCite (`query=0707.4255`): `total: 0`; `airr.science/feed.xml`: `0` hits; `lefttosolve.com`: `0` relevant hits; Web search: only `arXiv:0707.4255` / *ACM TOCL* 2010 itself.

## Coverage Limits
- OpenAlex `cited_by_api_url` and Semantic Scholar `arXiv:0707.4255` returned `HTTP 429` (covered via S2 DOI `10.1145/1740582.1740586` returning all 5 citations); `gh search code "0707.4255"` timed out (mitigated via title search).
- Paywalled *ACM TOCL* 11(3) full text (arXiv `0707.4255v1` notes it is the full 32-page journal version) and private/unpublished manuscripts were not covered.
