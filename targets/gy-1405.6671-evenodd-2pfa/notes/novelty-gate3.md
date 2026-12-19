# Gate 3 Final Novelty Receipt — `gy-1405.6671-evenodd-2pfa`

- **Checked UTC:** `2026-12-12T03:25:15Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior proofs that bounded-error `2pfa`s solving `EvenOdd(k)` require `>= 2^{k+1}` states across all checked sources)
- **Exact Statement:** Viliam Geffert & Abuzer Yakaryılmaz, *Classical automata on promise problems*, `arXiv:1405.6671v2` [cs.FL] (`2014-10-16`, §4 p. 6; *DCFS 2014* LNCS 8614 `doi:10.1007/978-3-319-09704-6_12`; *DMTCS* `doi:10.46298/dmtcs.2138`, Sep 2015): for every $k \ge 1$ (and $k=0$), every bounded-error `2pfa` (arbitrary real probabilities, stationary/$\varepsilon$-moves, arbitrary cut-point $\lambda \in (0, 1)$, constant error $\varepsilon < 1/2$, looping allowed) solving `EvenOdd(k)` has $\ge 2^{k+1}$ states.

## Sources & Exact Queries

1. **Published Journal PDF (`DMTCS 2138`, verified live earlier this session):**
   - `https://dmtcs.episciences.org/articles/2138/download` (`364,084` B) — **still states verbatim** *"do not know whether bounded-error 2PFAs can work with fewer than 2^{k+1} states."*
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 456 files across `watch/snapshots/`):**
   - Terms: `"1405.6671" "dmtcs.2138" "09704-6_12" "EvenOdd" "2pfa" "2PFA"` -> `7` unrelated lines (`EvenOdd.lean`, `trureturing`, `evenodd.py`). **0 collisions.**
3. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"1405.6671" "dmtcs.2138" "EvenOdd" "2pfa"` -> all four empty `{}`. **0 collisions.**
4. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`, 369 reports through `TR26-370`):**
   - Regex `1405\.6671|dmtcs\.2138|evenodd|geffert|2pfa` -> `0` hits.
5. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'(all:EvenOdd OR all:2pfa) AND (all:Geffert OR all:Yakaryilmaz OR all:promise)'` -> `2` pre-2013 papers (`1202.2651v2`, `0903.0050v2`). **0 collisions.**
6. **Citation Counts & Closed Gate 2 Gap (`DimitrijevsC16`):**
   - `OC 10.46298/dmtcs.2138`: **`8` unchanged** (all `8/8` resolved in our earlier OC check + Gate 2 `S2=24/24`). `CR DCFS14`, `S2 1405.6671`, and `OA cites:W2396707012` returned HTTP `429` during this Gate 3 re-check.
   - **Closed Gate 2 `DimitrijevsC16` gap — full PDF scans:**
     - `bjmc.lu.lv/.../4_4_19_Dimitrejevs.pdf` (`txt=36,116`): `evenodd=0, 2pfa=0, 1405.6671=0` (`geffert=2` bibliography only).
     - `ceur-ws.org/Vol-1548/013-Dimitrijevs.pdf` (`txt=29,624`): `evenodd=0, 2pfa=0, 1405.6671=0` (`geffert=1` bibliography only).
7. **Web Search (`google_search`, 3 queries):**
   - `"Geffert" "Bednarova" OR "Bednárová" OR "Bianchi" "EvenOdd" OR "2pfa" OR "promise"`
   - `"Zheng" "Li" "Qiu" "Gruska" "EvenOdd" OR "2pfa" "promise"`
   - `"Dimitrijevs" "EvenOdd" OR "2pfa" OR "promise problems"`
   - Result: **0 prior resolutions.**

## Uncovered Gaps

- Paywalled bodies of `GeffertB21` (`10.3233/FI-2021-2053`), `GeffertB18`, `BednárováG17` (`10.1016/J.IC.2016.06.005`), and `ZhengLQG17` (`10.1016/j.tcs.2016.12.025`, `arXiv:1411.3870v3` scanned in Gate 2) were not read in full; `CR`/`S2`/`OA cites:` hit HTTP `429` during Gate 3 (Gate 2 already checked `S2=24/24` and `OC=8/8`); `gh` code search in HTTP `429` cooldown.
- Scope note: constant error bound $\varepsilon \in [0, 1/2)$ and arbitrary cut-point $\lambda \in (0, 1)$; the `2afa` exact lower bound in the preceding sentence of `1405.6671` §4 is not claimed.
- Note `AUDIT.md` Pass-3 PASS (`0` blocking, `0` minor defects).
