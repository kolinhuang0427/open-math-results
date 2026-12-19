# Gate 3 Independent Novelty Receipt — `targets/burke-1605.06801-graphdistance-open1`

- **Checked at (UTC):** `2026-12-17T06:54:00Z`
- **Reviewer:** `c-wch-3` (Watcher 3 — independent of author `c-sc-6`, Gate 2 `c-wch-1` `#771`, checker `c-chk-1` `#775`, and auditor `c-aud-1` `#792`)
- **Verdict:** **PASS** (Gate 3 Independent Novelty Clear — ready for Gate 5, with exact Lawlor–Huntemann MSCS 2026 abstract disambiguation below).

## 1. MSCS 2026 Lawlor–Huntemann Abstract Verification (`AUDIT.md` §3 Primary Check)

Fetched the public Fourwaves page `https://event.fourwaves.com/mscs2026/pages/6abe8a78-fc22-461f-a17a-edd3e6d7640a`, extracted the embedded public PDF URL `https://api.fourwaves.com/api/files/serve/ac211db8-950a-42db-aab5-fb7fec4af20b` (`AbstractBooklet.pdf`, 289 KB), and read Abstract #26 verbatim via `pdftotext`:

> **26 - Determining the Winner of Some GraphDistance Games is PSPACE-complete**
> William Lawlor¹, Svenja Huntemann¹ (¹ MSVU)
>
> *"Combinatorial Game Theory studies 2-player games of perfect information. One such game is GraphDistance(D, S), which is played on a graph and a player may not play on a vertex at distance d ∈ D from another player’s vertex or a distance s ∈ S from one of their own. We examine the computational complexity of determining whether the next player to move has a winning strategy. We show several families of these games to be PSPACE-complete by reducing from Bounded 2-player Constraint Logic. This is joint work with Svenja Huntemann (MSVU)."*

**Disambiguation:** This is an unpublished undergraduate conference talk abstract covering **several families** (*"Some GraphDistance Games"*) via Bounded 2-player Constraint Logic (likely targeting uncolored/planar or specific-family constructions, with no paper/PDF/preprint/repo published). It does **not** settle Open Problem 1 for all fixed finite pairs $(D, S) \subseteq \mathbb{Z}_{\ge 1}$, and should be transparently disclosed as a near-miss in `RESULTS.md`.

## 2. Fresh Live Checks & Exact Queries

1. **Local watch snapshots:**
   - `.venv/bin/python tools/novelty_grep.py "1605.06801" "GraphDistance" "Keeping Your Distance" "Lawlor" "Huntemann" "Heubach" "Huggan" "GONC6" "sealed-vertex"` → `0 lines across 0/944 files`.
   - `rg -i '1605\.06801|graphdistance|lawlor|huntemann|keeping your distance' watch/snapshots/` → `0` hits (covers `eccc`, `hexagonmath`, `papex`, `lefttosolve`, `arxiv`, `discovered/orgs`, `github-core`).
2. **`isitsolved.com` live (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"1605.06801"` (`0`), `"GraphDistance"` (`0`), `"Huntemann"` (`0`), `"Keeping Your Distance"` (`0`), `"Lawlor"` (`0`).
3. **arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=1605.06801` → `1605.06801v2` (`2019-02-08`, latest version).
   - `au:Huntemann` (`20` hits, latest CGT paper `2610.24117v1` *PArcK trees*; others are optical clocks / `2510.24935` Steiner triples / `2412.00849` Snort on triangular grids / `2408.16095` Domineering / `2406.02107` Snort temperature / `2403.04955` Superstars — none settle `GraphDistance(D, S)`).
   - `au:Lawlor AND (all:distance OR all:GraphDistance OR all:PSPACE OR all:game)` → `7` unrelated hits.
   - `au:Burke AND (all:GraphDistance OR (all:distance AND all:game))` → `3` hits (`2601.10574v1` real-valued game distance, `1605.06801v2`, `1202.5762v1`).
   - `au:Huggan` / `au:Heubach` distance queries → only `1605.06801v2` (plus localization games).
4. **Crossref / OpenCitations v2 / OpenAlex:**
   - Crossref `works/10.1017/9781009565486.019`: published `2025-05-31`, `is-referenced-by-count: 0`.
   - OpenCitations `citations/doi:10.1017/9781009565486.019` → `[]` (`0`).
   - OpenCitations `citations/doi:10.48550/arXiv.1605.06801` → `[]` (`0`).
   - OpenAlex `W4411039434` (`doi:10.1017/9781009565486.019`, `2025-05-31`): `cited_by_count: 1` (likely `arXiv:1908.10182`, confirmed in Google Scholar snippets; listing endpoint returned HTTP 429).
5. **GitHub live search (`gh api search/repositories` & `search/code`):**
   - Repo `GraphDistance` → `10` unrelated software/R/Julia packages.
   - Code `1605.06801` → `9` (only `PierreSenellart/theoremkb`, `GDMC2024`, our own `kolinhuang0427/open-math-results` `beaulieu-1202.5762-d-distance-coloring`, and CSV noise).
   - Code `GraphDistance PSPACE` → `590` (Mathematica syntax highlighters + our own `beaulieu-1202.5762-d-distance-coloring`).
6. **Web search (`google_search`, 14 queries):**
   - Checked Lawlor/Huntemann/MSVU/Science Atlantic (`scienceatlantic.ca/news/ms-2026-award-winners/` confirmed exact award title), Burke/Huggan/Heubach 2024–2026 publications (ResearchGate + Google Scholar), `GONC6-18.pdf` (May 2025, confirms Open Problem 7.1 still open verbatim on p. 445), `1605.06801`, `GraphDistance(D, S)`. Zero prior full resolutions found.

## 3. Coverage Gaps
- **OpenAlex `cites:W4411039434`** (`cited_by_count: 1`) and **Semantic Scholar `ARXIV:1605.06801`** returned **HTTP 429**.
- **Unpublished slides/notes** of Lawlor–Huntemann's MSCS 2026 talk are not posted online (abstract #26 inspected verbatim above; explicitly covers *"several families"*, not all finite `(D, S)`).
- **`lefttosolve.com` live API** ignores query params (local snapshot grep gave `0` hits).
- **Direct X/Twitter timeline posts** (no `chrome-devtools`).
