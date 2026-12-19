# Gate 2 Novelty Receipt — `duris-tr11-107-npbfa-logspace`

- **Checked UTC:** `2026-12-12T02:10:00Z`
- **Checker:** `watch-1` (assigned per `#409`)
- **Verdict:** **`PASS`** (0 prior proofs of $\bigcup_{k \ge 1} \mathcal{L}(k\text{-NPBFA}) \subseteq \mathsf{L}$ or resolution of `TR11-107` §3.3 found across all checked sources)
- **Exact Target:** Pavol Ďuriš (`ECCC TR11-107` §3.3 p. 8, 2011; `doi:10.2478/v10294-012-0003-5`) / Ibarra & Ravikumar (*TCS* 356(1–2):190–199, 2006, `doi:10.1016/j.tcs.2006.01.030`): $\bigcup_{k \ge 1} \mathcal{L}(k\text{-NPBFA}) \subseteq \mathsf{L} = \mathsf{DSPACE}(O(\log n))$ (generalizing Kane 2010 `arXiv:1012.1336`), so some `k-NPBFA` accepts an `NL`-complete language iff `L = NL`.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 453 files):**
   - Terms: `"TR11-107" "0003-5" "01.030" "NPBFA" "DPBFA" "PBFA" "partially blind" "Ibarra" "Ravikumar" "1012.1336"` -> `21` lines across `10/453` files (`arXiv:2612.09554v1` Petri net controlled grammars — checked verbatim, pushdown VASS / membership in `P` for fixed `k` w/o erasing/cyclic, orthogonal to `k-NPBFA ⊆ L`; rest unrelated substring hits). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"TR11-107" "NPBFA" "partially blind" "Ibarra" "1012.1336"` -> all five empty `{}`. **0 collisions.**
3. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`, 369 reports through `TR26-370`):**
   - Regex `partially blind|npbfa|duris|ďuriš|ibarra|ravikumar|tr11-107|1012\.1336|unary subset` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'(all:"partially blind" OR all:NPBFA OR all:PBFA) AND (all:logspace OR all:"log space" OR all:DSPACE OR all:NL OR all:NSPACE)'` -> `0` results.
   - `'all:"reversal-bounded" AND all:"logspace" AND all:"one-way"'` -> `0` results.
5. **Citation Tracking (live Crossref / OpenCitations / OpenAlex):**
   - **`Ibarra–Ravikumar 2006` (`doi:10.1016/j.tcs.2006.01.030`):** `CR=8`, **`OC=8/8` ALL resolved via OpenCitations meta API:**
     - `2009-06` `10.4204/eptcs.1.9` (`arXiv:0906.3051`, Holzer–Kutrib–Malcher survey; `OC=14`)
     - `2012-05` `10.2478/v10294-012-0003-5` (Ďuriš 2012 itself; `CR=0, OC=0`!)
     - `2010-11` `10.1016/j.ic.2010.07.004` (universe/disjointness/containment for simple machines)
     - `2011-01` `10.1016/j.tcs.2010.08.024` (Holzer–Kutrib–Malcher *TCS* survey; `OC=41`)
     - `2009-08` `10.1016/j.tcs.2009.05.001` (Watson–Crick automata descriptional complexity)
     - `2008-12` `10.1016/j.tcs.2008.08.027` (Alan Deckelbaum, *Simulating One-Reversal Multicounter Machines By Partially Blind Multihead Finite Automata*; `OC=0`!)
     - `2018` `10.1063/1.5041659` (Watson–Crick Petri net)
     - `2012` `10.1007/978-3-642-31606-7_33` (modulo counters & nondeterministic counter bounds)
     - **0 prior `k-NPBFA ⊆ L` proofs.**
   - **`Kane 2010` (`arXiv:1012.1336`):** `OA W2137976934 c=20` (`S2` HTTP 429; web search surfaces `2011.03819v1` Subset Sum, `2307.01285v1` Max Cut on clique expressions, `panni/subset.pdf` — all distinct from `k-NPBFA`).
6. **Live GitHub Search (`gh search code`):**
   - `'"NPBFA"'`, `'"TR11-107"'`, `'"partially blind" "logspace"'` -> `0` hits.
7. **Web Search (`google_search`, 8 queries):**
   - `"partially blind" "multihead" "logspace" OR "DSPACE(log" OR "NSPACE(log"`
   - `"NPBFA" OR "k-NPBFA" "logspace" OR "NL-complete" OR "L ="`
   - `"Unary Subset-Sum" OR "Kane" "1012.1336" "blind" OR "counter" OR "multihead" OR "automata"`
   - `"Ibarra" "Ravikumar" "10.1016/j.tcs.2006.01.030" OR "On partially blind multihead finite automata" "logspace" OR "NL"`
   - `"Deckelbaum" "Simulating One-Reversal Multicounter Machines" "logspace" OR "NL" OR "space"`
   - `"reversal-bounded" "multicounter" "in L" OR "logspace" OR "DSPACE(log" OR "deterministic logspace"`
   - `"NCM(" OR "1-reversal" "counter machine" "logspace" OR "DSPACE(log" OR "in L"`
   - `"one-way" "counter machine" "blind" "in L" OR "logspace" OR "DSPACE(log"`
   - Result: **0 prior proofs of `k-NPBFA ⊆ L`** (`arXiv:2606.13758` June 2026 puts finite-turn NPDA + reversal-bounded counters in `NLOG`, not `L`).

## Uncovered Gaps (for Gate 3)

- `S2`/`OA` `cites:` for `Kane (2010)` (`W2137976934`, `c=20`) returned HTTP `429` — verify all `20/20` citers of Kane 2010 during Gate 3 if rate limits reset (also sample recent `2020–2026` citers of `10.1016/j.tcs.2010.08.024`, `OC=41`, and note `Ibarra & McQuillan` 2024 `csjm.v32.20` is decidability/closure, distinct).
- Note interesting potential corollary to mention in `PROOF.md`: combined with `Deckelbaum (TCS 2008, 10.1016/j.tcs.2008.08.027)` (*if* Deckelbaum's simulation is constant-head for constant-counter!), `k-NPBFA ⊆ L` might also bear on fixed-counter one-reversal NCMs (worth checking before making any claim — do NOT claim without verifying!).
