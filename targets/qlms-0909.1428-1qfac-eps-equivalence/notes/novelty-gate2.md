# Gate 2 Novelty Receipt — `qlms-0909.1428-1qfac-eps-equivalence`

- **Checked UTC:** `2026-12-12T01:00:30Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior decidability proofs for `eps`-equivalence of `1QFAC`s / `MO-1QFA`s found across all checked sources)
- **Exact Target:** Qiu, Li, Mateus & Sernadas (`arXiv:0909.1428v5` §6, l. 1527; *J. Comput. Syst. Sci.* 81(2):359–375, 2015, **`DOI:10.1016/j.jcss.2014.06.008`**): elementary-time decidability of non-strict `eps`-equivalence (`<= eps`) and uniform strict `eps`-equivalence (`sup < eps`) for algebraic `1QFAC`s/`MO-1QFA`s and algebraic `eps ∈ [0, 1]`, plus non-transitivity and no dimension-only cutoff.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "0909.1428" "1QFAC" "Qiu" "Mateus" "Sernadas" "2106.01853" "MO-1QFA" --max-per-file 5 --max-total 15`
   - Result: `0` hits across `0/451` files (note: output truncated at top to `gh`; verified `isitsolved` clean).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"0909.1428"`, `"1QFAC"`, `"MO-1QFA equivalence"`, `"Qiu Li Mateus"` -> `0` relevant hits.
3. **Published Version & Citation Tracking (`DOI:10.1016/j.jcss.2014.06.008`, *JCSS* 81(2):359–375, 2015):**
   - Counts: `OA W2963315980 c=33`, `S2 c=27`, **`OC n=23` — all `16/16` CS/quantum OC citers resolved** (`7` remaining are `andp`, `fphy`, `electronics`, `app`, `ijim`, `rs-4721498`):
     - `2025-12` `10.1016/j.jcss.2025.103659` (`arXiv:2112.03746`, Xiao–Qiu, state complexity — abstract verified).
     - `2026` `10.1016/b978-0-44-327704-7.00010-4` (Qiu, book chapter *Quantum computing models*).
     - `2024-09` `10.1093/comjnl/bxae089` (Díaz-Caro–Villagra, classically time-controlled QA).
     - `2023-11` `10.1017/s0960129523000373` (`arXiv:2111.14041`, Qiu, learning QFA with queries — abstract verified).
     - `2019` `10.1051/ita/2018020` (2-way multihead QFA), `10.3390/quantum1020022`.
     - `2017` `10.1016/j.tcs.2016.12.025` (promise problems), `10.1016/j.ipl.2016.12.002` (phase estimation).
     - `2016` `10.1016/j.tcs.2015.09.031` (lower bounds on semi-QFA).
     - `2015` `10.1016/j.jcss.2015.01.001` (hybrid QFA), `10.1016/j.ic.2015.07.001` (quantum Markov chains equivalence), `10.1017/s0960129515000158` (distributed DJ), `10.1142/s0129054115500215` (`1404.1689`, exact acceptance).
     - `2014` `10.1007/978-3-319-13350-8_18` (`1407.7342`, query vs state complexity).
   - **2025–2026 HTML checks:**
     - `arXiv:2106.01853v6` (Nosan–Pouly–Worrell–Zuleger): `1QFAC=0`, `MO-1QFA=0`, `0909.1428=0`.
     - `arXiv:2608.29319v1` (*Emptiness Problem for QFACs*, Aug 2026): cites `0909.1428` once in §1 only (`1QFAC=0`, `MO-1QFA=0`; no `ε`-equivalence theorem).
     - `arXiv:2604.07058v2` (*Classical simulation state cost*, Aug 2026): strict-cutpoint state cost `n^2 + 1` only.
4. **GitHub (`gh search code`):** `"0909.1428"`, `"1QFAC" "equivalence"` -> `joshlf/pnp` `OneWayQFA` (exact/closure/piecewise-testable only, no `1QFAC` `ε`-equivalence).
5. **Web Search (`google_search`, 7 queries):** `"0909.1428" OR "1QFAC" "equivalence" "epsilon" OR "approximate" OR "decidable"`, `"MO-1QFA" "approximate equivalence" OR "ε-equivalence" OR "epsilon-equivalence"`, `"quantum finite automata with classical states" "equivalence" "decidable" OR "approximate"`, `"Zariski closure" "1QFA" OR "1QFAC" OR "quantum finite automata" "equivalence"`, `"Nosan" "Pouly" "Worrell" "Zuleger" "quantum" OR "automata" OR "equivalence"`, `"State complexity of one-way quantum finite automata together with classical states"`, `"Learning quantum finite automata with queries" "Qiu" "equivalence" OR "epsilon"` -> `0` prior decidability results.

## Uncovered Gaps

- Full text of paywalled `Li & Feng (2015)` (`10.1016/j.ic.2015.07.001`, quantum Markov chains exact equivalence), `Li & Feng (2015)` (`10.1016/j.jcss.2015.01.001`), and `Qiu (2026)` book chapter (`10.1016/b978-0-44-327704-7.00010-4`) not read in full.
- `OA` & `S2` `/citations` queries hit HTTP `429` (`~10` non-OC citers of `W2963315980` outside `OC`'s `23` remain unlisted; Gate 3 should pull `OA cites:W2963315980` once rate-limit clears).
- Note exact journal citation **`J. Comput. Syst. Sci. 81(2):359–375, 2015, DOI:10.1016/j.jcss.2014.06.008`** for `TARGET.md`.
- X/Twitter not directly browsed (web search only).
