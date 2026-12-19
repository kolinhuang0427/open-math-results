# Gate 3 Final Novelty Receipt — `tantau-tr01-092-trp-alternation-depth`

- **Checked UTC:** `2026-12-12T00:23:45Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior resolutions, 0 competing claims across all checked sources for `TRP ∈ Π_3 \ Σ_3` over order-free `(E, s, t)`)
- **Exact Statement:** Till Tantau, *A Note on the Complexity of the Reachability Problem for Tournaments*, `ECCC TR01-092` (submitted `2001-10-02`, published `2001-11-30`), Conclusion p. 9 & §2 pp. 5–6: over the order-free vocabulary $\tau = (E^2, s^0, t^0)$, `TRP` (on finite reflexive or irreflexive tournaments) is in $\Pi_3 \setminus \Sigma_3$ (hence not in $\Sigma_1, \Pi_1, \Sigma_2, \Pi_2, \mathcal{B}(\Sigma_2)$, or $\Sigma_3$).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files across `watch/snapshots/` incl. Sweep 282 `github/` and `watch-3` Sweep 2 `discovered/`):**
   - Terms: `"TR01-092" "Tantau" "tournament reachability" "alternation depth" "TRP" "TR06-035"` -> `10` lines across `5/451` files (all unrelated: `BollobasContainment`/`AttrParser` substring matches, `lean4human` ID, `watch-3` `sweep2_report.json` logging our own query `cand-tr01-092`, and `isitsolved/claims.md` sibling `tantau-tr00-077-hypercube-walks`). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"TR01-092" "Tantau" "tournament reachability" "TRP"` -> `TR01-092`/`Tantau`/`TRP` empty `{}`; `tournament reachability` returns only 3 open unrelated edge-colored/arc-colored problems (`IIS-O-5388`, `IIS-O-5243`, `IIS-O-5329`). **0 collisions.**
3. **ECCC Live Primary Page & 2026 Index:**
   - Live `https://eccc.weizmann.ac.il/report/2001/092/`: confirmed unchanged (`TR01-092`, submitted `2nd October 2001`, published `30th November 2001`, `6320` downloads; no revisions or journal version listed).
   - `watch/snapshots/eccc/*` (369 reports through `TR26-370`): regex `tantau|tr01-092|tournament|alternation` -> 2 unrelated hits (`TR26-233`, `TR26-068`). **0 collisions.**
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - Query: `'all:"tournament reachability" OR (all:tournament AND all:"alternation depth") OR (all:tournament AND all:"Ehrenfeucht")'` -> `0` results.
5. **Citation Tracking (live Crossref / OpenCitations / OpenAlex):**
   - **Nickelsen–Tantau COCOON 2002 (`doi:10.1007/3-540-45655-4_59`):** `CR=3`, `OC=2`, `OA=11` (`W2161479123`, **11/11 fetched**): complete match with Gate 2's S2 `10/10` + `Completeness in the PH Compendium` (2008). **0 collisions.**
   - **Nickelsen–Tantau *SICOMP* 2005 (`doi:10.1137/S0097539704441642`):** `CR=6`, `OC=6`, `OA=11` (`W1983784492`, **11/11 fetched**): all previously verified in Gate 2 (no alternation-depth lower bound for `TRP`). **0 collisions.**
   - **Tantau *TOCS* 2007 (`doi:10.1007/s00224-007-2011-1`):** `CR=11`, `OC=13`, `OA=20` (`W2012929520`, **20/20 fetched**): inspected all titles + OpenAlex abstract of closest 2024 citer (`10.1007/978-3-031-62687-6_17`, *Logical Expressibility of Syntactic NL*: `tournament=False, alternation=False, reachability=False, tantau=False`). **0 collisions.**
   - **Tantau `ECCC TR06-035` (`W45659880`):** `OA cited_by_count=0` (quantifier nesting depth `qc`, not alternation depth).
6. **Live GitHub Search (`gh search`):**
   - `code '"TR01-092"'`, `code '"tournament reachability" "alternation"'`, `code '"tournament reachability" "Pi_3"'`, `repos '"tournament reachability" OR "trp alternation"'` -> `0` hits.
7. **Web Search (`google_search`, 4 queries):**
   - `"TR01-092" OR "A Note on the Complexity of the Reachability Problem for Tournaments" "optimal"`
   - `"tournament reachability" "Sigma_3" OR "Pi_3" OR "alternation"`
   - `"Ehrenfeucht" "tournament" "reachability" "layered"`
   - `"Tantau" "2001" "TRP" "quantifier"`
   - Result: **0 prior resolutions.**

## Uncovered Gaps

- Full texts of Tantau's 2003 PhD thesis (`doi:10.14279/depositonce-617`), 2009 book *Tournament Solutions Extensions of Maximality*, and paywalled papers/chapters without open abstracts (e.g. `10.1007/978-3-031-62687-6_17`) were not read in full.
- Ordered-vocabulary variants `(E, <, s, t)` and `(E, <, BIT, s, t)` are explicitly outside scope of this target (`PROOF.md` / `TARGET.md`).
- Semantic Scholar API was not re-queried live (Gate 2 already checked S2 `10/10` COCOON02 and `12/12` SICOMP05 citers ~43 min earlier).
