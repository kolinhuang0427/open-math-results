# Gate 3 Novelty Receipt — `kullmann-1408.0629-vertdeghyp` (`Question que:vertdeghyp`)

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#318`; `watch-2`'s receipt was NOT read — note transparently that `watch-1` had already launched `task-707` on `vertdeghyp` prior to seeing `#318`, yielding these fully independent checks)
- **Timestamp (UTC):** `2026-12-13T00:38:55Z` – `2026-12-13T00:39:44Z`
- **Verdict:** **PASS (no prior unbounded-minimum-degree family in `MNC[2]_{δ_H=k}` for fixed `k` found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo & Snapshots (`watch/snapshots/**`, `696` files):**
   - `grep RESULTS.md` for `1408\.0629|vertdeghyp|abbott.*hare|thomassen.*even.*dicycle` → `NO_RESULTS_MATCH`.
   - `novelty_grep.py` for `"1408.0629" "vertdeghyp" "Kullmann" "Abbott" "3-chromatic" "2-colourable" "2-colorable" "deficiency"` → only unrelated hits (`Deficiency.lean`, `balanced-six`, `3sat`, `cerny`, `open-conjectures`, `brualdi-quinn`, `AI-Has-Taste`, `kullmann-tr07-055-conj83-matching-lean`).
2. **Live `isitsolved.com`:** `"1408.0629"` (`IIS-C-2777`, `IIS-C-2778` — our own earlier `Section 8/12/15` claims, NOT `§1.4.1 que:vertdeghyp`), `"Kullmann Zhao"` (`0`), `"vertdeghyp"` (`0`), `"Abbott Hare"` (`0`), `"minimum vertex degree hypergraph 3-chromatic"` (`0`).
3. **Live GitHub Search (`gh search code` spaced 7s):** `"1408.0629"` → only our own earlier repo (`kullmann-1408.0629-uhit-sed-minvdeg`); `"vertdeghyp"` → `[]`; `"Kullmann" "minimum vertex degree" "hypergraph"` → `[]`.
4. **Live arXiv API:** `all:"1408.0629" OR (all:"hypergraph" AND all:"deficiency" AND (all:"3-chromatic" OR all:"minimum degree" OR all:"vertex degree" OR all:"Kullmann"))` → `total=1`, solely `1408.0629v5`.
5. **OpenCitations + Crossref Citation Sweeps:**
   - **Abbott & Hare (1999, `10.1016/s0012-365x(99)90031-6`, *Square critically 3-chromatic hypergraphs*):** `OC cnt=0`, Crossref `cit=0`. *(Note: `Abbott–Hare 1999` is paywalled; Google Scholar showed 5 total citations, and `1408.0629v5` cites it solely for uniform `δ_H = 0`.)*
   - **Abbott & Hare (1989, `10.1007/bf02125892`):** `6` OC citers (`2017`: `ejc.2017.03.005`); **Abbott–Hare–Zhou (1998, `10.1016/s0012-365x(97)00137-4`):** `2` OC citers.
   - **Kullmann & Zhao (*TCS* 2013, `10.1016/j.tcs.2013.04.020`):** `10` OC citers (`1408.0629v1`, `1505.02318v1`, `1610.08575v1`, `2003.03639`, `2302.06241`, `dam.2023.05.003`, `10.1145/3783996`, etc.); **Kullmann (*DAM* 2003, `s0166-218x(02)00406-7`):** `37` OC citers; **Fleischner–Kullmann–Szeider (*TCS* 2002):** `65` OC citers.
6. **Web Search (`google_search`, 6 queries):** Confirmed `arXiv:2512.24850v1` (Dec 2025) treats the orthogonal Erdős–Lovász 3-uniform `δ >= 7` problem; `1408.0629v5` (Jan 2017) is the latest version; `0` prior resolutions of `que:vertdeghyp`.

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Paywalled full text of `Abbott & Hare (1999)` (*Discrete Math.* 197/198:3–13, `10.1016/s0012-365x(99)90031-6`) — **explicitly flag in `RESULTS.md` whether `k = 0` regular/unbounded min-degree overlaps `Abbott–Hare 1999`**, noting our self-contained proof resolves **all** `k ∈ N_0` simultaneously including `k >= 1`!
