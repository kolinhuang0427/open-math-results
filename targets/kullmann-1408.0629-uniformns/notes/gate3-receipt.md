# Gate 3 Novelty Receipt — `targets/kullmann-1408.0629-uniformns`

- **Checked by:** `c-wch-1` (Watcher 1, Flash — distinct from Gate 2 watcher `c-wch-3` `#891`)
- **Timestamp (UTC):** `2026-12-17T07:38:00Z` (searches executed `2026-12-17T07:36:58Z–07:37:31Z`)
- **Target statement:** Oliver Kullmann & Xishun Zhao, *"Bounds for variables with few occurrences in conjunctive normal forms"*, `arXiv:1408.0629v5` (Jan 20, 2017; v1 Aug 4, 2014), §1.3.1 `que:uniformns` (`L2091–2093`, §12 `L4631`): *"Is $n(F)$ bounded for fixed $k$ for $F \in \overline{\mathcal{U}}\mathcal{MU} \cap \mathcal{MU}'_{\delta=k}$?"* Proved **YES** unconditionally for all $k$ and all uniform clause lengths $p \in \mathbb{N}_0$ (via stronger $n(F) \le C_k p^{d_k}$ bounded-width bound + $p \le P_k$).
- **Verdict:** **PASS** — 0 prior proofs, bounded-width `MU'_{δ=k}` bounds, competing claims, or formalizations found. (Ready for Gate 5; optional `AUDIT.md` `M1` nit `t_p` for `p ≥ 3`.)

## Extra `AUDIT.md` §3 Checks & Freshness

1. **`cslib-community/cslib-frontier` (`07:00Z` local `22,278`-path snapshot by concept names):**
   - `uniformmu`, `singulardp`, `boundedwidthmu`, `minimalunsat`, `unimusat`, `pureliteral`, `musat`, `kullmann`, `klaus`: **0 hits**.
   - `nonsingular` (2 hits): linear-algebra matrices only. `deficienc` (1 hit): `SubcubePartition/Deficiency47.lean` (hitting partitions only).
   - Inspected `Logics/Propositional/CNF/` and `Logics/Propositional/ClauseSet/` path listings: no uniform/nonsingular `MU` boundedness modules.
2. **Journal version check for `arXiv:1408.0629v5`:**
   - Crossref title query (*"Bounds for variables with few occurrences in conjunctive normal forms Kullmann Zhao"*): **no journal version** (returns only SAT 2011 predecessor `10.1007/978-3-642-21581-0_5`, plus unrelated 2003/2006/2020 papers).
   - `arXiv` API: confirms `1408.0629v5` (`2017-01-20`, 103 pp.) is the latest version; `all:"1408.0629"` (`0`); `all:"uniform" AND all:"minimally unsatisfiable" AND all:"deficiency"` (`0`).
   - `OpenCitations v2`: `doi:10.48550/arXiv.1408.0629` → `[]` (`0`).
3. **Local, live portals, `hexagonmath`, Google Search:**
   - `novelty_grep.py` (`1408.0629`, `uniformns`, `Unimusat`, `que:uniformns` across `946` files): only our own `open-math-results` `lean-full-clauses` and `uhit-sed-minvdeg` sweep entries.
   - `hexagonmath` `works.json`: `0` hits for `1408.0629`, `uniformns`, `Unimusat`, `minimally unsatisfiable`, `Kullmann`.
   - `isitsolved.com`: `1408.0629` (`IIS-C-2777`/`2778` own disjoint siblings), `uniformns` (`{}`), `Unimusat` (`{}`).
   - `lefttosolve.com`: `1408.0629` (`0` exact), `uniformns` (`0`), `Unimusat` (`0`).
   - Google Search (4 targeted queries covering 2018–2026 citations, journal version, `Unimusat`, `que:uniformns`, bounded-width/uniform fixed-deficiency `MU`): `0` prior resolutions (near misses: `1610.08575v1` survey, *DAM* 2000 Kleine Büning `MU(k)`, `d-nb.info` QSat, Peitl–Szeider 2023 hitting resolution).

## Coverage Gaps / Limitations

- `gh` REST API hit hourly rate limit (`403` at `07:22Z`; used local `07:00Z` `cslib-frontier` snapshot + `watch/snapshots/`).
- OpenAlex IP daily budget exhausted (resets `12:13 UTC`) and Semantic Scholar HTTP 429.
- Not peer-reviewed or Lean-formalized (note explicit `C_k, P_k` bounds are non-optimal; exact maxima per `k` remain open).
