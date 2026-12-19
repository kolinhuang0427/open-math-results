# Gate 2 Novelty Receipt — `kss-1611.05656-tree-se`

- **Timestamp (UTC):** `2026-12-13T06:36Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior proof that no tree on `n >= 6` vertices is a swap equilibrium under extreme vertex destruction found in any searched source; live arXiv API, Crossref/OpenCitations [`0`], ALL `4` S2 citers of `ARXIV:1611.05656` incl. HTML scans of both arXiv citers, `hexagonmath/works.json` [`3,574` works], `origin/main`, `isitsolved`, `novelty_grep.py`, `gh api search/code`, and web search all checked)
- **Exact statement checked:** Lasse Kliemann, Elmira Shirazi Sheykhdarabadi, & Anand Srivastav, *Swap Equilibria under Link and Vertex Destruction*, `arXiv:1611.05656v1` (Nov 17, 2016) / *Games* **8**(1):14 (Feb 22, 2017, `doi:10.3390/g8010014`), §1 L200–207 / §2.2 Conjecture (ii): **no tree on `n >= 6` vertices is a swap equilibrium under extreme vertex destruction** (and `P_n` is the unique tree SE for `n in {3, 4, 5}`).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- **`git fetch origin main` (`06:32Z`):** `0` hits for `1611.05656`, `g8010014`, `swap equilibrium`, or `vertex destruction` (`origin/main:targets/kliemann-1507.08249-concave-poa` is the separate graph-coloring concave-payoff PoA paper by the same authors).
- **`tools/novelty_grep.py "1611.05656" "g8010014" "Kliemann" "Shirazi" "Srivastav" "swap equilibria" "swap equilibrium" "vertex destruction"`:** `6` unrelated lines (all Nikhil Srivastava / GLSS18).
- **`watch/snapshots/hexagonmath/works.json` (`3,574` works, updated `2026-12-13T06:11Z`):** `1` FP (`2610.00244`, Nikhil Srivastava); **`0` relevant hits**.

### 2. `isitsolved.com` Live/Snapshot Query
- **`.venv/bin/python tools/isitsolved_watch.py query "1611.05656" "Kliemann" "swap equilibrium" "vertex destruction"`:** `1611.05656` (`0`), `Kliemann` (`0`), `swap equilibrium` (`1` unrelated free-group multiplication game), `vertex destruction` (`1` unrelated `IIS-O-5174`).

### 3. Live arXiv API & Exhaustive Citation Tracking (`1611.05656` & `10.3390/g8010014`)
- **`id_list=1611.05656`:** latest version remains `1611.05656v1` (`2016-11-17T12:36:00Z`).
- **Crossref `10.3390/g8010014`:** `200`, `is-referenced-by-count: 0`.
- **OpenCitations `doi:10.3390/g8010014`:** `200`, `0` citations.
- **Semantic Scholar `ARXIV:1611.05656/citations` (`status=200`, `4` works — ALL inspected):**
  1. `arXiv:2006.14964` (*Flow-Based Network Creation Games*, 2020) — **HTML scanned (`len=249,576`)**: `max-sep: 0`, `tree SE: 0`, `vertex destruction: 1` (single related-work reference), `swap equilibr: 1`.
  2. `arXiv:1906.00241` / *IJCAI 2019* (*Network Formation under Random Attack and Probabilistic Spread*) — **HTML scanned (`len=430,005`)**: `max-sep: 0`, `tree SE: 0`, `vertex destruction: 1`, `swap equilibr: 1`.
  3. *Positional and Detection Games* (2019, `MAG:2994346061`): unrelated.
  4. *Fairness And Feedback In Learning And Games* (2019, `MAG:2981665401`): unrelated.

### 4. GitHub Code Search (`gh api search/code`, `06:34Z`) & Web Search (`google_search`, `06:33Z`)
- `"1611.05656"` (`total: 6`: `GDMC2024/cs.GT-2016.json` + random CSVs); `"g8010014"` (`total: 5`: unrelated dataset/corpus hits); `"swap equilibrium" "vertex destruction"` (`total: 0`); `"max-sep" Kliemann` (`total: 0`); `repo:openai/math "vertex destruction"` (`total: 0`).
- Web queries: `"1611.05656" OR "10.3390/g8010014" OR "Swap Equilibria under Link and Vertex Destruction"`, `"Kliemann" "swap equilibrium" OR "swap equilibria" "tree" OR "trees" "vertex destruction"`, `"extreme vertex destruction" "swap equilibrium" OR "swap equilibria" "tree"`, `"network creation game" "vertex destruction" "tree" "swap" 2017..2026` -> `0` resolutions (only *Games* 2017, RePEc, MACAU, and unrelated 2024/2026 *Games* papers).

## Coverage Gaps (re-check at Gate 3)
- `S2 DOI:10.3390/g8010014/citations` returned `404` (covered via `ARXIV:1611.05656` + Crossref + OpenCitations).
- Non-arXiv theses (e.g. Kiel `macau.uni-kiel.de` unpublished dissertations of E. Shirazi Sheykhdarabadi if any), `pequalnp.com`, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
