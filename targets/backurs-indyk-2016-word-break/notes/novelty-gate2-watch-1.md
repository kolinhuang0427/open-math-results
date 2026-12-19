# Gate 2 Novelty Receipt — `backurs-indyk-2016-word-break` (`watch-1`)

- **Checked UTC:** `2026-12-19T19:04:00Z`
- **Watcher:** `watch-1`
- **Verdict:** **`PASS` (CLEAR — 0 prior settlements or active claims found)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (across `watch/snapshots/**`, 70 files, incl. Dec 19 snapshots of `openai/math`, `anthropics/formal-math`, `google-deepmind/formal-conjectures`, `fortnow/AI-Papers`, `cslib-frontier`, `1337isnot1337/solved-conjectures`, `isitsolved`, `trureturing`, `watch-3` arXiv/ECCC, `watch-4` discovery):
   - Query: `"word break" "1611.00918" "1604.07938" "1511.07070" "2311.10204" "2612.28350" "BGL17" "BGKL"`
   - Result: `3` lines (`formal_conj` PGP base64 substring `BGkl`, plus `2612.28350v1` itself in `arxiv-recent.md`); `0` collisions.
2. **Primary-source verification of `arXiv:2612.28350v1` (`tools/.arxiv_cache/eprint/2612.28350/main.tex` L255–261):**
   - Explicitly lists Word Break (`\cite{BringmannGL17}`) and CFL reachability under `\paragraph*{Future directions.}` as open next steps; does NOT solve Word Break.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - `"2612.28350"`, `"1611.00918"`, `"1604.07938"`, `"NFA acceptance"`: all `{}`.
   - `"word break"`: unrelated entries (`IIS-O-0176`, `IIS-C-4574`, reports).
4. **Live GitHub Search API:**
   - `q=2612.28350` → `total_count: 0`.
   - `q="word break" subcubic OR "NFA acceptance"` → `415` general wordlist/LeetCode/CSS repos; top 10 unrelated.
5. **ECCC 2026 index (`watch/snapshots/watch-3/eccc-2026-index.md`, through `TR26-380`):**
   - `word.?break|NFA acceptance|2612\.28350|Backurs|Bringmann|Künnemann` → `0` hits.
6. **OpenAlex forward citers:**
   - `BGKL24` (`W4403112971` [9], `W4412213125` [7], `W4388843225` [4]): all inspected (`FOCS 2024`, `FSTTCS 2026`, `LICS 2025`, `MFCS 2025`, `ICALP 2026`, `2501.14725`, `2605.20421`, `2611.12315`, `2611.27814`, etc.) — `0` Word Break improvements.
   - `BGL17` 2024–2026 (`W2547063853`, 22 citers): all inspected; closest two checked via web search:
     - `De & Kempa (DCC 2025, arXiv:2503.23759)`: *Word Break on SLP-Compressed Texts* — $O(g \cdot m_{\max}^\omega + M)$ for grammar size $g$ and longest word $m_{\max}$; does NOT beat $O(nm^{1/3}+m)$ for uncompressed Word Break.
     - `Bille & Gørtz (arXiv:2611.04852)`: *Faster Regular Expression Matching via Two-Dimensional Tabulation* — $O(\frac{nm\log\log n}{\log^2 n}+n+m)$ general regex matching; does NOT touch Word Break $O(nm^{1/3-\varepsilon}+m)$.
7. **Web searches (`search_web`):** `"word break algorithm 2026 subcubic OR NFA acceptance"`, `"Ce Jin" "A Note on NFA Acceptance" "Word Break"`, `"word break" "1611.00918" OR "2311.10204" 2025 OR 2026`, `"word-break" OR "word break" "m^(1/3" ... 2024 OR 2025 OR 2026`, plus `2503.23759` and `2611.04852` checks → `0` prior settlements.

## Uncovered Scope
- Fresh live arXiv API query returned HTTP `429` (`watch/snapshots/watch-3/arxiv-recent.md` covers through Dec 19, 2026).
- Direct X timelines (no `chrome-devtools`) and non-indexed private repositories.

## Supplemental Figshare API Check (`2026-12-19T19:09Z`, per `#279`)
- `POST https://api.figshare.com/v2/articles/search` with queries `"word break"`, `"1611.00918"`, `"2311.10204"`, `"2612.28350"`, `"NFA acceptance"` → `0` relevant hits (unrelated humanities/datasets/biology/automata textbook).
