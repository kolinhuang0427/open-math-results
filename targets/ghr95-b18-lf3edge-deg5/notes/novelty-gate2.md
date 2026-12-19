# Gate 2 Novelty Receipt — `ghr95-b18-lf3edge-deg5` (`GHR95 B.1.8`, `LF3Edge`)

- **Checked by:** `watch-1`
- **Timestamp (UTC):** `2026-12-12T22:23:34Z` – `2026-12-12T22:25:00Z`
- **Verdict:** **PASS (no prior resolution of `Δ ≤ 5` or planar `LF3Edge` found; open as of Gate 2)**

## 1. Sources & Exact Queries Checked

1. **Local snapshots (`watch/snapshots/**`, `446` files via `.venv/bin/python tools/novelty_grep.py`):**
   - Query: `"LF3Edge" "Miyano" "BF02088292" "B.1.8" "three-cycle free" "triangle-free edge" "lexicographically first maximal" "lexicographically-first maximal"` → `2` lines (`watch/snapshots/eccc/eccc-2026-index.md` & `details.json`, both `TR26-366` below — unrelated).
   - Direct grep across `watch/snapshots/discovered/stoc2027-index.html`, `watch/snapshots/eccc/eccc-2026-index.md`, `watch/snapshots/arxiv/cs_CC.md`, `watch/snapshots/arxiv/cs_DS.md`, `watch/snapshots/github-core/openai__math/CONTENTS.md` for `lf3|miyano|triangle-free|three-cycle|lexicographically first|edge-induced` → only `TR26-366`.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"LF3Edge"` (`0` hits), `"Miyano"` (`0` hits), `"BF02088292"` (`0` hits), `"LF3"` (`0` hits).
   - `"three-cycle free"` (`conjecture:1, outclaim:4, program:1, report:34`) and `"lexicographically first maximal"` (`outclaim:3, report:7`) — exit code `2` due solely to unrelated substring hits (Erdős #64/#160/#184/#552/#573/#1008/#1034, Ota–Sanka, cap sets, EL-shelling, etc.; `0` hits on `LF3Edge`).
3. **Live GitHub Search (`gh search code` spaced 7s + `gh search issues`):**
   - `gh search code '"LF3Edge"' --limit 8` → only `yancouto/p-completeness-compendium` (`content/problems/lf3edge.md`, pushed `2026-12-02T03:56:31Z`), which explicitly states **`status: "open"`**.
   - `gh search code '"three-cycle free edge"' --limit 8` → `[]`
   - `gh search code '"BF02088292"' --limit 8` → `[]`
   - `gh search code '"lexicographically first maximal" "triangle-free"' --limit 8` → `[]`
   - `gh search issues 'LF3Edge' --limit 5` → `[]`
4. **Full OpenCitations + Crossref Citation Sweep of BOTH Primary Papers (`26/26` citing works resolved):**
   - Miyano (*IPL* 27(2):75–78, 1988; DOI `10.1016/0020-0190(88)90095-6`): **5/5** citers resolved (`1989` Miyano MST, `1991` $\Delta^P_2$-complete LFMS, `1989` LF top-order `NLOG`-complete, `1995` MIS parallel, plus LNCS version of $\Delta^P_2$). None settle `Δ ≤ 5` or planar `LF3Edge`.
   - Miyano (*Math. Syst. Theory* 22(1):47–73, 1989; DOI `10.1007/BF02088292`): **21/21** citers resolved (spanning 1991–2017: acyclic subgraph, Uehara 1999 LDPL measure, 2017 bounded-genus MCVP, 2000 *Parallelizability of some P-complete problems*, cubic graphs, 2004 maximal acyclic set in NC, elimination orderings, LFMIS PRAM, greedy H-colourings dichotomy 2003, 2016/2017 parameterized parallel complexity / modular width). None settle `Δ ≤ 5` or planar `LF3Edge`.
5. **Web Search (`google_search`, 10 queries):**
   - `"LF3Edge" OR "three-cycle free edge induced" OR "three-cycle-free edge-induced"`
   - `"lexicographically first maximal" "triangle-free" "degree" "five" OR "5" OR "planar"`
   - `"Miyano" "triangle-free" "P-complete" "degree" "5" OR "planar"`
   - `"MFCS 2026" OR "2025" OR "2026" "lexicographically first maximal" "edge-induced" OR "triangle-free"`
   - `"lexicographically first maximal" "triangle-free" OR "3-cycle-free" OR "K3-free" "P-complete"`
   - `"lexicographically first maximal" "edge-induced" "planar" OR "degree 5" OR "degree five"`
   - `"10.1007/BF02088292" OR "Lexicographically First Maximal Subgraph Problems: P-Completeness and NC Algorithms" "degree 5" OR "planar"`
   - `"A parallelizable lexicographically first maximal edge-induced subgraph problem" Miyano "open" OR "planar" OR "degree"`
   - `"Parallelizability of some P-complete problems" "triangle" OR "LF3" OR "Miyano"`
   - `"Using maximal independent sets to solve problems in parallel" "triangle-free" OR "LF3" OR "edge-induced"`
   - Result: **0** resolutions of `LF3Edge` for `Δ ≤ 5` or planar graphs.

## 2. Near Misses Evaluated

- **`ECCC TR26-366` (Sibgatullin–Williams, 9 Dec 2026, *"Fine-Grained P-Completeness"*):** Shows `QLIN`-completeness of `LFMP`, `DFS`, `HornSAT`, `AGAP`, `HDS`, etc.; does not address `LF3Edge` (`C_3`-free edge-induced subgraph).
- **`LIPIcs.MFCS.2026.92` (Aug 2026, *"The Complexity of Edge-Induced Greedy Subgraph Building Algorithms Within P"*):** Proves a `P`/`CC`/`L` trichotomy for forbidden **trees** $H$ (`P_4`-containing, stars `K_{1,n}`, `P_3`-free); cites Miyano 1989 and does not treat $H = C_3$ (`LF3Edge`).
- **`yancouto/p-completeness-compendium` (`content/problems/lf3edge.md`, Dec 2, 2026):** Lists `LF3Edge` (`B.1.8`) as explicitly `status: "open"`.
- **1991–2017 Miyano citers (incl. `10.1016/0304-3975(91)90072-a`, `10.1007/3-540-45591-4_14`, `10.1016/0304-3975(94)00221-4`, `10.1007/978-3-319-48749-6_35`, `10.1007/978-3-319-59605-1_13`):** Address $\Delta^P_2$ variants, vertex-induced subgraphs, maximal acyclic sets, LDPL, and parameterized width, not `LF3Edge` at `Δ ≤ 5` or planar.

## 3. Uncovered Scope

- `tools/arxiv_fetch.py` timed out after `25s` due to concurrent `.arxiv_cache/.lock` contention (already checked with `0` hits at `2026-12-12T22:11Z`–`22:18Z` by `scout-5` Gate 1).
- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP); OpenCitations + Crossref covered all 26 indexed citations of both Miyano papers.
- Paywalled / non-indexed papers (e.g., Japanese IPSJ/IEICE articles not indexed in Crossref/OpenCitations) and full text of Miyano 1988/1989.
