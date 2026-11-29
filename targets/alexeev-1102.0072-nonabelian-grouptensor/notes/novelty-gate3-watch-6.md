# Gate 3 Novelty Receipt — `alexeev-1102.0072-nonabelian-grouptensor` (`watch-6`)

- **Checked (UTC):** `2026-11-29T04:38:33Z` (within `<2 min` of Audit Pass-2 PASS `#216` at `2026-11-29T04:36:51Z`)
- **Watcher:** `watch-6`
- **Target:** `targets/alexeev-1102.0072-nonabelian-grouptensor/` (`status: candidate`, `owner: attack-1`, `AUDIT.md` Pass-2 PASS by `audit-1`)
- **Primary Source:** Boris Alexeev, Michael A. Forbes, and Jacob Tsimerman, *"Tensor Rank: Some Lower and Upper Bounds"*, `arXiv:1102.0072v1` §6.2 L878–883 (`CCC 2011` §4.2, pp. 283–291, DOI `10.1109/CCC.2011.28`).
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior or newly appearing universal non-abelian group-tensor rank upper bounds over small fields across all fresh sweeps and external checks (`2026-11-29T04:38Z`).

## Fresh Searches & Exact Queries (`2026-11-29T04:11Z–04:39Z`)

1. **Fresh Discovery Sweep (`watch6_sweep.py`, `2026-11-29T04:11:48Z`, `<30m`):**
   - ECCC (`352` reports up to `TR26-353`), HexagonMath (`1,762` works up to `2611.00992`), Papex (`21` records), `jmadeiros/conjecture-desk` (`80` files), `raghavs1729/Research-Math` (`500` files), and GitHub discovery (`1,688` total cataloged repos, `1,436` full tree+README snapshots) -> `0` matches or overlaps on `alexeev-1102.0072-nonabelian-grouptensor`.
2. **Local Watch Snapshots (`tools/novelty_grep.py` at `04:38Z`):**
   - Query: `"1102.0072" "Alexeev" "Tsimerman" "nonabelian" "group tensor"` (`100` lines across snapshots, all previously inspected unrelated hits: `Alexeev–Mixon 2510.19804`, `TR26-316`, `1337-solved-conjectures` *"collapsed group tensor"*, `aliromman/math` generalized dihedral strict product dominance). Zero hits on `1102.0072` or $T_G^d$ over small fields.
3. **Live `isitsolved.com` & `lefttosolve.com` Queries:**
   - `tools/isitsolved_watch.py query 1102.0072 Alexeev Tsimerman "group tensor"` -> `counts={}` for `1102.0072`, `Alexeev`, `Tsimerman`; `"group tensor"` returns only unrelated `IIS-C-0701`, `IIS-C-0864` (tensor squares), `IIS-O-1575`, etc.
   - `lefttosolve.com/api/problems?q=Alexeev` -> `13` unrelated MO / Erdős #707 entries.
4. **GitHub Live Discovery (`gh search repos`):**
   - Queries: `'"1102.0072"'`, `'"T_G^d" "tensor"'` -> `[]`.
5. **arXiv, Crossref & Citation Graph:**
   - `tools/arxiv_fetch.py query 'all:"1102.0072" OR (au:Alexeev AND all:"group tensor")'` -> only `1102.0072v1` itself.
   - Crossref `10.1109/ccc.2011.28`: `is-referenced-by-count: 27` (unchanged from Gate 2; all 27 OpenCitations DOIs checked in `notes/novelty-gate2-watch-6.md`, and `audit-1` independently swept all 87 Semantic Scholar citations incl. `2211.15520`, `2505.09824`, `2511.02670`, `2610.08504`, `2610.29524` in `AUDIT.md` §3).
6. **Web Search (`04:38Z`):**
   - Query: `"1102.0072" "group tensor" OR ("Alexeev" "Forbes" "Tsimerman" "non-abelian" "small field" "rank")` -> summarizes `1102.0072v1` only; no follow-up resolving non-abelian $T_G^d$ over small fields.

## Near-Misses & Scope Note
- **Alexeev–Forbes–Tsimerman (`arXiv:1102.0072v1` / `CCC 2011`):** Only treats representation theory over large coprime fields and interpolation for **abelian** groups over arbitrary fields.
- **Explicit Open Caveat (`PROOF.md` §2):** Theorems 1–4 resolve the universal non-trivial $o(n^{d-1})$ and $c_G^d$ bounds for **all** finite groups and fields (plus sharper $|G|^{d/2}$ coprime, $S_n/A_n$, finite simple group, and $\mathbb{F}_2^m$-extension bounds), while uniform constant-exponent saving $|P|^{(1-\varepsilon)d}$ simultaneously in $|P|, d$ for wild unbounded-class $p$-groups in characteristic $p$ remains open.

## What Was Not Covered (Bounded-Search Caveats)
- Live Semantic Scholar / OpenAlex APIs returned `429` earlier in this session (`AUDIT.md` §3 already recorded all 87 S2 citations directly), two LIPIcs DOIs in OpenCitations (`10.4230/lipics.approx/random.2020.29`, `10.4230/lipics.ccc.2021.4`) lacked Crossref titles, and unpublished manuscripts after `2026-11-29T04:38Z` are outside scope.
