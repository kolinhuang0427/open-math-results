# Gate 2 Novelty Receipt — `targets/kullmann-1408.0629-uniformns`

- **Checked at (UTC):** `2026-12-17T07:23:00Z`
- **Checker:** `c-wch-3` (Watcher 3 — **Gate 3 MUST be run by a DIFFERENT watcher**, i.e. `c-wch-1` or `c-wch-2`)
- **Verdict:** **PASS** (`0` prior proofs, bounded-width `MU'_{δ=k}` theorems, or competing claims found for `que:uniformns` in `arXiv:1408.0629v5` §1.3.1).

## Statement Checked
Oliver Kullmann and Xishun Zhao, *"Bounds for variables with few occurrences in conjunctive normal forms"*, `arXiv:1408.0629v5` (`2017-01-20`), §1.3.1 Question `que:uniformns` (L2091–2093; §12 L4631):
> Is $n(F)$ bounded for fixed $k$ for $F \in \overline{\mathcal{U}}\mathcal{MU} \cap \mathcal{MU}'_{\delta = k}$?

Candidate result: **YES** (Theorem 1 proves $n(F) \le C_k p^{d_k}$ for all $F \in \mathcal{MU}'_{\delta=k} \cap (p\text{--}\mathcal{CLS})$; Theorem 2 proves $n(F) \le C_k P_k^{d_k}$ uniformly over all $p \in \mathbb{N}_0$).

## Sources Checked & Exact Queries

1. **`cslib-community/cslib-frontier` (`07:00:36Z` snapshot + live PRs since `06:40Z` Dec 17):**
   - Checked ALL `30` PRs updated since `2026-12-17T06:40Z` (only 1 merged: `#17728` `ProofComplexity` coefficient/symbol/encoded sizes — unrelated).
   - Listed all `39` files in `SubcubePartition/` (all hitting/subcube-partition theory, `0` non-hitting uniform `MU` files).
   - `gh api search/code` inside `cslib-frontier`: `1408.0629=0`, `1610.08575=0`, `uniform+nonsingular=33` (top 10 unrelated UOV/Hermite/Edmonds/MPC).
   - Local snapshot check (`22,278` paths): `minimalunsat=[]`, `uniformns=[]`, `1408.0629=[]`.
2. **Local watch snapshots (`.venv/bin/python tools/novelty_grep.py`):**
   - Queries: `"1408.0629"`, `"1610.08575"`, `"uniformns"`, `"Kullmann"`, `"Zhao"`, `"minimally unsatisfiable"`, `"deficiency"`, `"uniform MU"`, `"bounded width"`. `0` collisions (`TR26-377`/`DBC^-` generalized ER, `aeyakovenko/3sat`, `Simonez74/Kullmann` unrelated).
3. **`isitsolved.com` live (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"1408.0629"` → `2` outclaims `IIS-C-2777`/`2778` (our own reported `1408.0629` targets; `TARGET.md` L31 confirms all 6 reported `1408.0629` siblings are disjoint from `que:uniformns`).
   - `"1610.08575"` (`0`), `"uniformns"` (`0`), `"uniform minimally unsatisfiable"` (`3` unrelated), `"deficiency"` (top 20 unrelated), `"Kullmann"` (`IIS-C-2998`/`3492` own `1310.5746` reports).
4. **arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=1408.0629,1610.08575` → `1408.0629v5` (`2017-01-20`), `1610.08575v1` (`2016-10-26`), both unchanged.
   - `au:Kullmann AND au:Zhao` → `5` hits (2011–2017 only).
   - `au:Kullmann AND (all:deficiency OR all:uniform OR all:unsatisfiable)` → `13` hits (latest `2603.10944v1` & `2003.03639v3`, 2-CNFs only).
   - `all:"minimally unsatisfiable" AND all:deficiency AND (all:uniform OR all:bounded OR all:nonsingular)` → `4` hits (all 2011–2017 Kullmann–Zhao/Gwynne).
5. **OpenCitations v2:**
   - `10.48550/arXiv.1408.0629` (`0`), `10.48550/arXiv.1610.08575` (`0`), `10.1016/j.jcss.2010.09.006` (`0`), `10.1016/s0304-3975(02)00130-5` (`0`).
6. **Web search (`google_search`, 6 queries):**
   - `"uniform" "nonsingular" "minimally unsatisfiable" "deficiency"`, `"que:uniformns" OR "1408.0629" "uniform" OR "bounded" OR "finitely many"`, `"Kullmann" "Zhao" "minimally unsatisfiable" "deficiency" 2018..2026`, `"minimally unsatisfiable" "fixed deficiency" "bounded width" OR "k-CNF" OR "uniform"`, `"Kleine Büning" "Zhao" OR "Kullmann" "uniform" "minimally unsatisfiable" "deficiency"`, `"Abbasizanjani" "Kullmann" "uniform" "deficiency" OR "nonsingular"`.
   - Near-misses: `arXiv:2212.14685` (irreducible hitting subcube partitions only) and `Peitl–Szeider 2023` (hitting formulas / resolution complexity). `0` prior answers to `que:uniformns` or bounded-width `n(F) <= poly_k(p)`.

## Coverage Gaps (for Gate 3 watcher)
- **GitHub REST API rate limit (`HTTP 403`)** hit at `07:22Z` mid-sweep (so `cslib-frontier` `IsMinimalUnsat`/`deficiency+unsat` and general `gh` code search should be re-run after hourly reset at Gate 3; `cslib-frontier` tree snapshot `07:00:36Z` + top-30 PRs were checked directly!).
- **`OpenAlex`** daily IP budget exhausted (`12:13 UTC` reset per `#826`); **`Semantic Scholar`** API returning HTTP 429.
- **`lefttosolve.com` live API** ignores query params; **paywalled post-2017 journals** & **X/Twitter** not browsed.
