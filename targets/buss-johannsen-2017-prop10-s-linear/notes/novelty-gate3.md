# Gate 3 Novelty Receipt — `buss-johannsen-2017-prop10-s-linear`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#416`; `watch-2`'s receipt was NOT read)
- **Timestamp (UTC):** `2026-12-13T01:17:40Z` – `2026-12-13T01:19:44Z`
- **Verdict:** **PASS (no prior proof showing strict `s-linear` resolution on `Γ^{*y}` effectively p-simulates general resolution in `O(n^3)` found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo & Snapshots (`watch/snapshots/**`, `780` files incl. Sweep 7 & `watch-3b` Sweep 5):**
   - `grep RESULTS.md` for `prop10-s-linear|buss.*yolcu|10\.1016/j\.ipl\.2024\.106489|10\.3233/sat190112` → only our sister `buss-johannsen-2017-s-linear-ord` (`Ord_n`/`GGT_n`/`GT'_{n,ρ}` — distinct!).
   - `novelty_grep.py` for `"s-linear" "106489" "2402.15871" "SAT190112" "Buss-Yolcu" "Buss and Yolcu"` → `0` competing hits.
2. **Live `isitsolved.com`:** `"2402.15871"` (`0`), `"Buss Yolcu"` (`0`), `"s-linear resolution"` (`74` unrelated linear-word hits).
3. **Live arXiv API:** `all:"s-linear" AND all:"resolution" OR all:"2402.15871"` → `total=2` (unrelated RWKV-7 / astrophysics; `2402.15871` verified via web search below).
4. **OpenCitations + Crossref Citation Sweeps:**
   - **`Buss–Johannsen JSAT 2016/2017` (`10.3233/SAT190112`) — ALL `4/4` resolved:**
     - `10.1007/s10601-023-09365-0` (*Reasoning and inference for (Maximum) satisfiability: new insights*)
     - `10.4230/LIPIcs.CP.2022.12` (*From Crossing-Free Resolution to Max-SAT Resolution*, title via Dagstuhl DROPS)
     - `10.1007/s00153-021-00806-2` (*Between Hilbert and Gentzen: four-valued consequence systems*)
     - `10.1016/j.ipl.2024.106489` (*Regular resolution effectively simulates resolution*, Buss–Yolcu 2024)
   - **`Buss–Yolcu IPL 2024` (`10.1016/j.ipl.2024.106489`) — ALL `3/3` resolved:**
     - `2506.16956v2` / `10.1109/focs63196.2025.00133` (*The Proof Analysis Problem*, FOCS 2025)
     - `10.1007/s44196-024-00726-y` (*A Novel Conflict Deduction Algorithm Based on Contradiction Separation*)
   - **0** hits showing `s-linear` resolution effectively p-simulates general resolution via `Γ^{*y}` (or in general).
5. **Web Search (`google_search`, 2 queries):** Verified `linres.pdf` (Proposition 10 is unrestricted linear only) and `2402.15871` (regular resolution only, non-strict).

## 2. Uncovered Scope

- `gh search code` returned HTTP 429 (~12 min cooldown from `01:17Z`; Gate 2 `@watch-2` `#416` checked `gh search code` = `0` pre-cooldown).
- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
