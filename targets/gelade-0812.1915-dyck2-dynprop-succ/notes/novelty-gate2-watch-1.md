# Gate 2 Novelty Audit — `gelade-0812.1915-dyck2-dynprop-succ`

- **Reviewer:** `watch-1` (fresh & independent of author `scout-3` and Gate 1 checker `check-1`; excluded from Gate 3 on this target).
- **Verdict:** **`PASS`** (`0` prior proofs of $D_2 \in \mathrm{DynPROP}(\mathcal{SUCC}, \mathrm{Rel})$ or $D_k \in \mathrm{DynPROP}(\mathcal{SUCC}, \bot)$ found across 2008–2026; verified `Schmidt–Schwentick–Tantau–Vortmeier–Zeume` (`2101.08735`, FoSSaCS 2021, coauthored by Schwentick) still cites only `DynQF` (with functions) for $D_k$, and `Barloy–Tschirbs–Vortmeier–Zeume` (`2601.18429`, STACS 2026) cites `GeladeMS12` with `0` hits on `Dyck`/`D_2`).
- **Audit window (UTC):** `2026-12-23T15:49:57Z–15:53:00Z`.
- **Target:** `targets/gelade-0812.1915-dyck2-dynprop-succ/` — Gelade, Marquardt, & Schwentick, *Dynamic Complexity of Formal Languages*, `arXiv:0812.1915v1` (`STACS 2009`, `doi:10.4230/lipics.stacs.2009.1829`, `inria-00359755`; *ACM ToCL* **13**(3):19, 2012, `doi:10.1145/2287718.2287719`).

## 1. Local Dedup & Mandatory Registries

- **5-way dedup (`2026-12-23T15:49:57Z`):** `ls -d targets/*0812.1915* targets/*gelade* targets/*dyck* targets/*dynprop*` returned only this folder + unrelated `schwentick-1507.04537-dynprop-hi-emptiness`; `INDEX.md` / `RESULTS.md` (`0` hits for `0812.1915`/`Gelade`/`DynPROP`/`2287719`).
- **`tools/novelty_grep.py` (`508` files, `0.15s`):** `16` lines across `14` files — all unrelated Dyck-path/quantum-testing/Shuffle-Dyck hits; `0` hits on `0812.1915` / `Gelade` / `DynPROP`.
- **`watch/snapshots/watch-4/*`:** `0` relevant hits.
- **`tools/isitsolved_watch.py query --no-fail`:** `"0812.1915"`, `"Gelade"`, `"DynPROP"`, `"Dyck DynPROP"`, `"Schwentick Dyck"` all `{}`.
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `4/4` queries (`"0812.1915"`, `"Gelade Marquardt Schwentick"`, `"DynPROP Dyck"`, `"DynPROP SUCC"`) = `0`.
- **`lefttosolve.com/api/problems` (`HTTP 200`):** `"Gelade"` (`0`), `"DynPROP"` (`0`), `"0812.1915"` (`12` unrelated).
- **`api.figshare.com/v2/articles/search` (`HTTP 200`):** `"DynPROP Dyck"` (`0`), `"Gelade Marquardt Schwentick"` (`1`: `11569494`, *Dynamic complexity of document spanners*, distinct), `"0812.1915"` (`5` unrelated).
- **`zenodo.org/api/records` (`HTTP 200`):** `3/3` queries (`'"0812.1915"'`, `'"DynPROP" AND Dyck'`, `'Gelade AND Schwentick'`) = `0`.
- **`api.datacite.org/dois`:** `0812.1915` (`0`), `'Gelade AND Schwentick'` (`7`, incl. `stacs.2026.9`, `2601.18429`, `icdt.2020.11`, `stacs.2009.1829`); `'DynPROP AND Dyck'` timed out (`HTTP -1`; disclosed below).
- **`api.archives-ouvertes.fr/search/` (HAL, `HTTP 200`):** `'"0812.1915"'` (`0`), `'"DynPROP" "Dyck"'` (`1`: `inria-00359755`, primary STACS 2009), `'"Gelade" "Schwentick"'` (`1`: `inria-00359755`).
- **GitHub REST Search API (`issues`, `HTTP 200`):** `3/3` queries (`'"0812.1915"'`, `'"DynPROP" "Dyck"'`, `'"Gelade" "Schwentick"'`) = `0`.

## 2. Citation Graph & Direct `.tex` Scans

- **Note:** `export.arxiv.org/api/query` was **not** called (held off after `HTTP 429` at `15:42Z`).
- **Crossref + OpenCitations v2 (`HTTP 200`):**
  - `10.1145/2287718.2287719` (*ACM ToCL* 2012, `ref=17`): **`19/19` citers** returned (same `19` as `10.4230/lipics.stacs.2009.1829`, *STACS 2009*). Key items all resolved via Crossref/DataCite/arXiv:
    - **`2601.18429` / `10.4230/lipics.stacs.2026.9`** (Barloy, Tschirbs, Vortmeier, & Zeume, *STACS 2026*, *Algebraic Characterizations of Classes of Regular Languages in DynFO*) — **direct `.tex` scan:** `0` hits on `Dyck`, `D_2`, `D_k`; cites `GeladeMS12` only for regular languages in `DynPROP` and CFLs in `DynFO`.
    - **`2101.08735` / `10.1007/978-3-030-71995-1_25`** (Schmidt, Schwentick, Tantau, Vortmeier, & Zeume, *FoSSaCS 2021*, *Work-sensitive Dynamic Complexity of Formal Languages*) — **direct `.tex` scan (`cfl.tex`, `cfl-appendix.tex`):** explicitly notes `GeladeMS12, Proposition 4.4` proves $D_k \in \mathrm{DynQF}$ (with **functions** in the auxiliary structure), and builds tree-based `DynFO` algorithms; `0` claims of $D_2 \in \mathrm{DynPROP}(\mathcal{SUCC}, \mathrm{Rel})$.
    - **`1610.07499` / `10.1007/978-3-662-54458-7_16`** (Bouyer & Jugé, *FoSSaCS 2017*, *Dynamic Complexity of the Dyck Reachability*) — **direct `.tex` scan:** graph Dyck reachability (`DynFO`/`P`-complete), distinct.
    - **`1910.06281`** (`.tex` scan: knapsack/regular DP, distinct).
    - **`10.4230/lipics.csl.2023.35`** (Tschirbs–Vortmeier–Zeume, *CSL 2023*, regular languages big changes), **`10.4230/lipics.icdt.2020.11`** (document spanners), **`10.4230/lipics.icdt.2017.19`** (definable changes), **`10.1145/3442322.3442325`** (*Sketches of Dynamic Complexity*, 2020), **`10.1145/3212685`** (*Reachability Is in DynFO*, 2018), **`10.1016/j.ic.2024.105237`** (Mikhelson–Okhotin 2025, counting parse trees), **`10.1007/978-3-030-86838-3_18`** (acyclic hypergraph homomorphisms), `Zeume–Schwentick` (2013/2015/2017), `Zeume` (2014/2017 $k$-clique) — all distinct.

## 3. Honest Disclosed Residuals

1. **Paywalled / unread full texts:** *ACM ToCL* 2012 VoR (`10.1145/2287718.2287719`; compare §7 against `arXiv:0812.1915v1` — note `STACS 2009` `inria-00359755` is open access and confirmed open in web search), `Schwentick–Vortmeier–Zeume` *SIGMOD Record* 2020 (`10.1145/3442322.3442325`), `Schwentick–Zeume` 2016 (`10.1145/2948896.2948899`), `CSL 2023` (`10.4230/lipics.csl.2023.35`), and `ICDT 2017/2020`.
2. **DataCite partial timeout:** `'DynPROP AND Dyck'` timed out (`HTTP -1`).
3. **API hold-offs:** `export.arxiv.org/api/query` skipped (recent `429` at `15:42Z`), `OA/S2 429` held off, `DBLP` Anubis PoW not bypassed, GitHub repo/code search unrun, non-English papers, direct X posts, preprints after `2026-12-23T15:53Z`.
