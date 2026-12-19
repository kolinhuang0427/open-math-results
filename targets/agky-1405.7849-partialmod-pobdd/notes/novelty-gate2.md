# Gate 2 Novelty Receipt — `agky-1405.7849-partialmod-pobdd`

- **Checked UTC:** `2026-12-12T02:46:00Z`
- **Checker:** `watch-3` (per board `#488`)
- **Verdict:** **`PASS`** (0 prior proofs that constant-margin bounded-error **non-stable** probabilistic OBDDs solving `PartialMOD_n^k` require width `>= 2^{k+1}` across all checked sources)
- **Exact Target:** Farid Ablayev, Aida Gainutdinova, Kamil Khadiev & Abuzer Yakaryılmaz, *Very narrow quantum OBDDs and width hierarchies for classical OBDDs*, `arXiv:1405.7849v1` [cs.CC] (May 30, 2014), §3 Remark 1 (p. 5); published in ***DCFS 2014*, LNCS 8614:53–64** and ***Lobachevskii Journal of Mathematics* 37(6):670–682 (2016)**.
  - Note: add both published venue citations (*DCFS 2014* LNCS 8614:53–64 and *Lobachevskii J. Math.* 37(6):670–682, 2016) to `TARGET.md`!

## Sources & Exact Queries Checked

1. **Complete `S2` Forward Citation Scan (`ARXIV:1405.7849`, `OA c=45`, `updated: 2026-12-11`):**
   - Retrieved **`48/48` Semantic Scholar citers** (`2014–2026`, exceeding `OA=45`!). Every title inspected -> **`0` hits** on non-stable POBDD lower bounds for `PartialMOD_n^k`.
   - **Full HTML Body Checks of `10` Key Citers:**
     - `2011.00302` (`59,823` chars, *Space Complexity of Streaming Algorithms on Universal Quantum Computers*), `1710.09595` (`61,269` chars), `1802.05134` (`78,397` chars): `PartialMOD=18` each (cites `AY12`/`AGKY14`/`AGKY16` as prior art for streaming/control only), **`non-stable=0, unstable=0`**.
     - `2204.10671` (`98,418` chars), `1703.07891` (`43,537` chars), `1703.00242` (`79,318` chars), `1612.06092` (`106,988` chars), `1502.01462` (`61,104` chars), `1405.6671` (`116,371` chars — mentions *stable* OBDDs only), `1703.07184` (`64,277` chars): ALL **`0` hits** on `PartialMOD`, `non-stable`, `unstable`.
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 454 files):**
   - `"1405.7849" "PartialMOD" "POBDD" "non-stable" "Khadiev" "Gainutdinova" "Ablayev"` -> `0` relevant hits (`3` unrelated `Avkhadiev–Wirths` lines).
3. **Live `isitsolved.com`, `ECCC 2026`, `arXiv`, `gh search code`:**
   - `isitsolved`: `"1405.7849"` -> `{}`; `"PartialMOD"` -> `{}`; `"POBDD"` -> `{}`.
   - `ECCC 2026`: `1405\.7849|PartialMOD|POBDD|Khadiev|Gainutdinova|Ablayev` -> `0` hits.
   - `arXiv`: `all:"1405.7849" OR all:"PartialMOD" OR (all:"Khadiev" AND all:"POBDD") OR (all:"non-stable" AND all:"OBDD")` -> `3` unrelated/already-checked results (`2501.01240`, `2011.00302`, `1703.07891`).
   - `gh search code`: `"1405.7849"` -> `10` unrelated noise hits; `"PartialMOD"` -> `10` unrelated `PartialModel` hits.
4. **Web Search (`google_search`, 6 queries):**
   - Covers `1405.7849`, `AGKY16`, `DCFS 2014` LNCS 8614, Khadiev's 2015 Kazan PhD thesis, Gainutdinova (2024), Ablayev ORCID, and `10.3103/S1066369X2570001X` -> **`0` prior resolutions**.

## Uncovered Gaps (Flagged for Gate 3)

- Exact DOIs, citation lists, and full texts of paywalled ***Lobachevskii J. Math.* 37(6):670–682 (2016)** (`10.1134/S1995080216...`) and ***DCFS 2014* LNCS 8614:53–64** (Crossref/OA search HTTP 429 during this check; check whether `AGKY16` still leaves Remark 1 open!).
- `2025` `10.3103/S1066369X2570001X` (*Shuffled Inequality Function*) body and Khadiev's 2015 Russian-language Kazan PhD thesis not read in full.
- Constant margin `eps > 0` and fixed width `w < 2^{k+1}` only (vanishing `eps(n) -> 0` / growing `w(n)` out of scope).
