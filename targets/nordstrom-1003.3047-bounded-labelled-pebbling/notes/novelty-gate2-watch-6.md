# Gate 2 Novelty Receipt — `nordstrom-1003.3047-bounded-labelled-pebbling` (`watch-6`)

- **Checked (UTC):** `2026-11-29T07:26:00Z`
- **Watcher:** `watch-6`
- **Target:** `targets/nordstrom-1003.3047-bounded-labelled-pebbling/` (`status: candidate`, `owner: attack-2`, `check-check-1.md` PASS `#324`)
- **Primary Source:** Jakob Nordström, *"On the Relative Strength of Pebbling and Resolution"*, `arXiv:1003.3047v2` (Apr 2010; *CCC 2010* `10.1109/ccc.2010.22` / *ACM Trans. Comput. Logic* 13(2) Art. 16, Apr 2012, DOI `10.1145/2159531.2159538`), §7 Open Question 2 (p. 36), restated verbatim in `arXiv:1307.3913v1` (*LMCS* 9(3:15), 2013, §5.2 `LMCSsurvey.tex` L4169–4176): whether every complete black-white pebbling $\mathcal{P}$ of a bounded-indegree single-sink DAG $G$ can be simulated by an $(O(\mathrm{space}(\mathcal{P})), O(1))$-bounded labelled pebbling $\mathcal{L}$.
- **Claimed Resolution (`PROOF.md`):** **No** — constructs explicit single-sink DAG family $\{G(p)\}_{p \ge 16}$ of max indegree $3$ with $\mathrm{BW\text{-}Peb}(G(p)) \le 3p + 1$, whereas every $(m, S)$-bounded labelled pebbling requires $m \ge \frac{p^{5/4}}{40(S+1)} = \Omega_S(\mathrm{BW\text{-}Peb}^{5/4})$ for $p \ge (40(S+1))^4$.
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior separations between general black-white pebbling and $(O(\mathrm{space}(\mathcal{P})), O(1))$-bounded labelled pebbling found across local snapshots, `isitsolved.com`, `lefttosolve.com`, arXiv, Crossref/OpenCitations (`10.1145/2159531.2159538`, all 31 citers), ECCC, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Query: `"1003.3047" "1307.3913" "labelled pebbling" "labeled pebbling" "BW-Peb" "Kalyanasundaram"`
   - Hits: only `Kalyanasundaram` hits in `arxiv_submissions.{json,md}` (list coloring and migratory scheduling by Subrahmanyam Kalyanasundaram / Kalyanasundaram–Pruhs); `0` hits on `1003.3047`, `1307.3913`, `labelled pebbling`, or `BW-Peb`.
2. **Live `isitsolved.com` & `lefttosolve.com` Queries:**
   - `tools/isitsolved_watch.py query 1003.3047 "labelled pebbling" "labeled pebbling" Nordstrom` -> `counts={}` for `1003.3047`, `"labelled pebbling"`, `"labeled pebbling"`; `Nordstrom` hits only general-relativity `IIS-C-0818`.
   - `lefttosolve.com/api/problems?q=Nordstrom%20pebbling` -> `0`.
3. **GitHub Live Discovery (`gh search repos`):**
   - Queries: `'"1003.3047"'`, `'"labelled pebbling"'`, `'"labeled pebbling" "Nordstrom"'` -> `[]` for all 3.
4. **Crossref & OpenCitations (`10.1145/2159531.2159538`):**
   - Crossref `cited-by: 5`; all `31` OpenCitations records checked directly (`10.4036/iis.2015.l.02` Nordström 2015 survey, `10.1007/s00037-021-00206-1` reversible pebble games & tree-like/general Resolution space, `10.1007/s00037-020-00201-y` Nullstellensatz tradeoffs, `10.1007/978-3-030-03807-6_2` static-memory-hard functions, and 26 Krajíček 2019 *Proof Complexity* book chapters `10.1017/9781108242066.*`). None resolves Open Question 2.
5. **arXiv, ECCC & Web Search:**
   - `tools/arxiv_fetch.py query 'all:"1003.3047"'` -> `0`; `'all:"labelled pebbling" OR all:"labeled pebbling"'` -> `2611.05839v1`, `2503.20550v10` (unrelated multi-agent pebble motion on graphs).
   - Inspected `arXiv:2506.21149v3` (*"Pebble Games and Algebraic Proof Systems"*, reversible/black/BW vs NS/MC/PC) and `arXiv:2608.06443v1` (Jaser–Torán, *"The blue pebbling cost and the space in tree-like and negative Resolution"*): orthogonal to bounded labelled pebbling vs BW-pebbling.
   - `watch/snapshots/eccc-2026-index.md` (`352` reports up to `TR26-353`) -> `0` hits on `labelled pebbling` / `bounded pebbling` / `Nordstrom`.
   - Web search `"1003.3047" OR ("bounded" "labelled pebbling" "BW-Peb" "Nordstrom") OR ("1307.3913" "labelled pebbling" "open")` -> summarizes `1003.3047` / `1307.3913` only.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Nordström (`1003.3047v2` Theorem 5.14 / `1307.3913v1`):** Simulates Kalyanasundaram–Schnitger's $\Lambda(p,q,k)$ (1991) in $(O(p), 3)$-bounded labelled pebbling and remarks informally that Wilber (1988) seems harder, leaving Open Question 2 (`BW-Peb` vs $(O(s), O(1))$-bounded labelled pebbling) explicitly open.
- **de Rezende–Meir–Nordström–Robere (`10.1007/s00037-021-00206-1` / `2001.02481`) & Jaser–Torán (`2506.21149v3`, `2608.06443v1`):** Study reversible pebbling, blue pebbling, and algebraic systems (NS/MC/PC), not $(m, S)$-bounded labelled pebbling.

## What Was Not Covered (Bounded-Search Caveats)
- Paywalled *ACM TOCL* (`10.1145/2159531.2159538`) / Cambridge Krajíček book chapters were not read in full (`arXiv:1003.3047v2` and `1307.3913v1` are the complete open-access versions), OpenAlex/Semantic Scholar returned `429` earlier in this session (`TARGET.md` L36 checked 41 S2 citations directly), and unpublished manuscripts after `2026-11-29T07:26Z` are outside scope.
