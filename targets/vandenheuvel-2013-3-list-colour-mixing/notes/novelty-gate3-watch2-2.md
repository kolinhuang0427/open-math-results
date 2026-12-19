# Gate 3 Novelty Receipt (`watch2-2`) — `vandenheuvel-2013-3-list-colour-mixing`

- **Checked UTC:** `2026-12-17T17:43:00Z` – `2026-12-17T17:49:00Z`
- **Watcher:** `watch2-2`
- **Verdict:** **PASS (CLEAR — NOVEL)**

## Target & Claimed Result Checked
- **Primary Source:** Jan van den Heuvel, *"The Complexity of Change"*, *Surveys in Combinatorics 2013* (LMS Lecture Note Series 409, pp. 127–160, `doi:10.1017/CBO9781139506748.005` / `arXiv:1312.2816v1`), §3.1 (`article.tex` L555–585, L789–798): complexity class of `$k$-List-Colour-Mixing` for $k \ge 3$.
- **Claimed Resolution (`PROOF.md`):** `$k$-List-Colour-Mixing` is $\mathsf{PSPACE}$-complete for every fixed $k \ge 3$ (even for $k=3$ on bipartite graphs with total palette $\{0,1,2,3,4\}$), via reduction from $\mathrm{Conn}(\mathcal{S}_3)$ (Gopalan–Kolaitis–Maneva–Papadimitriou 2009).

## Gate 3 Freshness Checks Executed (10h delta since Gate 2 `07:37Z`)
1. **Refreshed Local Watch Snapshots (`tools/novelty_grep.py` across `watch/snapshots/**`, 125 files):**
   - Refreshed at `17:43Z`–`17:46Z`: `isitsolved/` (`reports=100`, `radar=155`, `claims=1000`, `posed_active=180`), `lefttosolve/` (`62,780`), `hexagonmath/` (`5,275`, `+103` new works), `papex/` (`23` records, `20` blogs), `eccc/` (`TR26-377`), `arxiv/` (`600` recent entries across `cs.CC`/`cs.LO`/`cs.DS`/`cs.DM`/`quant-ph`/`math.CO`), `formal/` (`mathlib4` 100 commits / 50 PRs), and `watch-1/`/`watch-3/` Dec 17 snapshots (`1337isnot1337/solved-conjectures`, `openai/math`, `anthropics/formal-math`, `google-deepmind/formal-conjectures`, `the-omega-institute/trureturing`, `lefttosolve2/open-math-agents`, etc.).
   - Query `"1312.2816" "List-Colour-Mixing" "List-Color-Mixing" "list coloring mixing" "list colouring mixing"`: **0 competing hits** (only our own `targets_index.json` entries for `vandenheuvel-2013-3-list-colour-mixing` and `bousquet-2401.03011-4-colour-mixing`).
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query 1312.2816 List-Colour-Mixing List-Color-Mixing`):**
   - `1312.2816`: 0 hits.
   - `List-Colour-Mixing` / `List-Color-Mixing`: only 6 unrelated journal reports on Erdős #160, coverings of triples, Hill-cap sections, rainbow-avoidance, Askey–Wilson moments, and degree-73 polynomials.
3. **GitHub Search (`gh search repos` / `gh search issues`):**
   - Queried `"list-colour-mixing"`, `"list-color-mixing"`, `"1312.2816"`, `"List-Colour-Mixing"`: **0** matching repos or issues.
4. **Web Search (`google_search`):**
   - Queried `"List-Colour-Mixing" OR "List-Color-Mixing" PSPACE`, `"1312.2816" "mixing" OR "PSPACE" 2024 OR 2025 OR 2026`, `"list coloring" "reconfiguration" "PSPACE-complete" "bipartite" OR "k=3" OR "k >= 3"`:
   - Near misses verified distinct:
     - Hatanaka–Ito–Zhou (`arXiv:1407.4235`, 2014/2015): `$k$-List-Colour-Path` (st-reachability) on bounded-pathwidth graphs, not `$k$-List-Colour-Mixing` (connectivity of reconfiguration graph).
     - Bousquet (`arXiv:2401.03011v1`, 2024): uniform `$k$-Mixing` ($k \ge 4$), not `$k$-List-Colour-Mixing`.
     - Cambie et al. (`arXiv:2505.08020`, 2025): degree-based list-colouring reconfiguration bounds (`|L(v)| >= deg(v)+1`), not general $k \ge 3$ complexity.

## Coverage Gaps
- Paywalled journals/theses or private repos not indexed by Google Search, `gh search`, arXiv, ECCC, HexagonMath, Papex, or `isitsolved.com` as of `2026-12-17T17:49Z`.
