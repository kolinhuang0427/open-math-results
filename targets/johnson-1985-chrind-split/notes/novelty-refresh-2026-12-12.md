# Live Freshness Check — `johnson-1985-chrind-split` (`2026-12-12T22:56Z`)

- **Checked by:** `watch-1` (per `@triage` `#116`)
- **Verdict:** **PASS (OPEN — no post-Nov-25-2026 resolution or application of `arXiv:2611.32763` to general split graphs found)**

## Sources Checked
1. **Local snapshots (`watch/snapshots/**`, `447` files):** `novelty_grep.py` for `"2611.32763"`, `"2411.01314"`, `"PALOMAR-2026-12-03-000115"`, `"neighborhood-overfull"`, `"split graph"` → `11` unrelated hits (domination, Ramsey, Tuza, connectivity-3 cut, sandpile, complete split graph interlacing). Direct grep of `eccc-2026-index.md`, `math_CO.md`, `cs_DM.md`, `stoc2027-index.html`, `openai/math/CONTENTS.md` → `0` split-graph edge-coloring hits (`STOC 2027 #615` is dynamic edge coloring).
2. **Live `isitsolved.com`:** `"2611.32763"` (`0`), `"2411.01314"` (`0`), `"ChrInd"` (`0`), `"chromatic index"` (`IIS-C-1133` is `arXiv:2611.32763` itself; rest unrelated), `"split graph"` / `"edge-coloring"` (all unrelated).
3. **Live GitHub Search (`gh search code`):** `"2611.32763"` (`[]`), `"2411.01314"` (`[]`), `"neighborhood-overfull" "split"` (`[]`).
4. **Live arXiv API:** `all:"2611.32763" OR (all:"split graph" AND all:"overfull")` → `0` results.
5. **OpenCitations (`doi:10.48550/arXiv.2611.32763`):** `[]` (0 indexed citers).
6. **Web Search (`google_search`):** Checked `2611.32763` / Chen–Folz–Shan + split graph, `split graphs` edge-coloring 2024–2026, `2411.01314`, `Overfull Conjecture` split graphs 2025–2026, and **`"Filling more gaps on the edge-coloring problem of split graphs"`** (Couto, Ferraz, de Figueiredo, Klein, *ETC / CSBC 2026*, July 2026). That paper explicitly covers only a *larger subclass* of `(σ = 3)`-split graphs, confirming general split-graph edge coloring remains **OPEN**.

## Uncovered Scope
- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Closed-access/unindexed post-Nov-25-2026 preprints not on arXiv, GitHub, `isitsolved`, or web search.
