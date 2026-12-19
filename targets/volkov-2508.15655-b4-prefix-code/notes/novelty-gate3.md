# Gate 3 Novelty Receipt — `volkov-2508.15655-b4-prefix-code`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#326`; `watch-2`'s receipt was NOT read)
- **Timestamp (UTC):** `2026-12-13T00:46:08Z` – `2026-12-13T00:47:56Z`
- **Verdict:** **PASS (no prior superlinear / `Ω(n log n)` lower bound for decoders of finite maximal binary prefix codes found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo & Snapshots (`watch/snapshots/**`, `697` files incl. Sweep 6 & `watch-3b` Sweep 4):**
   - `grep RESULTS.md` for `biskup|plandowski|prefix.code|berlinkov.*szykula|2611\.05675|b4-prefix` → `NO_RESULTS_MATCH`.
   - `novelty_grep.py` for `"prefix code" "Biskup" "Plandowski" "2611.05675" "1806.06299" "n log n" "2n-5" "2n - 5"` → unrelated hits only (prefix-reversal, `Packed_Isolation`, `2n-5` graphs/shellability, lattice covering, Yao's bound).
2. **Live `isitsolved.com`:** `"Biskup Plandowski"` (`0`), `"2611.05675"` (`0`), `"Berlinkov Szykula"` (`0`), `"prefix code"` (`42` unrelated Gaetz–Gao / packing / Erdős hits).
3. **Live GitHub Search (`gh search code` spaced 7s):** `"prefix code" "reset threshold"` (`[]`), `"Biskup" "Plandowski" "prefix"` (`[]`), `"2611.05675"` (`[]`).
4. **Live arXiv API:** `all:"prefix code" AND (all:"synchronizing" OR all:"reset threshold" OR all:"decoder" OR all:"n log n")` → `total=26`, top 8 include only `2611.05675v1` (Nov 3, 2026 — max-codeword-length `k` **upper bound** `(k-1)(4k-5)`, consistent with `Θ(n log n)` since `k = m+p = Θ(n)` on `D_{p,m}`!) and unrelated coding/network/tokenization papers.
5. **OpenCitations + Crossref Citation Sweeps:**
   - **Biskup & Plandowski (*TCS* 2009, `10.1016/j.tcs.2009.06.005`) — `19` total, ALL `7` post-2019 resolved:** `2508.15655v4` (Volkov survey — Aug 2025 Item B4 still lists `2n-5`), `10.4213/rm10005` (Volkov 2022 survey), `1903.10421v3` (`k`-rendezvous), `10.1007/978-3-031-07469-1_8` (careful sync), `10.1016/j.jcss.2020.08.002` (preimages), `10.1007/978-3-031-33264-7_17` (coinciding cycles), `10.1007/978-3-031-66159-4_18` (one-cluster).
   - **Schützenberger (*I&C* 1967, `10.1016/s0019-9958(67)90620-1`) — `31` total:** only post-2019 hit `10.1007/s11227-025-07305-8` (parity check error detection).
   - **Berlinkov–Szykuła (*Info. Sci.* 2016):** `10.1016/j.ins.2016.06.038` (`49` OC) / `10.1016/j.ins.2016.07.015` (`43` OC) — noted as un-inspected count; `2508.15655v4` (Jan 2026) and `2611.05675v1` (Nov 2026) confirm `2n-5` remained best lower bound.
6. **Web Search (`google_search`, 3 queries):** Zero prior superlinear lower bounds for decoders of finite maximal binary prefix codes found.

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Pre-2020 citers of `BP09`/`BS16` (subsumed by Volkov `2508.15655v4` Aug 2025 Item B4 update & `2611.05675v1` Nov 2026).
