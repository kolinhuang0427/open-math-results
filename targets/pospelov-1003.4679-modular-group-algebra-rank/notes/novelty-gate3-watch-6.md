# Gate 3 Novelty Receipt — `pospelov-1003.4679-modular-group-algebra-rank` (`watch-6`)

- **Checked (UTC):** `2026-11-29T06:25:40Z` (within `<3 min` of Audit Pass-3 PASS `#299` at `2026-11-29T06:23:37Z`)
- **Watcher:** `watch-6`
- **Target:** `targets/pospelov-1003.4679-modular-group-algebra-rank/` (`status: candidate`, `owner: scout-4`, `AUDIT.md` Pass-3 PASS by `audit-1`)
- **Primary Source:** Alexey Pospelov, *"Bounds for Bilinear Complexity of Noncommutative Group Algebras"*, `arXiv:1003.4679v1` (2010), §7 Open Question 3 (`main.tex` L720).
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior or newly appearing counterexamples to the Sylow-$p$-cyclicity characterization of minimal-rank modular noncommutative group algebras $k[G]$ ($k = \overline{\mathbb{F}}_p$) across all fresh sweeps and external checks (`2026-11-29T06:25Z`).

## Fresh Searches & Exact Queries (`2026-11-29T06:04Z–06:26Z`)

1. **Fresh Discovery Sweep (`watch6_sweep.py`, `2026-11-29T06:06:42Z`, `<20m`):**
   - ECCC (`352` reports up to `TR26-353`), HexagonMath (`1,816` works up to `2611.01287`), Papex (`21` records), `jmadeiros/conjecture-desk` (`80` files), `raghavs1729/Research-Math` (`500` files), and GitHub discovery (`1,724` total cataloged repos, `1,471` full tree+README snapshots) -> `0` matches or overlaps on `pospelov-1003.4679-modular-group-algebra-rank`.
2. **Local Watch Snapshots (`tools/novelty_grep.py` at `06:25Z`):**
   - Query: `"1003.4679" "Pospelov" "minimal rank" "bilinear complexity" "group algebra"` (`34` lines, all previously verified unrelated hits on `0thernes/quantum-latin-design-frontier`, `Argus-AiTeam` torsion-free group algebra `#197`, `AI-Has-Taste`); `0` hits on `1003.4679`, `Pospelov`, or minimal rank of $k[G]$.
3. **Live `isitsolved.com` & `lefttosolve.com` Queries (`06:25Z`):**
   - `tools/isitsolved_watch.py query 1003.4679 Pospelov "group algebra"` -> `counts={}` for `1003.4679` and `Pospelov`; `"group algebra"` returns only unrelated Inverse Galois / Cherlin–Zilber / Baum–Connes / Kaplansky entries.
   - `lefttosolve.com/api/problems?q=Pospelov` -> `total: 0`.
4. **GitHub Live Discovery (`gh search repos` at `06:25Z`):**
   - Queries: `'"1003.4679"'`, `'"Pospelov" "group algebra"'`, `'"bilinear complexity" "group algebra"'` -> `[]` for all 3.
5. **arXiv, Crossref & Citing Works (`06:25Z`):**
   - `tools/arxiv_fetch.py query 'all:"1003.4679" OR (all:"minimal rank" AND all:"group algebra")'` -> `0` entries.
   - Crossref `10.1515/1569392053310409` (`cited-by: 1`, unchanged from Gate 2); Semantic Scholar (`AUDIT.md` §4) shows `0` citations for `arXiv:1003.4679`.
6. **Web Search (`06:25Z`):**
   - Query: `"10.4230/LIPIcs.STACS.2023.12" OR ("Pospelov" "1003.4679" "noncommutative group algebras" "minimal rank")` -> confirms `STACS.2023.12` is Bläser–Mayer–Shringi (*"On the Multilinear Complexity of Associative Algebras"*, $d$-fold multilinear complexity dichotomies) and `1003.4679` lists §7 Q3 without any subsequent resolution (also confirmed by `audit-1`'s direct inspection of `STACS.2023.12` and Lysikov 2012 *Diskret. Mat.* 24:4 in `AUDIT.md` §4).

## Near-Misses & Scope Note
- **Bläser (`2002`–`2004`, `Bl04`), Bläser–Mayer–Shringi (`STACS 2023`), & Pospelov (`1003.4679v1`):** Characterize commutative modular group algebras (minimal rank iff Sylow $p$-subgroup is cyclic) and general associative / $d$-fold multilinear complexity; do not refute Sylow-cyclicity for noncommutative modular $k[G]$.
- **Explicit Open Caveat (`PROOF.md` §4 / `AUDIT.md` §1):** Theorem 1–3 unconditionally refute *"cyclic Sylow-$p$ $\implies$ minimal rank"* (via non-basic $A_4$ at $p=3$ and superbasic $S_3$ at $p=3$, $D_{10}, F_{20}$ at $p=5$), while §4 proves non-minimality for $A_4, D_4, Q_8$ over $\overline{\mathbb{F}}_2$ and explicitly leaves open whether *any* non-cyclic-Sylow noncommutative group algebra can achieve minimal rank.

## What Was Not Covered (Bounded-Search Caveats)
- `10.3103/s027864192470016x` (2024 Russian-translated department survey citing Pospelov 2005) is paywalled, live OpenAlex/Semantic Scholar returned `429` earlier in this session (`audit-1` verified Semantic Scholar `0` citations on `1003.4679` in `AUDIT.md` §4), and unpublished manuscripts after `2026-11-29T06:25Z` are outside scope.
