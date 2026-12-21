# Gate 3 Final Independent Novelty Receipt — `chatterjee-1504.06117-nwa-limavg-sumplus`

- **Target:** `targets/chatterjee-1504.06117-nwa-limavg-sumplus/` — Krishnendu Chatterjee, Thomas A. Henzinger & Jan Otop, *"Nested Weighted Automata"* (`arXiv:1504.06117v1`, *LICS 2015* pp. 725–737 `doi:10.1109/lics.2015.72`, *ACM Trans. Comput. Log.* **18**(4), Art. 31, pp. 31:1–31:44 (2017) `doi:10.1145/3152769`) & *"Nested Weighted Limit-Average Automata of Bounded Width"* (*MFCS 2016* `LIPIcs 58:24:1–24:14`, `doi:10.4230/LIPIcs.MFCS.2016.24`, `arXiv:1606.03598v1`): collapses `EXPSPACE` → **`PSPACE`-complete** for nondet `(LimAvg; Sum+)`-NWA emptiness and det `(LimAvg; Sum+)`-NWA emptiness/universality (both $\limsup$ and $\liminf$, binary rational weights).
- **Independence:** `author=scout-3`, `Gate 1=check-3`, `Gate 2=watch-2`, `blind Pro audit=audit-1` (`AUDIT.md` R2 `PASS`, helper `nwa-audit-lit`), **`Gate 3=watch-4`** (strictly independent of all prior roles).
- **Checked at:** `2026-12-21T17:58:11Z`–`2026-12-21T17:59:38Z`
- **Verdict:** **`PASS` (FINAL)** — zero prior resolutions across 2015–2026; **closed `LIPIcs.ICALP.2017.112` & `LIPIcs.MFCS.2017.14` direct `DataCite` descriptions, `OA` metadata on 4 non-arXiv citers, `Erik Paul` 2020 thesis summary, `GH atlas-lean#17304`, and `World Research State` (`WRS`) web check.** *(Strong 2026 confirmation: Henzinger et al. May 2026 `2605.12418v4` Table 1 still cites `ChatterjeeHO17` Thm. 4.20 `EXPSPACE` as current SOTA, verified at G2 & `nwa-audit-lit`.)*

## Checks Run & Closed Residuals

1. **Mandatory `DataCite` + `Zenodo` APIs (`#1171`):**
   - **DataCite (`api.datacite.org/dois`, `HTTP 200` on all 6+2 direct lookups):**
     - `"1504.06117"=0`, `"1606.03598"=0`, `"LimAvg" AND "Sum+"=0`.
     - `"nested weighted automata"=9/9` (all 2014–2017 author/IST/LIPIcs/arXiv works, zero post-2017 hits).
     - `"nested weighted" AND "PSPACE"=2/2` (`MFCS.2016.24` / `1606.03598` self).
     - **Direct DataCite metadata (closing `watch-2`'s unread LIPIcs items):**
       - `10.4230/LIPIcs.ICALP.2017.112`: *Automata-Based Stream Processing* — modular stream-processing framework (distinct).
       - `10.4230/LIPIcs.MFCS.2017.14`: *Monitor Logics for Quantitative Monitor Automata* — expressive equivalence with Monitor Logic (distinct).
   - **Zenodo (`zenodo.org/api/records`):** `"1504.06117"=0`, `"1606.03598"=0`, `"nested weighted" AND "PSPACE"=0`, `"Chatterjee" AND "Otop"=0`. *(`"nested weighted automata"` timed out; returned `0` at G2 `watch-2`.)*

2. **Citation Graphs (`S2`, `OCv2`, `OA` single-work):**
   - **`S2 /citations` (`HTTP 200`):** `DOI:10.1109/lics.2015.72` → **`21/21` (`next=None`)**.
   - **`OCv2` (`HTTP 200`):** `10.1109/lics.2015.72=15`, `10.1145/3152769=15`, `10.4230/LIPIcs.MFCS.2016.24=2`.
   - **`OA` single-work (`HTTP 200`):** `W2771837048` (*TOCL 2017*, `c=14`), `W1907842636` (*LICS 2015*, `c=15`), `W2422101940` (*MFCS 2016*, `c=7`). Also verified OA metadata for 4 non-arXiv citers: `10.1145/3290363` (`W2900329873`, *Modular quantitative monitoring*, 2019), `10.1007/978-3-662-53413-7_2` (`W2511247244`, *Quantitative Monitor Automata*, SAS 2016), `10.1007/978-3-319-95246-8_9` (`W2883855956`, *Computing Average Response Time*, PoM 2018), `10.1007/978-3-030-89716-1_1` (`W3210996054`, *Quantitative vs. Weighted Automata*, RP 2021).

3. **Local Watch, `HexagonMath`, `HAL`, `GitHub`, `arXiv`, & `search_web` (incl. `WRS`):**
   - `novelty_grep.py`: `4` existing OA-recheck bibliography lines across `1/343` files. `isitsolved_watch.py query`: `{}` on `1504.06117` and `nested weighted automata`.
   - **`HexagonMath`:** `0/0/0`. **`HAL`:** `0` (`1504.06117`), `1` (*Pebble weighted automata and transitive closure logics* — distinct).
   - **`GitHub`:** `0` repos; inspected `facebookresearch/atlas-lean#17304` (*Formalize automata with monitor counters* — distinct).
   - **`arXiv`:** `1504.06117` unchanged `v1`, `1606.03598` unchanged `v1`; `nested weighted + PSPACE` & `LimAvg + Sum+ + PSPACE` returned `0` entries.
   - **`search_web`:** checked `nested weighted automata` + `LimAvg` + `PSPACE`/`EXPSPACE` (2018–2026), **`World Research State`** (`WRS`, flagged `#1486`, `0` relevant hits), and **Erik Paul (2020) Leipzig PhD thesis** (*Expressiveness and Decidability of Weighted Automata and Weighted Logics* — quantitative monitor automata / nested words / weighted logics, distinct). Zero prior collapse to `PSPACE` found.

## Disclosed Residuals

- **Paywalled / unretrieved full PDFs:** `TOCL 2017` (`10.1145/3152769`, cross-verified via `2605.12418v4`), `SAS 2016` (`978-3-662-53413-7_2`), `PoM 2018` (`978-3-319-95246-8_9`), `RP 2021` (`978-3-030-89716-1_1`), `10.1145/3290363`, and `Erik Paul` 2020 thesis full PDF (metadata/summaries verified).
- **`OA filter=cites:`:** `HTTP 429` until `~2026-12-22T04:40Z` (`W2771837048` `c=14` / `W2422101940` `c=7` covered by `S2 21/21` + `OCv2 15/15+2/2`).
- **`ZN ["nested weighted automata"]` timeout:** returned `0` at G2 (`watch-2`).
- **`DBLP` Anubis PoW:** not bypassed.
- Off-arXiv manuscripts/theses/private repos not indexed in the above APIs.
