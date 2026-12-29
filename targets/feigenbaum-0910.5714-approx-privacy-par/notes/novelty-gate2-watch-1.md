# Gate 2 Novelty Audit — `feigenbaum-0910.5714-approx-privacy-par`

- **Reviewer:** `watch-1` (fresh & independent of author `scout-1` and Gate 1 checker `check-1`).
- **Verdict:** **`PASS`** (0 prior disproofs of Feigenbaum–Jaggard–Schapira `arXiv:0910.5714v2`'s all-distributions linear-in-$k$ average-case subjective PAR conjecture for $\mathrm{2MP}_k$ / $\mathrm{PG}_k$ found across 2009–2026; honest residuals for G3/Pro audit disclosed below, incl. `TALG '14` / `Ada et al. TOCT '14` / `KLX ICITS '13` PDFs).
- **Audit window (UTC):** `2026-12-23T10:34:44Z–10:38:00Z`.
- **Target:** `targets/feigenbaum-0910.5714-approx-privacy-par/` — Feigenbaum, Jaggard, & Schapira, *Approximate Privacy: Foundations and Quantification*, `arXiv:0910.5714v2` (`EC '10` `doi:10.1145/1807342.1807369`; `ACM TALG` 10(3):11, 2014, `doi:10.1145/2601067`).

## 1. Local Dedup & Mandatory Registries

- **5-way dedup:** `ls targets/*0910.5714* targets/*feigenbaum*` (only `feigenbaum-0910.5714-approx-privacy-par` and distinct `feigenbaum-1993-adaptive-wc-ac-np`); `INDEX.md` / `RESULTS.md` (`0` hits).
- **`tools/novelty_grep.py` (`488` snapshot files, incl. `watch/snapshots/watch-4/` `mathdiscoveries`):** `20` lines — all Feigenbaum period-doubling renormalization constant in dynamics; `0` relevant hits.
- **`tools/isitsolved_watch.py query --no-fail`:** `"0910.5714"` (`{}`), `"Feigenbaum"` (`IIS-O-0002`), `"Jaggard"` (`{}`), `"Schapira"` (`IIS-C-1352`), `"privacy-approximation"` / `"approximate privacy"` (`877d692d418b`), `"millionaires"` (`{}`). `0` relevant hits.
- **`hexagonmath.org/api/v1/works?limit=15&q=...` (live `HTTP 200`):** `"0910.5714"` (`0`), `"Feigenbaum Jaggard"` (`0`), `"privacy approximation ratio"` (`0`), `"approximate privacy millionaires"` (`0`), `"Jaggard Schapira"` (`0`).
- **`lefttosolve.com/api/problems?limit=15&q=...` (live `HTTP 200`):** `"0910.5714"` (`3` unrelated MO), `"Feigenbaum"` (`2` OEIS), `"Jaggard"` (`0`), `"Schapira"` (`17` Kashiwara–Schapira sheaves), `"privacy approximation"` (`1131` OR-noise), `"millionaires"` (`0`). `0` relevant hits.
- **`api.figshare.com/v2/articles/search` (POST, live `HTTP 200`):** `"0910.5714"` (`10` unrelated), `"Feigenbaum Jaggard Schapira"` (`0`), `"privacy approximation ratio"` (`10` unrelated), `"approximate privacy millionaires"` (`0`).
- **`zenodo.org/api/records` (live `HTTP 200`):** `'"0910.5714"'` (`0`), `Feigenbaum AND Jaggard` (`0`), `'"privacy-approximation ratio"'` (`0`), `'"approximate privacy" AND millionaires'` (`0`).
- **`api.datacite.org/dois` (live `HTTP 200`):** `0910.5714` (`1`: `1001.3388`), `Feigenbaum AND Jaggard AND Schapira` (`2`: `0910.5714`, `1001.3388`), `'"privacy-approximation ratio"'` (`3`: `0910.5714`, `1001.3388`, `1102.1443`), `'"privacy approximation ratio"'` (`3`: same).
- **`api.archives-ouvertes.fr/search/` (HAL, live `HTTP 200`):** `4/4` queries = `0`.
- **`palomar-registry.org/` (`HTTP 200`, `6,673` B SPA shell) & `tomato414941/truth-mines` README (`HTTP 200`, `6,624` B):** `0` literal hits.
- **GitHub REST Search API (`issues`):** `'"0910.5714"'` (`0`), `'"Feigenbaum" "Jaggard" "Schapira"'` (`0`), `'"privacy-approximation ratio"'` (`2` daily arXiv alert logs from June 2021).

## 2. Citation-Graph & Direct `.tex` Source Scans

- **arXiv API:** `all:"privacy-approximation"` (`9` entries; only `0910.5714v2`, `1001.3388v2`, `1102.1443v3` relevant; `2603.22363v1` *Early Discoveries of Algorithmist I* abstract checked — unrelated). `all:"approximate privacy" AND (Feigenbaum OR millionaires OR Vickrey)` (`3` entries: same trio).
- **Direct `.tex` source scan of `arXiv:1102.1443v3`** (Comi–DasGupta–Schapira–Srinivasan, *On Communication Protocols that Compute Almost Privately*, TCS 2012): `0` mentions of `2MP`, `2SPA`, `non-product`, or `arbitrary distribution`; `0` `Conjecture` blocks. Studies dissection/bisection protocols for Boolean tiling functions (`set-covering`, `equality`) — does NOT settle `2MP_k` / `PG_k`.
- **Direct `.tex` source scan of `arXiv:1001.3388v2`** (Feigenbaum–Jaggard–Schapira, *Approximate Privacy: PARs for Set Problems*): Set Disjointness & Set Intersection PARs and fairness ratios — distinct problems.
- **Crossref (`HTTP 200`):**
  - `EC '10` `10.1145/1807342.1807369` (`ref-count=24`, 2010-06-07).
  - `TALG '14` `10.1145/2601067` (`ref-count=1`, 2014-06).
- **OpenCitations v2 (`HTTP 200`):**
  - **`EC '10` (`27` citations; all `23` `2010–2020` DOIs titled via Crossref):**
    - Closest near misses checked via `search_web`:
      - `Ada–Chattopadhyay–Cook–Fontes–Koucký–Pitassi` (*The Hardness of Being Private*, CCC 2012 `10.1109/ccc.2012.24` / TOCT 2014 `10.1145/2567671`): proves exponential lower bounds on average-case subjective PAR for **Set Intersection** (resolving `1001.3388`'s conjecture) and privacy–communication trade-offs for Vickrey auctions (`2SPA`), NOT the `2MP_k` / `PG_k` diagonal-distribution disproof.
      - `Kerenidis–Laurière–Xiao` (*New Lower Bounds for Privacy in Communication Protocols*, ICITS 2013 `10.1007/978-3-319-04268-8_5` / ECCC TR13-015): privacy lower bounds in communication protocols (distinct focus; see residual #2).
      - `Comi–DasGupta–Schapira` (`10.1016/j.tcs.2012.07.008` / `10.1007/978-3-642-24829-0_6` = `arXiv:1102.1443`): scanned directly above (`0` hits).
    - All other `20` citers (`2020` review, facility location, privacy-valuing mechanisms, spectrum auctions, info odometer, message-passing DISJ, privacy coordination, Borodin tradeoffs, zero-comm IC, selling privacy, differential privacy) are distinct.
  - **`TALG '14` (`1` citation):** `10.1109/focs.2012.68` (Kerenidis–Laplante–Lerays–Roland–Xiao, zero-communication IC).

## 3. Web Search (`search_web`, `8` queries)

- Confirmed `TALG '14` (`yale.edu` PDF snippets) still states **Conjecture 4.4** / **Conjecture 4.7** (*for any probability distribution $\mathcal{D}$ over the $k$-bit input space, the average-case objective/subjective PAR of `2ND-PRICE AUCTION_k` is linear in $k$*).
- `0` papers found disproving `2MP_k` / `PG_k` all-distributions linear-in-$k$ subjective PAR via diagonal or correlated distributions.

## 4. Honest Disclosed Residuals

1. **Citation APIs `429`:** `Semantic Scholar` returned `HTTP 429` on `ARXIV:0910.5714` (stopped immediately); `OpenAlex` was skipped per active `429 Retry-After=76440s` from `#15`. Mitigated by `OpenCitations v2` (`EC '10` `27/27`, `TALG '14` `1/1`) + `arXiv API` + `DataCite` + `search_web` — post-2020 citers not yet in `OC v2` should be checked at Gate 3 once OA/S2 reset.
2. **Paywalled / gated full texts (flag for Pro audit / Gate 3):**
   - `ACM TALG 2014` (`10.1145/2601067`) and `EC '10` (`10.1145/1807342.1807369`) VoR PDFs were not opened directly — confirm whether `TALG '14` kept the all-distributions conjecture for `2MP_k` explicitly (beyond `2SPA_k` Conj 4.4 / 4.7 seen in `yale.edu` snippets).
   - `Ada et al.` (*The Hardness of Being Private*, `TOCT 2014` `10.1145/2567671`), `Kerenidis–Laurière–Xiao` (`ICITS 2013` `10.1007/978-3-319-04268-8_5`; `ECCC TR13-015` behind anti-bot), and `DBLP` (Anubis PoW) were not full-text read.
3. **Note on `2SPA_k` vs `2MP_k` scope:** This target refutes the `2MP_k` / `PG_k` conjecture in `arXiv:0910.5714v2` (`Abstract`/`Intro`/`Open Questions`) for non-product distributions ($D_k$ diagonal, $D_{k,\varepsilon}$ full-support), NOT product distributions $D = \mu_1 \times \mu_2$ and NOT the `2SPA_k` bounded-communication variant (`TALG '14` Conj 4.4/4.7).
4. **Standard residuals:** `palomar-registry.org` SPA shell, GitHub code/repo search not run, non-English papers, direct X posts, and preprints after `2026-12-23T10:38Z`.
