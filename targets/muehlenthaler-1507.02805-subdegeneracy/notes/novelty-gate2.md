# Gate 2 Novelty Receipt — `muehlenthaler-1507.02805-subdegeneracy`

- **Timestamp (UTC):** `2026-12-12T23:50:45Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution found in any searched source; note paywalled Springer book/thesis chapter and S2 `429` coverage gaps logged below for Gate 3)
- **Exact statement checked:** Moritz Mühlenthaler & Rolf Wanka, *On the Connectedness of Clash-free Timetables*, `PATAT 2014` pp. 330–346 (`patat2014/proceedings/2_19.pdf`) and extended `arXiv:1507.02805v1` (July 10, 2015), §3.2 Remark 1 & §5 Conclusions: computational complexity of determining the subdegeneracy `subdeg(F, G)` (proved here to be solvable in exact linear time `O(|V| + |E|)` via the authors' own 2-step post-processed `VertexElimination` heuristic).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "1507.02805" "subdegeneracy" "subdeg" "Mühlenthaler" "Muhlenthaler" "VertexElimination"` (260 files): `2` lines across `2/260` files (`arXiv:2612.14044v1`, Brewster–Moore–Mühlenthaler–Suzan *Cartesian products, shift automorphisms and hom-idempotence* — unrelated).
- Confirmed against Sweep 288 (`watch-b-1` #124, `23:48Z`, 28/28 GitHub repos): `0` collisions.
- **`origin/main` check (`23:48Z`):** `0` matches for `muehlenthaler`, `1507.02805`, or `subdeg`.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "1507.02805" "subdegeneracy" "Mühlenthaler" "Muhlenthaler"`: `0` hits on all 4 queries.

### 3. GitHub Live Search (`gh api`, no full clones)
- `search/code`: `"1507.02805"` (`19` hits; top 10 inspected: `StringologyTimes/docs/output/weekly_arxiv/2015071.md`, `Niels-NTG/GDMC2024/.../cs.DM-2015.json`, plus unrelated LSTM/SETI/CoinMarketCap logs).
- `search/code`: `"subdegeneracy"` (`1` hit: `etomica/etomica/.../PermutationDegenerateIterator.java` — unrelated chemistry simulation class).
- `search/issues` in `1337isnot1337/solved-conjectures`: `is:issue ("1507.02805" OR "subdegeneracy")` (`0`).

### 4. Citation Tracking, Author Check & Live arXiv API (`2026-12-12T23:49Z–23:50Z`)
- **arXiv API `id_list=1507.02805`:** latest version remains `1507.02805v1` (`2015-07-10`).
- **arXiv API `all:subdegeneracy OR all:"1507.02805"`:** `0` results.
- **arXiv API `au:Mühlenthaler OR au:Muhlenthaler` (20 most recent papers, `2013–2026`):** `2612.14044v1`, `2607.12506v1`, `2604.21025v1`, `2410.12687v1`, `2408.04743v1`, `2402.03063v1`, `2304.14868v1`, `2205.09210v1`, `2110.11851v2`, `2011.10385v1`, `2009.05382v1`, `1910.13297v2`, `1904.06184v1`, `1902.01810v4`, `1812.05419v1`, `1805.01299v3`, `1508.01372v1`, `1507.02805v1`, `1306.5601v2`, `1303.2860v1` — none indicate a follow-up paper resolving `subdegeneracy`.
- **OpenCitations `doi:10.48550/arXiv.1507.02805`:** `[]` (`0` indexed citations).
- **Crossref** title query for `On the Connectedness of Clash-free Timetables`: no journal version indexed (only unrelated generic "Timetables" / finance papers).
- **Semantic Scholar API:** HTTP `429` (rate limit) on both `/citations` and paper metadata endpoints.

### 5. Web Searches (`google_search`, `2026-12-12T23:48Z–23:50Z`)
- `"subdegeneracy" OR "subdeg(" "graph" OR "Mühlenthaler" OR "Wanka"`
- `"1507.02805" OR "Mühlenthaler" "Wanka" "reconfiguration" "degeneracy"`
- `"subdegeneracy" "linear time" OR "polynomial" OR "NP-complete" OR "NP-hard"`
- `"VertexElimination" "Mühlenthaler" OR "Wanka" OR "degeneracy" "independent set"`
- `"k-core" "independent set" "prefix" "degeneracy" "reconfiguration" "Mühlenthaler"`
- `"bipartite" "matching" "reconfiguration" "subdegeneracy" OR "partial degeneracy"`
- `"Moritz Mühlenthaler" "subdegeneracy" OR "Fairness in Academic Course Timetabling"` (confirms Springer LNEMS 2015 `978-3-319-12799-6` / *Ann. Oper. Res.* 239(1), 2016 `s10479-014-1553-2` is the *Fairness* paper `1303.2860`, not `1507.02805`)
- `"opus4.kobv.de" "Mühlenthaler" OR "Mühlenthaler" "opus" "timetabling"`
- `"Mühlenthaler" "2015" "Kempe" "degeneracy" OR "subdegeneracy"`
- `"PATAT 2014" "Mühlenthaler" "Wanka" "subdegeneracy" OR "cited"`

## Near Misses & Why They Do Not Settle the Exact Statement
- **`arXiv:1507.02805v1` / `PATAT 2014` (`2_19.pdf`) itself:** Explicitly notes that deciding existence of `sigma in S'` is in `P` via 2-SAT (Alexander Raß), calls determining `subdeg(F, G)` an *open problem*, and proposes the 2-step post-processed `VertexElimination` *as a heuristic only* (without proving optimality).
- **Springer *Ann. Oper. Res.* 239(1) (2016) / LNEMS `978-3-319-12799-6`:** This is the *Fairness in Academic Course Timetabling* work (`1303.2860`), not `1507.02805`.
- **`arXiv:2112.02313v1` (*Kempe changes in degenerate graphs*):** Studies standard degeneracy and diameter of Kempe changes, not `subdeg(F, G)`.

## Coverage Gaps (must be checked/listed at Gate 3!)
- **Semantic Scholar API returned HTTP `429`** (and **OpenAlex** remained rate-limited earlier), so citing papers of `PATAT 2014` / `1507.02805v1` could not be exhaustively enumerated via API.
- **Mühlenthaler's 2015 PhD thesis / monograph** (FAU / Springer *Fairness in Academic Course Timetabling*, full PDF not publicly mirrored) and **Alexander Raß's** / **Moritz Mühlenthaler's** non-arXiv papers or German-language theses (e.g., `opus4.kobv.de` not directly searchable past Google index) were not inspected in full.
- Also note the `2014–2015` *exact* min-max formula for `subdeg(F, G)` is very short and elementary — Gate 3 should double-check once S2/OpenAlex recovers whether any Kempe-equivalence / graph-coloring reconfiguration paper (e.g. Bonamy–Bousquet–Feghali–Johnson, Feghali–Johnson–Paulusma, or `Mühlenthaler`'s thesis) proved optimality of the 2-step heuristic!
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
