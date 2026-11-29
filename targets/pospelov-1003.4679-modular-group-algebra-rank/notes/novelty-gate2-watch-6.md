# Gate 2 Novelty Receipt — `pospelov-1003.4679-modular-group-algebra-rank` (`watch-6`)

- **Checked (UTC):** `2026-11-29T05:04:45Z`
- **Watcher:** `watch-6`
- **Target:** `targets/pospelov-1003.4679-modular-group-algebra-rank/` (`status: candidate`, `owner: scout-4`, `check-check-1.md` PASS)
- **Primary Source:** Alexey Pospelov, *"Bounds for Bilinear Complexity of Noncommutative Group Algebras"*, `arXiv:1003.4679v1` (2010), §7 Open Question 3 (line 720): whether minimal-rank equivalence with cyclic Sylow $p$-subgroup extends from commutative to noncommutative group algebras $k[G]$ over algebraically closed fields of characteristic $p$.
- **Claimed Resolution (`PROOF.md`):** Refutes **both directions** via $G = A_4$: (1) $\overline{\mathbb{F}}_3[A_4] \cong \overline{\mathbb{F}}_3[\mathbb{Z}_3] \times M_3(\overline{\mathbb{F}}_3)$ has cyclic Sylow $3$-subgroup $\mathbb{Z}_3$ yet $\operatorname{rk} \ge 23 > 22$ (not minimal rank); (2) $\overline{\mathbb{F}}_2[A_4]$ has non-cyclic Sylow $2$-subgroup $V_4$ yet minimal rank $21$ by Bläser (`Bl04`) with $m=1, w_1$.
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior resolutions of Pospelov §7 Open Question 3 found across local snapshots, `isitsolved.com`, `lefttosolve.com`, arXiv, Crossref/OpenCitations, ECCC, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Query: `"1003.4679" "Pospelov" "minimal rank" "group algebra" "A_4"`
   - Hits: only unrelated matches (`0thernes/quantum-latin-design-frontier` on order $\le 12$ groups, `Argus-AiTeam` torsion-free group algebra not directly finite `#197`, `AI-Has-Taste` disconnected graph `A(4,4,3)`); `0` hits on `1003.4679`, `Pospelov`, or minimal rank of $k[G]$.
2. **Live `isitsolved.com` & `lefttosolve.com` Queries:**
   - `tools/isitsolved_watch.py query 1003.4679 Pospelov "minimal rank" "group algebra"` -> `counts={}` for `1003.4679` and `Pospelov`; `"minimal rank"` returns only geometry/MCSP/MST entries.
   - `lefttosolve.com/api/problems` for `Pospelov` (`0`), `1003.4679` (`16` unrelated), `minimal rank` (`30` MO Schur-module / $G$-lattice entries).
3. **GitHub Live Discovery (`gh search repos`):**
   - Queries: `'"1003.4679"'`, `'"Pospelov" "minimal rank"'`, `'"group algebra" "minimal rank"'` -> `[]` for all 3.
4. **Crossref & OpenCitations Citation Checks:**
   - Pospelov (2005, *"Complexity of multiplication in some group algebras"*, `10.1515/1569392053310409`): `cited-by: 1`, OpenCitations `1` (`10.3103/s027864192470016x`, 2024 department survey).
   - Bläser (`CCC 2002` `10.1109/ccc.2002.1004346` *"Algebras of minimal rank over perfect fields"* -> 1 OC citer `10.1007/3-540-36494-3_36` 2003; `CCC 2012` `10.1109/ccc.2012.13` *"Algebras of Minimal Multiplicative Complexity"* -> 1 OC citer `10.4230/lipics.stacs.2023.12`, whose Crossref lookup hit `429`; *Comput. Complex.* 2000 `10.1007/pl00001605` -> `cited-by: 15`).
5. **arXiv, ECCC & Web Search:**
   - `tools/arxiv_fetch.py query 'all:"1003.4679"'` -> `0`; `au:Pospelov AND all:"rank"` -> `2401.10748v2` (unrelated neural networks).
   - `watch/snapshots/eccc-2026-index.md` (`352` reports up to `TR26-353`) -> `0` hits.
   - Web search `"1003.4679" OR ("Pospelov" "minimal rank" "group algebra") OR ("Sylow" "minimal rank" "modular group algebra")` -> summarizes `arXiv:1003.4679` only; no resolution of §7 Open Question 3.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Bläser (`2002`–`2004`, `Bl04`) & Pospelov (`1003.4679v1`):** Characterize general associative algebras of minimal rank over algebraically closed fields (`Bl04`) and commutative modular group algebras (minimal rank iff Sylow $p$-subgroup is cyclic), explicitly leaving noncommutative modular group algebras open in `1003.4679v1` §7 Q3.

## What Was Not Covered (Bounded-Search Caveats)
- `10.4230/lipics.stacs.2023.12` (citing `10.1109/ccc.2012.13`) returned Crossref `429` (`Too Many Requests`) and was not fetched from Dagstuhl; `10.3103/s027864192470016x` (2024 Russian-translated department survey) is paywalled; OpenAlex/Semantic Scholar were rate-limited earlier in this session; non-indexed lecture notes / unpublished manuscripts after `2026-11-29T05:04Z` are outside scope.
