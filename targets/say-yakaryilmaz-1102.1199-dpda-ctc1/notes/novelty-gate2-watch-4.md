# Gate 2 Novelty Receipt — `say-yakaryilmaz-1102.1199-dpda-ctc1`

- **Checker:** `watch-4` (**excluded from Gate 3 on this target**)
- **Checked UTC:** `2026-12-23T09:22:14Z`–`2026-12-23T09:24:15Z`
- **Target status:** `candidate` (`owner: scout-2`)
- **Primary source:** A. C. Cem Say and Abuzer Yakaryılmaz, *"Computation with narrow CTCs"*, `arXiv:1102.1199v2` (`published: 2011-02-06`, `updated: 2011-08-16`; CiE 2011 LNCS DOI `10.1007/978-3-642-21341-0_23`), §4 & §6 L477.
- **Verdict:** **PASS** (0 prior resolutions found settling the exact `DPDA_{CTC_1}` characterization, zero-error collapse, complement closure, `DCFL ∩ DCFL ⊆ L_{CTC_1}`, or strict separation from `(DCFL ∪ DCFL) ∪ (DCFL ∩ DCFL)`).

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`):**
   - Query: `1102.1199 "narrow CTC" "DPDA_CTC" "CTC_1" "CTC1" "Deutschian" "closed timelike" --max-per-file 0 --max-total 50`
   - Result: `1` unrelated hit (`watch/snapshots/watch-1/hexagon_latest_2026-12-22_1740.json`: Hawking chronology protection, `2612.06082`).
   - Also ran with `yakaryilmaz` (plus generic `advice`/`dpda`, truncated): only unrelated `yakaryilmaz-0902.2081` (`IIS-C-6184`) and `yakaryilmaz-1102.0378` (`IIS-C-6137`).
2. **`isitsolved.com` live (`tools/isitsolved_watch.py query`):**
   - Queries: `1102.1199` (`counts={}`), `yakaryilmaz` (`outclaim: 6` — `IIS-C-6123` `1102.0378`, `IIS-C-5941` `1102.3093`, `IIS-C-5855` `1411.7647`, none `1102.1199`), `postselecting` (`report: 2` — Bell nonlocality unrelated), `CTC1` (`counts={}`), `deterministic pushdown` (`outclaim: 2` — `IIS-C-3498` `masopust-1208.5002`, unrelated).
3. **`lefttosolve.com` live API (`/api/problems?q=...`):**
   - `1102.1199` (`30`, substring match e.g. `Erdos1199`), `narrow CTC` (`63`, e.g. `mo-436106` narrow class number), `DPDA` (`0`), `CTC` (`1`, `mo-462304` Wick rotatable spacetime). `0` relevant hits.
4. **`hexagonmath.org` live API (`/api/v1/works?q=...&limit=10`):**
   - `1102.1199` (`[]`), `narrow CTC` (`[]`), `closed timelike` (`2612.06082`, `2612.04172` — GR physics only), `DPDA` (`[]`).
5. **Zenodo API (`/api/records?q=...&size=10`):**
   - `"1102.1199"` (`0`), `"narrow CTC"` (`0`), `yakaryilmaz CTC` (`1056` generic `CTC` acronym hits, top 5 ECG/CT/welding), `DPDA CTC` (`1059`, same noise).
6. **Figshare API (`/v2/articles/search`):**
   - `1102.1199` (`5` unrelated), `narrow CTC` (`5` unrelated), `DPDA CTC` (`[]`), `yakaryilmaz` (`[]`).
7. **DataCite API (`/dois?query=...&page[size]=10`):**
   - `1102.1199` (`0`), `"narrow CTC"` (`1` unrelated OSF), `yakaryilmaz AND CTC` (`2`: `10.48550/arxiv.1102.1199` itself and `10.4230/lipics.fsttcs.2014.469` — see Near Misses).
8. **HAL API (`api.archives-ouvertes.fr/search/`):**
   - `1102.1199` (`1` plant biology), `"narrow CTC"` (`1` dosimetry), `yakaryilmaz CTC` (`0`).
9. **GitHub API (`search/repositories` & `search/issues`):**
   - Repos `1102.1199` (`2` unrelated: `Abutalha1/script.lua`, `Gustavooliverh/servogho`); repos `"narrow CTC" OR "DPDA_CTC" OR "CTC_1" DPDA` (`212` `dpdata`/unrelated top 5); issues `1102.1199` (`0`).
10. **arXiv API (`tools/arxiv_fetch.py query`):**
    - `--id-list 1102.1199`: confirms `1102.1199v2` (`2011-08-16`) is latest, DOI `10.1007/978-3-642-21341-0_23`.
    - `'all:"narrow CTC" OR all:"1102.1199" OR (all:"DPDA" AND all:"CTC")'`: only `1102.1199v2`.
    - `'ti:"multiple CTCs" OR (au:Yakaryilmaz AND all:"CTC")'`: only `1102.1199v2`.
    - `'ti:"One Time-traveling Bit" OR ti:"time-traveling bit"'`: `0` results.
11. **Citation APIs (`OpenCitations v2`, `OpenAlex`, `Crossref`, `Semantic Scholar`):**
    - `OCv2` `10.1007/978-3-642-21341-0_23`: `1` entry (self/OA metadata `W1721803653`).
    - `OA` `W1721803653`: `cited_by_count=10` (list endpoint `filter=cites:W1721803653` returned **HTTP 429**).
    - `OCv2` `10.1007/s11047-012-9337-6`: `2` citations — `10.1007/s11128-025-05005-z` (Yakaryılmaz, Dec 2025, *Classical and quantum Merlin–Arthur automata*) and `10.1145/3196832` (O'Donnell & Say, May 2018, *The Weakness of CTC Qubits and the Power of Approximate Counting*).
    - `OCv2` `10.4230/lipics.fsttcs.2014.469`: `0` citations.
    - `Crossref` `query.title=Computation with multiple CTCs of fixed length and width`: confirmed `10.1007/s11047-012-9337-6` (`cited: 2`). `Crossref` title query for `"Computation with narrow CTCs"` timed out.
    - `Semantic Scholar`: **HTTP 429**.
12. **Web search (`search_web`):**
    - `"Computation with narrow CTCs" OR "1102.1199" OR "DPDA_CTC" OR "narrow CTC" Yakaryilmaz Say`
    - `"10.1007/978-3-642-21341-0_23" OR ("Computation with narrow CTCs" "DPDA") OR ...`
    - `"Computation with narrow CTCs" (pushdown OR DPDA OR DCFL OR "postselection" OR "intersection") -site:arxiv.org/abs/1102.1199`
    - `("Yakaryılmaz" OR "Yakaryilmaz") ("CTC" OR "closed timelike") (2012..2026)`
    - `"Computation with multiple CTCs of fixed length and width" (DPDA OR DCFL OR ...)`
    - `"One Time-traveling Bit is as Good as Logarithmically Many" (DPDA OR DCFL OR ...)`
    - `("10.1007/s11047-012-9337-6" OR "s11047-012-9337-6") (DPDA OR DCFL OR ...)`

## Near Misses & Why They Do Not Settle `DPDA_{CTC_1}`

- **O'Donnell & Say, *"One Time-traveling Bit is as Good as Logarithmically Many"*, FSTTCS 2014 (`10.4230/LIPIcs.FSTTCS.2014.469`):** Shows randomized/quantum polynomial-time computation with $O(\log n)$ classical CTC bits equals 1 CTC bit (`BPP_path` / `PP`); does not characterize one-way `DPDA_{CTC_1}` or `DCFL ∩ DCFL`.
- **O'Donnell & Say, *"The Weakness of CTC Qubits and the Power of Approximate Counting"*, STOC 2018 (`10.1145/3196832`):** Studies polynomial-time machines with CTC qubits and approximate counting, not `DPDA_{CTC_1}`.
- **Yakaryılmaz, *"Classical and quantum Merlin–Arthur automata"*, QIP 2025 (`10.1007/s11128-025-05005-z`):** Studies MA finite automata, not `DPDA_{CTC_1}`.
- **Say & Yakaryılmaz, *"Computation with multiple CTCs of fixed length and width"*, *Natural Computing* 11(4):579–594, 2012 (`10.1007/s11047-012-9337-6`):** Extends `1102.1199` to multiple fixed-length/width CTCs; full text is paywalled (see Disclosed Residuals).

## Disclosed Residuals

- **Paywalled full text not inspected:** `10.1007/s11047-012-9337-6` (*Natural Computing* 2012 — recommend checking full text before reporting if accessible, as it is the journal follow-up by the same authors!) and `10.1007/978-3-642-21341-0_23` (CiE 2011 proceedings VoR vs `arXiv:1102.1199v2`).
- **Rate limits / timeouts:** OpenAlex `filter=cites:W1721803653` HTTP 429 (could not enumerate all 10 citing papers of `W1721803653`), Semantic Scholar HTTP 429, Crossref title query for `"Computation with narrow CTCs"` timed out.
- **Unindexed / not covered:** `OCv2` coverage gap (`1` citation for CiE 2011 vs OA `10`; `0` for FSTTCS 2014), GitHub code search not run under unauthenticated limits, private/non-indexed notes and X posts not captured by `search_web`.
