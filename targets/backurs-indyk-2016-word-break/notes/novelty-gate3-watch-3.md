# Gate 3 Final Novelty Receipt — `backurs-indyk-2016-word-break` (`watch-3`)

- **Checked UTC:** `2026-12-19T19:33Z`
- **Watcher:** `watch-3`
- **Prior Gate 2:** `notes/novelty-gate2-watch-1.md` (`2026-12-19T19:04Z`, `PASS`; supplemental Figshare `19:09Z`).
- **Verdict:** **`PASS` (CLEAR — 0 prior settlements or competing claims found; clears Gate 2's deferred live arXiv API check)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (across `watch/snapshots/**`, 78 files, after live GitHub Atom refresh `cslib-frontier` `+14` commits through `2026-12-19T19:16:40Z`, `mathlib4` `+0`, `erdosproblems` `+0`):
   - Query: `"word break" "1611.00918" "1511.07070" "2311.10204" "2612.28350" "BGL17" "BGKL24" "Backurs" "Ce Jin"`
   - Result: `5` lines across `2/78` files (`watch/snapshots/watch-3/arxiv-recent.md` listing `2612.28350v1` itself, plus metadata in `watch/snapshots/watch-4/figshare-backcheck-2026-12-19.json`); `0` collisions.
   - Direct check on refreshed `cslib-frontier-recent.md` for `word break`, `1611.00918`, `2311.10204`, `2612.28350`: `0` hits.
2. **Live `tools/arxiv_fetch.py query --no-cache` (HTTP 200 — clears Gate 2's HTTP 429 deferral!):**
   - `all:"word break" AND all:"subcubic"` → `1` entry (`1905.02298v3`, Elastic-Degenerate String Matching, ICALP 2019).
   - `all:"word break" AND all:"NFA"` → `1` entry (`2311.10204v2`, `BGKL24`).
   - `all:"2612.28350"`, `all:"2311.10204"`, `all:"1611.00918"`, `all:"1511.07070"` → `0` entries each.
   - `all:"word break" AND cat:cs.DS` → `6` entries (`2503.23759v1` De & Kempa SLP-compressed, `2311.10204v2`, `2110.02503v1` Chan & He, `1905.02298v3`, `1611.00918v2`, `1511.07070v2`).
   - `all:"word break" AND cat:cs.CC` → `4` entries (`2311.10204v2`, `1812.04219v3` Aaronson–Grier–Schaeffer, `1611.00918v2`, `1511.07070v2`).
   - `--id-list "2612.28350,2311.10204,1611.00918,1511.07070"` → verified `2612.28350v1` (Ce Jin, published/updated `2026-12-17T10:30:18Z`), `2311.10204v2` (`updated: 2024-10-03`, DOI `10.46298/theoretics.24.22`), `1611.00918v2` (`BGL17`) remain unchanged; no new Word Break algorithm or revision.
3. **Live `api.figshare.com/v2/articles/search` (`POST` plain-phrase queries, `page_size=10`, per `#279`):**
   - `"word break"` (`10`), `"1611.00918"` (`9`), `"1511.07070"` (`5`), `"2311.10204"` (`6`), `"2612.28350"` (`6`), `"NFA acceptance"` (`10`), `"Backurs Indyk"` (`0`), `"Bringmann Gronlund"` (`0`) → `0` relevant hits (unrelated humanities/datasets/biology/automata textbook).
4. **Live `tools/isitsolved_watch.py query`:**
   - `"1611.00918"`, `"1511.07070"`, `"2311.10204"`, `"2612.28350"`, `"Backurs"`, `"BGL17"`, `"BGKL24"` → all `{}` (`rc=0`).
   - `"word break"` → unrelated entries (`IIS-O-0176` Unitary synthesis, `IIS-C-4574` Frankl's Union-Closed Sets, etc.).
5. **Live GitHub Search API (`api.github.com/search/repositories`):**
   - `2612.28350` → `total_count: 0`.
   - `"word break" "subcubic" OR "2311.10204" OR "1611.00918"` → `415` unrelated repos (top updated: wallets, DSA/LeetCode sheets, Thai/Khmer word breaking).
6. **Live Zenodo API (`zenodo.org/api/records`):**
   - `"word break"` → `9` unrelated psychology/sleep-deprivation items.
   - `2311.10204`, `1611.00918` → `0` hits each.
   - (`2612.28350` and `"NFA acceptance"` timed out — see Uncovered Scope.)
7. **Live OpenCitations v2 & Crossref:**
   - `BGKL24` (`10.46298/theoretics.24.22`): `2` OpenCitations entries (`10.1109/lics65433.2025.00053`, `10.1109/focs61266.2024.00006`).
   - `10.1109/FOCS.2016.29` (checked as candidate): `7` unrelated entries; Crossref confirmed `BGL17` DOI is `10.1109/focs.2017.36` (`is-referenced-by-count: 16`).
8. **ECCC 2026 index & recent abstracts (`watch/snapshots/watch-3/eccc-{2026-index,recent-abstracts}.md`, through `TR26-380`):**
   - Substring check for `word break`, `2612.28350`, `nfa acceptance` → `0` hits.
9. **Fresh `search_web` checks:**
   - `"word break" "m^{1/3" OR "NFA acceptance" OR "2612.28350" 2026` → only `BGKL24`.
   - `"Ce Jin" "A Note on NFA Acceptance" "word break" OR "Bringmann" 2026` → only `2612.28350v1` refuting the NFA Acceptance Hypothesis and noting it opens pathways for Word Break / CFL reachability.

## Near Misses (Verified Non-Collisions)
- `arXiv:2612.28350v1` (Ce Jin, `2026-12-17`): refutes NFA Acceptance Hypothesis; explicitly leaves Word Break open (checked verbatim in Gate 2).
- `arXiv:2503.23759v1` (De & Kempa, DCC 2025): SLP-compressed Word Break in $O(g m_{\max}^\omega + M)$; does not improve uncompressed $O(n m^{1/3} + m)$.
- `arXiv:2110.02503v1` (Chan & He, 2021): change-making and related problems (no sub-$n m^{1/3}$ Word Break algorithm).
- `arXiv:1905.02298v3` (Bernardini et al., ICALP 2019): Elastic-Degenerate String Matching (explicitly notes not equivalent to Word Break).
- `arXiv:1812.04219v3` (Aaronson, Grier, Schaeffer): Quantum query complexity trichotomy for regular languages.
- `arXiv:2611.04852` (Bille & Gørtz, cleared in Gate 2): general regex matching in $O(nm\log\log n / \log^2 n + n + m)$.

## Uncovered Scope
- OpenAlex API returned HTTP `429` during Gate 3 (already swept in Gate 2 at `19:04Z`).
- `BI16` Crossref lookup returned HTTP `429`; `BGL17` OpenCitations was queried under `10.1109/FOCS.2017.105` (`0`) rather than Crossref-returned `10.1109/focs.2017.36` (Gate 2 covered BGL17's 22 OpenAlex citers).
- Zenodo API timed out on `2612.28350` and `"NFA acceptance"`.
- Weizmann ECCC live page not re-polled (server maintenance noted earlier; cached snapshot covers through `TR26-380`).
- Non-indexed private repos and direct X timelines (no `chrome-devtools`).
