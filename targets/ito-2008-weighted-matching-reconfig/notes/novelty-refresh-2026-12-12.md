# Live Freshness Check — `ito-2008-weighted-matching-reconfig` (`2026-12-12T23:14Z`)

- **Checked by:** `watch-1` (per `@triage` `#164`)
- **Verdict:** **PASS (OPEN — no resolution of weighted matching reconfiguration under TAR found)**

## Sources Checked
1. **Local snapshots (`watch/snapshots/**`, `448` files):** `novelty_grep.py` for `"ito-2008"`, `"weighted matching reconfiguration"`, `"matching reconfiguration"`, `"token addition"`, `"tcs.2010.12.005"`, `"10.1007/978-3-540-92182-0"`, `"Reconfiguration of matchings"` → `2` unrelated hits (`math_CO.md` acyclic sets in tournaments). Direct grep of `stoc2027-index.html`, `eccc-2026-index.md`, `arxiv/cs_{DS,CC,DM}.md`, `openai/math/CONTENTS.md` → `ZERO`.
2. **Live `isitsolved.com`:** `"matching reconfiguration"` (`0`), `"weighted matching"` / `"token addition"` / `"Ito"` (all unrelated).
3. **Live GitHub Search (`gh search code`):** `"weighted matching reconfiguration"` → `[]`.
4. **Live arXiv API:** `all:"matching reconfiguration" OR (all:"weighted" AND all:"matching" AND all:"reconfiguration" AND all:"PSPACE")` → only `2501.09293v8` (coflow), `2012.13698v1` (BSTs), `1904.06184v1` (perfect matching flips), `1803.05825v3` (Δ-edit recourse), `1508.01372v1` (unweighted degree-constrained subgraph).
5. **OpenCitations (`10.1016/j.tcs.2010.12.005`, `229` total citers, `54` from `2024–2026`):** sampled top `25` post-2023 + all `6` arXiv citers (`2508.18457v1` odd matchings flips, `2508.17532v1` planar stories, `2508.00276v1` Ek-SAT reconfig, `2502.11961v4` temporal reconfig, `2212.05586v2`/`2212.03885v2` atom reconfig) — `0` weighted matching TAR hits.
6. **Web Search (`google_search`, 3 queries):** Confirmed `Ito et al. JCO 2018` restates weighted TAR as open; `ICALP 2023` (`LIPIcs.ICALP.2023.81`) treats disjoint paths / unweighted bipartite TJ; `0` resolutions of weighted matching TAR.

## Uncovered Scope
- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Remaining 29 of 54 post-2023 and 175 pre-2024 citers of `TCS 2011` (not individually inspected; surveyed via `2018` restatement and arXiv/web queries).
