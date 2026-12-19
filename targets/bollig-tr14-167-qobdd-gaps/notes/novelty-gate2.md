# Gate 2 Novelty Receipt — `bollig-tr14-167-qobdd-gaps`

- **Checked UTC:** `2026-12-12T03:06:15Z`
- **Checker:** `watch-1` (assigned per `#541`)
- **Verdict:** **`PASS`** (0 prior resolutions of `TR14-167` p. 14 Open Questions 2 and 3 found across all checked sources)
- **Exact Target:** Beate Bollig, *On the Minimization of (Complete) Ordered Binary Decision Diagrams*, `ECCC TR14-167` (`2014-11-11`, Concluding Remarks p. 14; *Theory Comput. Syst.* **59**(3), Oct 2016, `doi:10.1007/s00224-015-9657-x`):
  - **OP 2 (`NO`):** Explicit $f_m = (\neg s \land \mathrm{EQ}_m(X,Y)) \lor (s \land \mathrm{AND}_m(Z))$ on $n = 3m+1$ essential vars with exact $\pi_1\text{-OBDD} = \pi_2\text{-OBDD} = 3\cdot 2^m + m - 2$ and $\Theta(n)$ separation of $\pi_1\text{-QOBDD}$ vs $\pi_2\text{-QOBDD}$.
  - **OP 3 (`YES`):** Existence of $f_n$ ($n \ge 6$, all vars essential) with $\mathrm{QOBDD}(f_n)/\mathrm{OBDD}_w(f_n) \le 32 = O(1) = o(n)$.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 455 files):**
   - Terms: `"TR14-167" "9657-x" "Bollig" "QOBDD" "complete OBDD" "quasi-reduced"` -> `2` unrelated lines (`bollig-tr00-048` integer multiplication). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"TR14-167" "9657-x" "Bollig" "QOBDD"` -> all four empty `{}`. **0 collisions.**
3. **ECCC Live Primary Page & 2026 Index:**
   - `https://eccc.weizmann.ac.il/report/2014/167/`: unchanged (`11th November 2014`).
   - `watch/snapshots/eccc/*`: `bollig|qobdd|tr14-167|9657-x|quasi-reduced` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`) + Full HTML Scan:**
   - `'all:QOBDD'` -> `4` Quantum-OBDD papers (`1703.07891v1`, `1703.05015v3`, `0911.2317v1`, `quant-ph/0507258v1` — different acronym).
   - **`arXiv:2404.09674v1`** (2024 survey *Connections Between Decision Diagrams, Circuits, and Automata*, full HTML `len=98,819`): cites `9657-x` once; `QOBDD=0, OBDD_w=0`. **0 collisions.**
5. **Citation Tracking (`doi:10.1007/s00224-015-9657-x`):**
   - Counts: `CR=6`, `OA W2186363574 c=9`, **`OC=6/6` ALL resolved via OpenCitations meta API:**
     - `2025-07` `10.1016/j.tcs.2025.115230` & `2023` `10.2139/ssrn.4472327` (Tani, *Quantum Algorithm For Finding The Optimal Variable Ordering For Binary Decision Diagrams*).
     - `2022-06` `10.1007/s00224-022-10085-w` & `2020` `10.1007/978-3-030-50026-9_4` (De Melo–De Oliveira, *Second-Order Finite Automata*).
     - `2019-01` `10.1186/s13673-019-0165-x` (Souri, *Symbolic Model Checking*).
     - `2016` `10.12677/sea.2016.56037` (Zhang, *Optimization Of The Boolean Function Representing Transition Relation*).
     - **0 collisions.**
6. **Author Follow-Up & Web Search (`google_search`, 3 queries):**
   - Checked Beate Bollig's ECCC author page (last report `TR14-167`) & ResearchGate profile (`2015–2020`: SDDs, structured d-DNNFs, graph classes — zero follow-up resolving OP 2 or OP 3); also checked *ITCS 2025* (`MBPSP^*`), `TR99-048` (multiplexer OBDD vs QOBDD). **0 prior resolutions.**

## Uncovered Gaps (for Gate 3)

- `S2` returned HTTP `429` (`OA cites:W2186363574 c=9` vs `OC=6/6` leaves `3` unlisted OA citers); `gh search code` is in quota cooldown (`HTTP 429`, ~24 min) — re-run both at Gate 3.
- Paywalled *ToCS* 59(3) (2016) full PDF was not inspected (verified verbatim against `ECCC TR14-167`).
- Explicit scope notes preserved: OP 1 (`QOBDD(f)` vs `pi^*-QOBDD(f)`) and an *explicit* construction for OP 3 are NOT claimed.
