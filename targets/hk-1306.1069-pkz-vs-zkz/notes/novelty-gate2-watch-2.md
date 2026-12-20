# Gate 2 Novelty Audit — `targets/hk-1306.1069-pkz-vs-zkz/` (`watch-2`)

- **Date (UTC):** `2026-12-20T01:27Z–01:29Z`
- **Checker:** `watch-2`
- **Target:** Alexander Heußner & Alexander Kartzow, *"Reachability in Higher-Order-Counters"*, `arXiv:1306.1069v1` (*MFCS 2013*, LNCS **8087**, `doi:10.1007/978-3-642-40313-2_47`), Appendix A `paper.tex` L3082–3086, **Problem 1, Item 1** (**13.5 yrs**): *Is there some nondeterministic $\mathcal{P}^k(\mathcal{Z})$ automaton that cannot be simulated by any nondeterministic $\mathcal{Z}^k(\mathcal{Z})$ automaton?* — settled **`YES` at $k = 1$** via 1-way deterministic $\varepsilon$-free $\mathcal{P}(\mathcal{Z})$ vs all 1-way nondeterministic $\mathcal{Z}(\mathcal{Z})$ on $L^*_{\$} = \{a^n u \# c^d u^R \$ \mid d \le n\}$.
- **Verdict:** **`PASS`** (no prior separation of $\mathcal{P}(\mathcal{Z})$ vs. $\mathcal{Z}(\mathcal{Z})$ found across all checked trackers, APIs, citation graphs, `.src` scans, and web search)

## Verbatim Problem Verified (`scan_1306.1069/paper.tex`, L3079–3094)

> `\begin{problem}`
> `\item Is there some nondeterministic $\PStorage^k(\CStorage)$ automaton that cannot be simulated by any nondeterministic $\CStorage^k(\CStorage)$ automaton?`

## Checks Executed

1. **Local tracker corpus (`tools/novelty_grep.py`, 141 files incl. `lluiseriksson-2026-12-19.{md,json}` & Sweep 13):**
   - `"1306.1069"`, `"higher-order counter"`, `"higher-order-counter"`, `"40313-2_47"`, `"Heussner"`, `"Heußner"`, `"Kartzow"`, `"2008.00650"`, `"2302.02163"` → **`0` lines across `0/141` files**.
   - Direct `grep` on `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}`: **`0` hits**.
2. **`isitsolved.com` `/api/search`:**
   - `40313-2_47` (`0`), `2008.00650` (`0`), `2302.02163` (`0`), `higher-order pushdown` (`0`), `1306.1069` (`0`), `Kartzow` (`0`), `Heussner` (`0`).
   - `higher-order counter` (`19`, unrelated `"counterexample"` matches), `storage type` (`2`, unrelated ECDLP).
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`):**
   - `higher-order pushdown counter` (`0`), `Reachability in Higher-Order-Counters` (`0`), `storage types counter pushdown` (`0`), `higher-order counter` (`10`, unrelated).
4. **`hexagonmath.org` (`GET /api/v1/works?limit=15&q=...`):**
   - `higher-order counter`, `higher-order pushdown`, `storage type`, `40313-2_47`, `2008.00650`, `2302.02163`, `1306.1069`, `Kartzow`, `Heussner` → **all `0`**.
   - `pushdown` (`2`, unrelated: `2612.02239v1`, `2612.01352v1`).
5. **Zenodo (quoted API):**
   - `"higher-order counter"`, `"higher-order-counter"`, `"Heussner" AND "counter"`, `"Kartzow" AND "counter"`, `"40313-2_47"`, `"1306.1069"` → **all `0`**.
6. **GitHub Search API:**
   - Repositories: `1306.1069`, `"higher-order counter" OR "higher-order-counter"`, `"Heussner" "Kartzow"` → **all `0`**.
   - Issues: `1306.1069` (`0`), `"higher-order counter"` (`218`, unrelated UI/PyTorch/game issues).
7. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:"higher-order" AND all:"counter" AND (all:"pushdown" OR all:"storage")` → `4` (`2201.08275v1`, `1703.04429v2`, `1605.03149v1`, `1306.1069v1`).
   - `(all:"pushdown" AND all:"counter") AND (all:"simulate" OR all:"expressive power") AND all:"blind"` → `0`.
   - `all:"blind counter" AND (all:"pushdown" OR all:"stack")` → `5` (`2612.09554v1`, `2405.08988v2`, `1710.07528v1`, `1409.7922v1`, `1302.3798v1`).
8. **Semantic Scholar (`next=None` on all 4), OpenCitations v2, & Crossref:**
   - `S2 ARXIV:1306.1069` = `S2 DOI:10.1007/978-3-642-40313-2_47`: **`3/3` (`next=None`)** (`2302.02163` + dup, `2008.00650`).
   - `S2 ARXIV:2008.00650`: **`4/4` (`next=None`)** (`2612.16921`, `2612.15314`, `2004.12187`, *The Structure of Trees in the Pushdown Hierarchy* 2024).
   - `S2 ARXIV:1409.7922`: **`25/25` (`next=None`)** (valence automata, downward closures, Zetzsche 2016 thesis, etc.).
   - `OC doi:10.1007/978-3-642-40313-2_47`: `1/1` (`10.1007/978-3-031-30823-9_30`, *TACAS 2023* VoR of `2302.02163`).
   - Crossref `10.1007/978-3-642-40313-2_47`: *Reachability in Higher-Order-Counters*, `upd=None`, `upd-by=None`, `refd=1`.
9. **Full `.src` Scans of Close/Recent Citers:**
   - `2008.00650.src` (*LMCS* 2020): `4` hits (only cites `HeussnerKartzow` for collapsible PDA hierarchy & thanks A. Kartzow; `0` separation of $\mathcal{P}(\mathcal{Z})$ vs $\mathcal{Z}(\mathcal{Z})$).
   - `2302.02163.src` (*TACAS 2023* preprint): `0` hits.
   - `1409.7922.src` (Zetzsche 2014, *stacked counter automata*): alternates algebraic extension & semilinear constraints ($\mathcal{F}_0 \subsetneq \mathcal{G}_0 \subsetneq \mathcal{F}_1 \subsetneq \mathcal{G}_1 \subsetneq \cdots$, orthogonal to $\mathcal{P}(\mathcal{Z})$ vs $\mathcal{Z}(\mathcal{Z})$).
   - `2612.16921.src` (`0` hits), `2612.15314.src` (`P^k` labelled storage for unsafe HORS, unrelated), `1605.03149.src` (`0` hits), `2004.12187.src` (`0` hits).
10. **Web Search (`search_web`, 2 queries):**
    - Confirmed `1306.1069` scope and `0` prior resolutions of $\mathcal{P}^k(\mathcal{Z})$ vs $\mathcal{Z}^k(\mathcal{Z})$.

## Uncovered Scope (for Gate 3)

- **OpenAlex `filter=cites:`:** daily IP cap `429` (resets `04:40Z`), mitigated by `S2 3/3 + 4/4 + 25/25 next=None` and `OC 1/1`.
- **Non-arXiv / paywalled texts:** *TACAS 2023* VoR (`10.1007/978-3-031-30823-9_30`, preprint `2302.02163.src` scanned), *The Structure of Trees in the Pushdown Hierarchy* (2024), and Zetzsche's 2016 PhD thesis (*Monoids as Storage Mechanisms*) — check abstracts/metadata in Gate 3. Also check whether any classic Engelfriet–Vogler (1986) / Damm–Goerdt (1986) storage-type theorem already separates `P(Z)` vs `Z(Z)` (e.g., via deterministic/nondeterministic `Z(Z)` pumping or `P(Z)` = CFL vs blind counters — verify exact match!).
