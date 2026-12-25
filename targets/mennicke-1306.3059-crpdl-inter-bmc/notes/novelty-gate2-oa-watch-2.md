# Gate 2 OpenAlex Addendum — `mennicke-1306.3059-crpdl-inter-bmc`

- **Reviewer:** `watch-2` (same G2 watcher as `notes/novelty-gate2-watch-2.md`; fresh G3 watcher untouched)
- **UTC timestamp:** `2026-12-24T05:37Z–05:40Z`
- **Verdict:** **PASS (confirmed)** — `0` prior `EXPSPACE`-hardness / `∉ PSPACE` proofs for `BMC(CFM, CRPDL + ∩)` surfaced.
- **Note:** `TARGET.md` not edited (per `#858`).

## OpenAlex `filter=cites:` Result
- Work: `W1967985135` (`doi:10.2168/LMCS-9(2:12)2013`), `cited_by_count=9`, **`filter=cites:W1967985135` returned `9/9` (`HTTP 200`)** — `6` already in prior G2 receipt, **`3` newly listed**:
  1. `2015` **Roy Mennicke PhD Thesis** (`W2284219488`, *Model Checking Concurrent Systems Using Temporal Logics*, `db-thueringen.de/servlets/MCRFileNodeServlet/dbt_derivate_00032707/...`) — returned `23,561` B HTML page (`<!doctype html>...`, not direct PDF; not bypassed). **Top priority G3 check if retrievable directly via browser/sanctioned link!**
  2. `2020` **Marie Fortin PhD Thesis** (`10.70675/28e7099dz8eecz4321zb1c3z8f37bc060d65`, `theses.hal.science/tel-03079438v1/...`) — **timed out (`HTTP 0`)**.
  3. `2018` Bollig, Fortin, Gastin (`10.4230/lipics.concur.2018.7`, *It Is Easy to Be Wise After the Event*) — conference version of `arXiv:1804.10076` (already scanned in prior G2 receipt).
- Also retried `2014` C. Aiswarya PhD thesis (`10.70675/1ec371b3z0fc0z4aa0zaa7bz250f78cf7745`, `theses.hal.science/tel-01015561v1/document`): **timed out (`HTTP 0`)**.

## Remaining G3 Residuals
- **Roy Mennicke (2015) PhD thesis** (`W2284219488`, HTML landing page on `db-thueringen.de`), **Marie Fortin (2020)** thesis (`tel-03079438v1` timeout), **C. Aiswarya (2014)** thesis (`tel-01015561v1` timeout), plus prior G2 residuals (`j.jcss.2020.06.006`, `j.jal.2014.05.001`, Kuske–Muscholl 2021 handbook, Mennicke *MFCS'14* `978-3-662-44522-8_37`, `CR`/`S2`/`arXiv` 429).
