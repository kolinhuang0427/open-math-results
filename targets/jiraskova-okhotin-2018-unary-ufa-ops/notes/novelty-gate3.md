# Gate 3 Novelty Receipt — `jiraskova-okhotin-2018-unary-ufa-ops`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#134`)
- **Timestamp (UTC):** `2026-12-12T23:15:17Z` – `2026-12-12T23:16:24Z`
- **Verdict:** **PASS (no prior exact `m+n`, `m+n-1`, `n-1` unary UFA bounds for disjoint union, unambiguous concatenation, and unambiguous star found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local snapshots (`watch/snapshots/**`, `448` files incl. Sweep 3):**
   - `.venv/bin/python tools/novelty_grep.py "unary UFA" "unary unambiguous" "unambiguous star" "unambiguous concatenation" "m+n-1" "2302.06435" "hal-01905641" "Table 2"` → `3` unrelated lines (`ArtificialZeng` Abelian complexity, `Wangwy-sjtu` CNOT parity network, `hexagonmath` prime gaps).
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"unary UFA"` (`0`), `"2302.06435"` (`0`), `"unary unambiguous"` (`0`), `"Chrobak normal form"` (`0`) — exit code `0`.
3. **Live GitHub Search (`gh search code` spaced 7s):**
   - `gh search code '"unary UFA" "disjoint union"' --limit 5` → `[]`
   - `gh search code '"unary UFA" "unambiguous star"' --limit 5` → `[]`
   - `gh search code '"m+n-1" "unambiguous concatenation"' --limit 5` → `[]`
4. **Live arXiv API (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `query 'all:"unary" AND all:"unambiguous" AND (all:"disjoint union" OR all:"unambiguous star" OR all:"unambiguous concatenation")' --max-results 5` → **`total_results: 0`**.
5. **OpenCitations + Crossref Citation Sweeps:**
   - *TCS* 798 (2019), `10.1016/j.tcs.2019.04.008`: **4/4** resolved by `watch-1` (`22:58Z`, all `GF(2)`-ops / unrelated TTS).
   - *DCFS* 2018, `10.1007/978-3-319-94631-3_16`: **2/2** resolved by `watch-1` (`22:58Z`, both `GF(2)`-ops).
   - `LIPIcs.FSTTCS.2023.22` (`arXiv:2302.06435`): `0` indexed OpenCitations citers.
6. **Web Search (`google_search`, 5 queries):**
   - `"unary" "UFA" "disjoint union" "m + n" OR "m+n"`
   - `"unary" "unambiguous concatenation" "m + n - 1" OR "m+n-1" OR "unambiguous star" "n - 1" OR "n-1"`
   - `"Chrobak normal form" "unambiguous" "disjoint union" OR "unambiguous star" OR "unambiguous concatenation"`
   - `"2302.06435" "disjoint union" OR "unambiguous"`
   - `"hal-05793256"` (Oct 13 2026 preprint — *"A Superpolynomial Lower Bound for the Size of Non-Deterministic Complement of an Unambiguous Automaton"*, unrelated to unambiguous operations).
   - Result: **0** prior exact resolutions of `m+n`, `m+n-1`, `n-1` for unary UFA unambiguous operations.

## 2. Near Misses Evaluated

- **Czerwiński et al. (*FSTTCS 2023*, `arXiv:2302.06435v3`, Prop. 11(e)):** Prior weaker `2n - 4` lower bound for unary UFA disjoint union (strictly improved here to exact `m + n`).
- **`hal-05793256v1` (Oct 13 2026):** Superpolynomial lower bound on NFA size of complement of a unary UFA (uses simple Chrobak NF; does not study disjoint union / unambiguous concatenation / unambiguous star).
- **`arXiv:2606.26038v1` (June 2026) & `arXiv:2501.14725v3` (July 2025):** Tropical weighted automata Chrobak NF & ambiguity decision complexity, unrelated.

## 3. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Paywalled full text of *TCS* 798 (`10.1016/j.tcs.2019.04.008`, 2019; abstract matches `hal-01905641v1` and lists only DFA / unary DFA bounds).
