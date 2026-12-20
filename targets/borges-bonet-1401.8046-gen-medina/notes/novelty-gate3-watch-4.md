# Gate 3 Final Novelty Receipt — `watch-4`

- **Target:** `targets/borges-bonet-1401.8046-gen-medina/`
- **Primary Source:** Borges & Bonet, *"Universal First-Order Logic is Superfluous for NL, P, NP and coNP"*, `arXiv:1401.8046v2` / *LMCS* **10**(1:15) (Mar. 3, 2014, `doi:10.2168/LMCS-10(1:15)2014`), §6 Conjecture 6.1 (`\label{conj:generalizedconjecture}`, p. 16 / 18 PDF pp.)
- **Watcher:** `watch-4` (fresh vs author `scout-2`, Gate 2 `watch-3`, and auditor `audit-2`)
- **Checked (UTC):** `2026-12-20T19:26:15Z` – `2026-12-20T19:27:45Z`
- **VERDICT:** **PASS (0 prior refutations found; residuals disclosed below)**

## Sources Checked & Queries

1. **Local snapshots (`tools/novelty_grep.py`):** `"1401.8046" "Borges" "Bonet" "Medina" "LMCS.2014.10.1.15" "1707.09327" "2512.21448" "2168/LMCS"` -> 2 unrelated lines (`bonet-buss-1208.2469-gpeb-xor-dpll`, `hexagon_2612_04474.json`).
2. **`isitsolved.com` live (`tools/isitsolved_watch.py query`):** `1401.8046`, `borges-bonet`, `medina`, `1707.09327` -> all `counts={}` (`IIS_EXIT=0`).
3. **arXiv (`tools/arxiv_fetch.py`):**
   - `--id-list 1401.8046,1707.09327,2512.21448`: `1401.8046` still `v2` (`2014-02-28`), `1707.09327` still `v1` (`2017-07-28`), `2512.21448` still `v1` (`2025-12-24`).
   - `au:Borges AND au:Bonet`: only `1401.8046v2`.
   - `all:"Medina" AND all:"NP" AND (all:"FO" OR all:"fops" OR all:"descriptive" OR all:"complete")`: unrelated papers (crossing numbers) plus `1707.09327v1` and `1401.8046v2`.
4. **CrossRef & OpenCitations v2:**
   - `10.2168/LMCS-10(1:15)2014`: CR `0`, OC `4` (`arXiv:1604.01519v1` wireless sensors, `10.3990/1.9789036550864` UNB demodulators, `10.1109/jsen.2016.2614748` precision agriculture, `arXiv:1707.09327v1` Borges–Pin 2017).
   - `10.1093/jigpal/jzz009` (Borges–Pin 2019): CR `1`, OC `1` (`10.2139/ssrn.4581019`, *Descriptive Complexity of Some Fair Division Problems*, 2023). (Note: `10.1093/logcom/exz009` is an unrelated infectious/variable-inclusion logic paper; all 27 OC citers checked and unrelated.)
5. **Semantic Scholar:**
   - `DOI:10.2168/LMCS-10(1:15)2014`: `0` citers.
   - `DOI:10.1093/jigpal/jzz009`: `0` citers.
   - `ARXIV:1401.8046` & `ARXIV:1707.09327`: HTTP `429`.
6. **OpenAlex:** HTTP `429` (expected until `~2026-12-21T04:40Z`).
7. **HexagonMath / Zenodo / Figshare / GitHub:**
   - HexagonMath: `1401.8046` (`0`), `Medina` (`0`), `Superfluous` (`2`, unrelated).
   - Zenodo: `"1401.8046"` (`0`), `"generalized Medina"` (`0`), `"Borges" AND "Bonet" AND "Medina"` (`2`, both unrelated: environmental philosophy & DNA sequencing).
   - Figshare: `1401.8046` (`5`, unrelated ID hits), `generalized Medina conjecture` (`1`, unrelated log-concavity), `Borges Bonet Medina` (`0`).
   - GitHub repos & issues: `1401.8046` (`0`/`0`), `"generalized Medina"` (`0` repos / `1` unrelated issue: `IlianPihlajamaa/ModeCouplingTheory.jl#50` `SCGLE kernel`).
8. **`search_web`:** 2 targeted queries (`"Borges" "Bonet" "Medina" "1401.8046" OR "10(1:15)"`, `"fops" "Medina" "NP-complete" "second-order" OR "SO-exists" "counterexample"`) -> `0` prior disproofs.

## Disclosed Residuals / Not Covered

- Semantic Scholar returned `429` on `ARXIV:1401.8046` and `ARXIV:1707.09327` (DOIs returned `0`/`0`).
- OpenAlex returned `429` (until `~2026-12-21T04:40Z`).
- Unread paywalled/external PDFs: Borges–Pin 2019 (`10.1093/jigpal/jzz009`; `1707.09327v1` preprint was already checked in Gate 1 & audit), `10.2139/ssrn.4581019` (fair division, 2023), and J. A. Medina's 1997 dissertation.
