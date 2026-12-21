# Gate 3 Final Independent Novelty Receipt — `watch-4`

- **Target:** `targets/goller-0912.4117-ocp-ef-data-pnp/` — Stefan Göller & Markus Lohrey, *"Branching-time model checking of one-counter processes"*, `arXiv:0912.4117v2` (`2009-12-21`, rev. `2010-02-03`, **17.0 yr old**), *STACS 2010*, LIPIcs **5**:405–416 (`doi:10.4230/LIPIcs.STACS.2010.2472`), companion `arXiv:0909.1102v1`, journal *SIAM J. Comput.* **42**(3):884–923 (2013, `doi:10.1137/120876435`), building on `GoMaTo09` (*LICS 2009*, pp. 235–244, `doi:10.1109/LICS.2009.37`): exact data complexity of fixed-formula `EF` over OCPs/OCNs (`P^{NP[log]}`-hard vs `in P^{NP}`; proved **`P^{NP}`-complete**, even for OCNs and a single $\exists X$-free pure-`EF` formula $\varphi_0$, plus action-labeled $\varphi_0^{\mathrm{act}}$ and constant min/max-depth `MMA` dag-formulas).
- **Independence:** `author=attack-2`, `Step-0=watch-1`/`goller-lit`, `Gate 1=check-1`, `Gate 2=watch-3`, `blind Pro audit=audit-2` (`AUDIT.md` R2 `PASS`, helper `goller-audit-lit`), **`Gate 3=watch-4`** (strictly independent of all prior roles).
- **Checked at:** `2026-12-21T17:10:18Z`–`2026-12-21T17:12:01Z`
- **Verdict:** **`PASS` (FINAL)** — zero prior resolutions across 2009–2026; **closed ALL 3 `watch-3` `DataCite` timeouts, `HexagonMath` DNS gap, `Figshare`, `S2 15/15` (`SICOMP 2013`) & `19/19` (`STACS 2010`), and inspected `ZN`/`GH`/`DC` hits on `"Min-Max Arithmetic"` & `"one-counter" AND "P^NP"`.**

## Findings & Closed Residuals

1. **Mandatory `DataCite` + `Zenodo` APIs (`#1171`) — ALL `HTTP 200`:**
   - **DataCite (closed ALL 3 `watch-3` timeouts):**
     - `"10.1109/LICS.2009.37"`: `2/2` (`LIPIcs.ICDT.2026.13` *Complexity of Evaluating GQL Queries* [already cleared as `FLP26` by `goller-audit-lit`], `LIPIcs.FSTTCS.2018.32` *Parikh Property for Weighted CFGs*).
     - `"one-counter" AND "branching-time" AND "complexity"`: `4/4` (all self or `.src`-scanned `1409.5681`).
     - `"one-counter" AND "P^NP"`: `6/6` (`2411.08815` *Learning real-time one-counter automata* [distinct], `CONCUR.2024.17`/`2408.11908` [`.src`-scanned], `2308.03308` [`.src`-scanned], `0909.1102` self, `1205.1473` [`.src`-scanned]).
     - `"Min-Max Arithmetic"`: `7/7` (all unrelated: `2609.37459` SZZB family, `dryad.5tb2rbpc7` cooling water, `2406.04936` quantitative quantifiers, `1908.05220` maximally additively reducible sets, `1101.4733` scheduling interfaces, `zenodo.5736906/5736907` amoeba figs).
     - `"0912.4117"`, `"0909.1102"`, `"10.1137/120876435"`: `0/0/0`.
   - **Zenodo (`5/5` `HTTP 200`):** `"0912.4117"=0`, `"0909.1102"=0`, `"one-counter" AND "EF"=0`, `"Göller" AND "Lohrey"=0`, `"Min-Max Arithmetic"=1` (inspected `ZN 11998933` — cooling water inorganic salts FP).

2. **Citation Graphs (`S2`, `OCv2`, `OA` single-work):**
   - **`S2 /citations` (`HTTP 200`):**
     - `DOI:10.1137/120876435` (*SICOMP 2013*): **`15/15` (`next=None`)**; 2022+ items are `2408.11908` (`CONCUR.2024.17`, `.src`-scanned), `DubslaffWF24` (`s10270-024-01159-z`, *Lazy model checking for recursive state machines*, cleared by `goller-audit-lit`), and `2308.03308` (`FSTTCS.2023.19`, `.src`-scanned).
     - `DOI:10.4230/LIPIcs.STACS.2010.2472`: **`19/19` (`next=None`)**.
   - **`OCv2`:** `10.1137/120876435=9`, `10.4230/LIPIcs.STACS.2010.2472=2`, `10.1109/LICS.2009.37=17` (all resolved at G2/`goller-audit-lit`).
   - **`OA` single-work (`HTTP 200`):** `W2078894460` (`GL13` *SICOMP 2013*, `c=20`, `2026:1`), `W2962794883` (`STACS 2010`, `c=16`, `2023:1`).

3. **Closed `HexagonMath`, `HAL`, `Figshare`, `GitHub`, Local Watch, `arXiv`, & `search_web`:**
   - **`HexagonMath`:** `0/0/0/0` (`0912.4117`, `one-counter EF data complexity`, `Min-Max Arithmetic`, `Göller Lohrey`).
   - **`HAL`:** `0/0/0`. **`Figshare`:** `5/5` unrelated FPs (`0912.4117`), `0` (`Min-Max Arithmetic`).
   - **`GitHub`:** `0` (`0912.4117`, `one-counter EF`), `1` (`digroMan/min-max-arithmetic-mean` — basic arithmetic mean calculator FP).
   - **`novelty_grep.py`:** `0/341` files. **`arXiv`:** `0912.4117` unchanged `v2`, `0909.1102` unchanged `v1`; `"Min-Max Arithmetic"` returned only unrelated `1908.05220v1`; `"1-VASS"`/`"one-counter" AND "EF" AND "data complexity"` returned `0` matching entries.
   - **`search_web`:** checked `10.1137/120876435` (2024–2026), `"Min-Max Arithmetic"` + `P^{NP}`/`one-counter`, and `Vester 2015` (*ATVA 2015*, `10.1007/978-3-319-24953-7_27`) — zero resolutions of fixed-`EF` data complexity. Note Anthony W. To's 2010 PhD thesis (`Prop. 8.6.4` / `Table 9.1` p. 202) and Haase's 2012 DPhil thesis were already directly PDF-checked and cleared by `audit-2`/`goller-audit-lit`.

## Disclosed Residuals

- **Paywalled / unretrieved full PDFs:** `GL13` *SICOMP 2013* (`10.1137/120876435` — closed in OpenAlex, checked via 2014–2026 citers), `Vester 2015` (*ATVA 2015*, `10.1007/978-3-319-24953-7_27`), `GHOW 2012` (`10.1007/978-3-642-28729-9_27`), `GHOW 2010` (`10.1007/978-3-642-14162-1_48`), `Li 2020`, `Feng 2020`.
- **`OA filter=cites:`:** `HTTP 429` until `~2026-12-22T04:40Z` (`W2078894460` `2026:1` unenumerated vs `S2 15/15`; note `ICDT 2026.13` `FLP26` was independently found via `DataCite` and checked by `goller-audit-lit`).
- **`isitsolved_watch.py`:** `0912.4117` returned `{}`, then `isitsolved.com` refused connection (`Errno 61`) on 3 subsequent queries (already returned `{}` at G2 for `0912.4117`/`0909.1102`).
- **`DBLP`:** non-JSON / bot gate (not bypassed).
- Off-arXiv manuscripts/theses/private repos not indexed in the above APIs.
