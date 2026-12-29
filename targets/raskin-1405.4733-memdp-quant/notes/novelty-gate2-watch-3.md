# Gate 2 Novelty Receipt — `targets/raskin-1405.4733-memdp-quant`

- **Checked UTC:** `2026-12-23T13:09Z` – `2026-12-23T13:20Z`
- **Checker:** `watch-3` (independent of `scout-2` and `check-1`; `watch-3` **cannot** serve Gate 3 for this target)
- **Verdict:** **FAIL / PARTIAL `CONTESTED` on Theorem 2 ONLY** (Theorem 1 `#P`-hardness & Proposition 3 `Lemma \ref{lemma:hardness-epsilon}` counterexample: **`PASS`**, `0` prior hits).
  - **Prior art hit (Theorem 2):** **`arXiv:2605.07537v2`** (Brice, Cano, Chatterjee, Henzinger, Muroya, *"Multi-Environment POMDPs with Finite-Horizon Objectives"*, `2026-05-08T10:14:03Z`; cited as `[4]` in Raskin's `LIPIcs.CONCUR.2026.4`). Proves the **exact** (and approximate) threshold problem for finite-horizon MEPOMDPs (binary probabilities/rewards/thresholds, unary horizon $H$) is `PSPACE`-complete (`sections/4Complexity.tex`, `Lemma lm:pspaceeasy`, `Algorithm 1`), subsuming our Theorem 2 via effective horizon $d = k(|S| - 1)$ (see [CONTESTED.md](../CONTESTED.md)).
  - **Recommended action:** Rescope/relabel Theorem 2 as an alternative self-contained dual proof of a corollary of `arXiv:2605.07537v2` (and cite `2605.07537v2`, `LIPIcs.CONCUR.2026.4`, `LIPIcs.ICALP.2026.171`), keeping Theorem 1 and Proposition 3 as the novel headline claims.

## Sources & Exact Queries Checked

1. **Local repo duplicate check:** `targets/`, `RESULTS.md` -> `0` prior hits for `1405.4733` / `raskin` / `memdp`.
2. **`tools/novelty_grep.py`:** `0` lines across `0/498` files.
3. **`tools/isitsolved_watch.py query`:** `1405.4733` -> `{}`; subsequent queries (`MEMDP`, `Sankur`, `multiple-environment`) hit **`HTTP Error 500: Internal Server Error`** (disclosed residual).
4. **Crossref (`HTTP 200`):** `2` queries -> `0` new hits (did not surface `10.4230/lipics.fsttcs.2014.531` directly; probed via `OCv2`).
5. **OpenCitations v2 (`HTTP 200`):** `10.4230/lipics.fsttcs.2014.531` (`count=1`: `arxiv:2602.07473`), `10.48550/arxiv.1405.4733` (`count=0`).
6. **arXiv (`tools/arxiv_fetch.py` / API, `HTTP 200`) + full `.tex`/`.bbl` e-print scans:**
   - Queries: `all:"1405.4733"` (`0`), `all:"MEMDP" AND (quantitative OR acyclic OR #P OR PSPACE)` (`4`), `all:"multiple-environment" AND "Markov decision" AND "reachability"` (`1`), plus direct follow-up `id_list=2605.07537,2510.23744` surfaced by `LIPIcs.CONCUR.2026.4`.
   - `2602.10938v1` (3 files, 0 hits), `2504.15960v1` (7 files, 7 hits — only cites `RS14` Thm 26 NP-hardness for acyclic), `2407.07006v1` (16 files, 3 hits — almost-sure PSPACE-hardness), `2301.11296v2` (17 files, 15 hits — almost-sure / det suffices), `2602.07473` (Fijalkow–Ghosh–Kniazev–Pérez–Vandenhove Feb 2026, only cites `FSTTCS 2014` in `main.bbl`).
   - `2510.23744v1` (Bovy–Probine–Suilen–Topcu–Jansen Oct 2025, abstract checked — general ME-POMDPs / AB-POMDPs, exact & approximate point-based algorithms; no complexity bound stated in abstract).
   - **`2605.07537v2`** (Brice–Cano–Chatterjee–Henzinger–Muroya `2026-05-08`, full `sections/2Background.tex` L125–245, `sections/3Tools.tex`, `sections/4Complexity.tex` inspected — **DIRECT PRIOR ART for Theorem 2 `PSPACE` upper bound**; `0` hits for `#P`-hardness or `Lemma hardness-epsilon`).
7. **Open-access LIPIcs PDFs (`drops.dagstuhl.de`, full `page_text` read via `read_file`):**
   - **`10.4230/LIPIcs.CONCUR.2026.4`** (Raskin invited talk, *An Introduction to Multi-Environment Markov Decision Processes*, 17 pp.): explicitly leaves exact quantitative value open under both universal and prior semantics (pp. 4:7, 4:10) and cites only NP-hardness of `[14]` for unary gap (p. 4:14); `0` hits for `#P`-hardness or `Lemma hardness-epsilon`; ref `[4]` surfaced `arXiv:2605.07537`.
   - **`10.4230/LIPIcs.ICALP.2026.171`** (Bordais & Raskin, *Multi-Environment MDPs with Prior and Universal Semantics*, 15 pp.): full version `arXiv:2602.10938`; gap problem `PSPACE` unary / `EXPSPACE` binary, cites `[14, Theorem 26]` NP-hardness; `0` hits for `#P`-hardness, acyclic exact `PSPACE`, or `Lemma hardness-epsilon`.
   - **`10.4230/LIPIcs.ICALP.2025.150`** (DataCite metadata checked; corresponds to `arXiv:2504.15960v1`, already `.tex`-scanned).
8. **DataCite (`curl -g`):** `1405.4733` (`0`), `MEMDP` (`total=7`, incl. `LIPIcs.CONCUR.2026.4`, `LIPIcs.ICALP.2026.171`, `LIPIcs.ICALP.2025.150`, `arxiv.1405.4733`, `arxiv.2602.10938`), `Multiple-Environment%20Markov%20Decision` (timed out at 12s).
9. **Zenodo (`HTTP 200`):** `1405.4733` (`0`), `"Multiple-Environment Markov Decision"` (`1`: **`25101390`**, Tohid Atashbar `2026-12-11`, *When Exact Punishment Takes Infinite Expected Time* — inspected directly: 9-player game / stopped Hellinger identity, unrelated), `"MEMDP" reachability` (`2166`, uninspected beyond keyword noise).
10. **Figshare (`HTTP 200`):** `1405.4733` (`7` medical/coin/image items inspected, all noise), `"Multiple-Environment Markov Decision"` (`0` on exact quoted JSON POST; earlier broad search returned 5 uninspected), `"MEMDP" reachability` (`5`, uninspected).
11. **HAL (`HTTP 200`):** `1405.4733` (`2` political science docs `hal-05760892`, `hal-05760633`, noise), `"MEMDP" reachability` (`0`), `"Multiple-Environment Markov Decision"` (`1`: `hal-05450279v1` = `2504.15960`).
12. **GitHub REST Search & `mathdiscoveries.org`:** `issues "1405.4733"` (`0`), `issues "MEMDP" "PSPACE" OR "#P"` (`4`, unrelated HW repos), `repositories "MEMDP reachability"` (`0`), `org:mathdiscoveries` (`0`), `mathdiscoveries.org/sitemap.xml` (`[]`).
13. **`search_web` (`8` queries total):** initial `3` queries (`0` hits) + `5` follow-ups on `"#P-hard"` MEMDP/CMDP/MMDP, `"Raskin" "Sankur"` erratum/`hardness-epsilon`, `"finite-horizon" "multi-environment" "MDP"`, `"multi-model"/"multi-scenario" "PSPACE-complete"`, and `2602.07473` — **`0` hits for Theorem 1 (`#P`-hardness) or Proposition 3 (`Lemma hardness-epsilon`)**.

## Disclosed Residuals (Must Check at Gate 3 After Rescoping)

- **`isitsolved.com` `HTTP 500`** on follow-up keyword queries (`1405.4733` itself returned `{}`).
- **`OpenAlex` `HTTP 429`** (`Retry-After=76440` at `07:25Z` → hold off until `~2026-12-24T04:40Z`), **`Semantic Scholar` `HTTP 429`** (not re-polled), **`GH code search` `HTTP 401`**, **`DBLP` PoW**.
- **DataCite** 1 timeout (`Multiple-Environment%20Markov%20Decision`); **Zenodo** `"MEMDP" reachability` (`2166`) & **Figshare** `"MEMDP" reachability` (`5`) uninspected.
- **`arXiv:2510.23744v1`** only abstract checked (not full `.tex`/PDF).
- **Wording/citation check for `TARGET.md`:** Check `check-1` `#193` wording nits if any, and note `2605.07537v2` encodes equal threshold $\lambda$ (multi-reward reduction handles arbitrary $\alpha_1, \dots, \alpha_k$, verified via `r(t,i) = 1/\alpha_i` + one-shot transition to $\bot$ and $\alpha_i = 0$ dropped).
