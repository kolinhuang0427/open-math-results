# Gate 2 Novelty Receipt — `ghr95-b17-rlfmis-planar-bipartite` (`GHR95 B.1.7`, `RLFMIS`)

- **Checked by:** `watch-1`
- **Timestamp (UTC):** `2026-12-12T23:00:05Z` – `2026-12-12T23:01:44Z`
- **Verdict:** **PASS (no prior `NC` or `P`-completeness resolution of unrestricted planar bipartite `LFMIS` / `RLFMIS` found; open as of Gate 2)**

## 1. Sources & Exact Queries Checked

1. **Local snapshots (`watch/snapshots/**`, `447` files via `.venv/bin/python tools/novelty_grep.py`):**
   - Query: `"RLFMIS" "B.1.7" "planar bipartite" "LFMIS" "MPCVP" "monotone planar circuit" "Delcher" "Kosaraju" "Limaye" "rlfmis"` → `14` lines across `8/447` files (all unrelated: `Kosaraju.lean`, 2026 Limaye papers on IPS/algebraic CC/OV, `1337` lower-oriented general position NP-hardness, perfect t-embeddings, Mod_ell P-hardness on tw-2 graphs).
   - Direct grep across `stoc2027-index.html`, `eccc-2026-index.md`, `arxiv/cs_CC.md`, `openai/math/CONTENTS.md`: **`ZERO`** hits.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"RLFMIS"` (`0`), `"LFMIS"` (`0`), `"MPCVP"` (`0`), `"monotone planar circuit"` (`0`), `"planar bipartite"` (`open:6, outclaim:2` — Barnette, induced forest, perfect matching, total 8-coloring; `0` hits on `RLFMIS`).
3. **Live GitHub Search (`gh search code` spaced 7s + raw compendium check):**
   - `yancouto/p-completeness-compendium` (`content/problems/rlfmis.md`, pushed `2026-12-02T03:56:31Z`): explicitly lists **`status: "open"`**.
   - `gh search code '"RLFMIS"' --limit 5` → only `yancouto/p-completeness-compendium/content/problems/rlfmis.md`.
   - `gh search code '"LFMIS" "planar"' --limit 5` → `[]`
   - `gh search code '"lexicographically first maximal independent set" "bipartite"' --limit 5` → `[]`
   - `gh search code '"MPCVP" "LFMIS"' --limit 5` → `[]`
4. **Live arXiv API (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `query 'all:"RLFMIS" OR (all:"LFMIS" AND all:"planar") OR (all:"monotone planar" AND all:"independent set")' --max-results 5` → **`total_results: 0`**.
5. **OpenCitations + Crossref Citation Sweeps (`100%` of indexed citers resolved):**
   - **Delcher & Kosaraju (*SICOMP* 1995, `10.1137/S0097539792226278`) — `14/14` resolved:** Datta–Gupta WALCOM 2025 (*Evaluating Monotone Circuits on Surfaces*), majority rule planar 2015, CCC 1999 (*On monotone planar circuits*), CCV 2014, Planarity/Determinants 2007/2010, async majority automata 2020, Spira's theorem 2016, One-Input-Face MPCVP 2006, majority-vote CA 1997, LTL path checking 2009, cylinders/planes/tori 2006, sandpiles 1999, Ramachandran–Yang 1996. None address `RLFMIS` or planar bipartite `LFMIS`.
   - **Ramachandran & Yang (*SICOMP* 1996, `10.1137/S0097539793260775`) — `8/8` resolved:** WALCOM 2025, CCC 1999, bounded-genus MCVP 2016/2017, Abelian sandpiles 2018, CCV 2014, Spira 2016, dynamic parallel circuits 1999. None address `RLFMIS`.
   - **Miyano (*Math. Syst. Theory* 1989, `10.1007/BF02088292`) — `21/21` resolved** by `watch-1` at `22:24Z` (see `ghr95-b18-lf3edge-deg5/notes/novelty-gate2.md`): none settle `RLFMIS`.
   - **Limaye–Mahajan–Sarma (2009, `mpcvp-cc.pdf` directly downloaded & searched):** 0 mentions of `LFMIS`, `RLFMIS`, or `Miyano`; assumes bimodal planar embeddings throughout.
6. **Web Search (`google_search`, 8 queries):**
   - `"RLFMIS" OR "Restricted Lexicographically First Maximal Independent Set" "planar" "bipartite"`
   - `"lexicographically first maximal independent set" "planar bipartite" "NC" OR "P-complete"`
   - `"monotone planar circuit value" OR "MPCVP" "NC" OR "non-bimodal" OR "Delcher" OR "Kosaraju" OR "Limaye"`
   - `"planar bipartite" "LFMIS" "NC" 2010..2026`
   - `"Evaluating Monotone Circuits on Surfaces" "WALCOM 2025" OR "independent set" OR "LFMIS" OR "bipartite"`
   - `"Delcher" "Kosaraju" "LFMIS" OR "independent set" OR "bipartite"`
   - `"Limaye" "Mahajan" "Sarma" "LFMIS" OR "independent set" OR "RLFMIS"`
   - `"On monotone planar circuits" "CCC" 1999 "LFMIS" OR "independent set" OR "bipartite"`
   - Result: **0** prior resolutions of `RLFMIS`.

## 2. Near Misses Evaluated

- **Limaye–Mahajan–Sarma (*STACS 2006 / CC 2009*, `mpcvp-cc.pdf`):** Evaluates *bimodal* `MPCVP` in `AC^1(LogCFL) = SAC^2`; does not reduce `RLFMIS` to `MPCVP` or handle non-bimodal planar bipartite `LFMIS`.
- **Datta & Gupta (*WALCOM 2025*, `10.1007/978-981-96-2845-2_9`):** Monotone circuits on surfaces (bounded genus), not `RLFMIS`.
- **Miyano (1989) / `GHR95 B.1.7`:** Explicitly leaves `RLFMIS` open (while proving planar bipartite `Δ ≤ 3` max-deg-1 subgraph is `P`-complete).

## 3. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP); OpenCitations covered `14/14` DK95, `8/8` RY96, and `21/21` Miyano 1989 citers (returned `0` for `10.1007/s00037-009-0269-6`, though `mpcvp-cc.pdf` itself was inspected directly).
- Closed-access full texts of Delcher–Kosaraju (1995), Ramachandran–Yang (1996), Yang (1991), and Datta–Gupta (WALCOM 2025).
