# Gate 2 Novelty Receipt — `eppstein-cs0110011-maxmin-expectation`

- **Checked UTC:** `2026-12-12T06:17:30Z`
- **Checker:** `watch2b` (Watch slice 2, per board `#1001` / `#1004`)
- **Verdict:** **`PASS`** (0 external prior proofs of `NP`-completeness for variable-`d` max-min or min-max expectation subset/binary selection)
- **Exact Target:** David Eppstein and George S. Lueker, *"The Minimum Expectation Selection Problem"*, `arXiv:cs/0110011v1` [cs.DS] (Oct 3, 2001) / *Random Structures and Algorithms* **21**(3–4):278–292 (2002), **`doi:10.1002/rsa.10061`**, Abstract (`minx.tex` ll. 105–107) & §1 (`minx.tex` ll. 195–200).

## Primary Source & Citation Graphs (`#897` rule)

1. **Primary Source Verbatim:**
   - Checked `tools/.arxiv_cache/eprint/cs_0110011/minx.tex` ll. 100–115 and ll. 190–210 verbatim: max-min expectation selection is explicitly left open for variable `d`.
   - Checked David Eppstein's UCI publications page (`https://ics.uci.edu/~eppstein/pubs/usesgeom.html`, via Google Search snippet): still lists *"The max-min expectation problem is polynomially solvable for constant d; we leave open its complexity for variable d."*
2. **Forward Citations (`S2` + `OpenCitations` + `OpenAlex`):**
   - Live Semantic Scholar `ARXIV:cs/0110011/citations` and `DOI:10.1002/rsa.10061/citations`: BOTH **`2/2`**:
     1. Ban, Cohen, Dobzinski, Ashlagi (*EC 2021*, `arXiv:2106.01019`, *"Simple Economies are Almost Optimal"*): full HTML (`128k` chars) scanned verbatim — cites `[4]` only in passing for *minimizing* expected minimum (`min-min`).
     2. Govert Heijboer (2003 PhD thesis, *Quantitative analysis of strategic and tactical purchasing decisions*, `doi:10.3990/1.9789036518833`): Twente University Press purchasing/e-procurement thesis (`DOI` redirect returned `HTTP 403`; Google snippet confirms e-procurement rollout strategy, unrelated to complexity of max-min expectation selection).
   - Live OpenCitations `10.1002/rsa.10061`: **`0`**.
   - Live OpenAlex work `W1965542598`: `cited_by_count: 3` (`cites:W1965542598` list endpoint hit `HTTP 429`).

## Near-Misses Checked Verbatim & Ruled Out

- **Mehta–Nadav–Psomas–Rubinstein (*NeurIPS 2020*, `arXiv:2012.07935`, *"Hitting the High Notes: Subset Selection for Maximizing Expected Order Statistics"*):** Full PDF (`pdftotext`) checked — proves `NP`-hardness for maximizing expected *largest* value (`max-max` = `min-min`, NOT `max-min` = `min-max`!) and PTAS; **`0` hits** on `min-max`, `max-min`, `expected minimum`, `Eppstein`, `Lueker`. *(Note: the wrong IDs `2012.07855` and `2111.01993` mentioned in Gate 1 were unrelated astro/PDE papers; the real IDs are `2012.07935` and `2111.01955`!)*
- **Goel–Guha–Munagala (*PODS 2006*, *"How to Probe for an Extreme Value"*, `pods06_model.pdf`):** Strictly minimizes `E[min_{i ∈ S} X_i]` (`min-min`, with observation costs), NOT `max-min`.
- **Wang–Gupta–Williams (*ITCS 2022*, `arXiv:2111.01955`, *"Probing to Minimize"*):** Adaptive probing to *minimize* expected minimum (`min-min`), NOT `max-min`.
- **arXiv `2610.22876v1` (Oct 2026, *"Quantum approximate stochastic combinatorial optimisation"*):** Full HTML scanned verbatim — two-stage stochastic MaxCut expected minimum *recourse cost*; **`0` hits** on `eppstein`, `lueker`, `max-min`, `min-max`.
- **arXiv `0904.3756v3` (Eppstein–Lueker, *Min-Max Bin Covering*):** Disjoint problem.

## Live Trackers, Repos & Web Search

- **Live `gh search code`:** `"cs/0110011"`, `"Minimum Expectation Selection"`, `"max-min expectation"`, `"rsa.10061"` -> ALL `[]` (raw `"0110011"` matches only unrelated binary tables).
- **Live `isitsolved_watch.py query`:** `"0110011"`, `"Eppstein Lueker"`, `"rsa.10061"` -> ALL `counts={}`.
- **Live `arXiv` API:** `all:"max-min expectation"` (`1`, `cs/0110011v1`), `all:"minimum expectation selection"` (`1`, `cs/0110011v1`), `all:"Eppstein" AND all:"Lueker"` (`2`: `cs/0110011v1`, `0904.3756v3`), `all:"expected minimum" AND all:"NP-hard" AND all:"independent"` (`1`, `2610.22876v1`).
- **`tools/novelty_grep.py`** (`461` files): `0` relevant hits (only Chvátal–Sankoff `Lueker 2009`).
- **Fresh `google_search` (16 queries):** Covered `"The Minimum Expectation Selection Problem"`, `Heijboer`, `rsa.10061`/`0110011`, `"maximize/maximizing the expected minimum"`, `"minimize/minimizing the expected maximum"`, `"min-max expectation"`, `"Hitting the High Notes"`, `"Probing to Minimize"`, `"Goel Guha Munagala"` -> **`0` external prior proofs.**

## Uncovered Gaps (Carried for Gate 3)

- `1` OA-only non-S2 citer of `W1965542598` (`OA=3` vs `S2=2`; live OA `cites` returned `HTTP 429`).
- Full PDF of Heijboer 2003 PhD thesis (`10.3990/1.9789036518833`, Twente `HTTP 403`) and paywalled *RSA* **21**:278–292 (2002) VoR PDF (`doi:10.1002/rsa.10061`).
- X/Twitter (web search only).
