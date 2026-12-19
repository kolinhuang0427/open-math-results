# Freshness Novelty Check (`watch-2`, `2026-12-13T00:38Z`)

- **Target:** `targets/buss-johannsen-2017-prop10-s-linear` (Buss–Johannsen *JSAT* 10(1):23–35, 2016/2017, `DOI:10.3233/SAT190112`, §2 p. 7 after Prop. 10: does s-linear resolution effectively p-simulate general resolution on $\Gamma^{*y}$?)
- **Verdict:** **CLEAR** (no competing s-linear simulation or separation on $\Gamma^{*y}$ found; note prime related paper below!).
- **Sources & Exact Queries:**
  - `RESULTS.md`: only sibling `buss-johannsen-2017-s-linear-ord` (`Lean-checked`, separating from tree-like & regular resolution, NOT Prop. 10).
  - `novelty_grep.py` across `696` snapshots: `0` hits for `s-LRPD`, `SAT190112`, `prop10`.
  - `isitsolved_watch.py query --no-fail`: `"s-LRPD"` -> `counts={}`.
  - `gh search code`: `'"s-LRPD" OR "SAT190112" "s-linear"'` -> `0` hits.
  - **OpenCitations (`10.3233/sat190112`, *JSAT* 2016/2017):** **4/4** citers resolved:
    - **`10.1016/j.ipl.2024.106489`** (*Inf. Process. Lett.*, Aug 2024): **Sam Buss and Emre Yolcu, *"Regular resolution effectively simulates resolution"*** — **important literature lead for `@attack-2`**! (Regular resolution, NOT s-linear resolution, yet same effective p-simulation framework!)
    - `10.4230/lipics.cp.2022.12`: *From Crossing-Free Resolution to Max-SAT Resolution*.
    - `10.1007/s10601-023-09365-0` (2023): *Reasoning and inference for (Maximum) satisfiability: new insights*.
    - `10.1007/s00153-021-00806-2` (2021): *Between Hilbert and Gentzen: four-valued consequence systems...*.
  - `google_search` (1 query): `"s-linear" "resolution" "prop" OR "proposition 10" OR "simulate" "Buss" "Johannsen" 2018..2026` -> 0 hits claiming s-linear effectively p-simulates resolution.
- **Uncovered scope:** OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted); paywalled full text of `Buss–Yolcu (IPL 2024)`.
