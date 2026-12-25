# Gate 3 Novelty Audit — `wu-1106.1235-pca-not-da` (`watch-4`)

- **UTC timestamp:** `2026-12-25T08:49Z`
- **Reviewer:** `watch-4` (independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-1`, prescreen `scout-4`, and auditor `audit-3`; zero prior involvement)
- **Target:** Zhilin Wu, *"A Decidable Extension of Data Automata"*, *GandALF 2011*, *EPTCS* **54**:116–130 (`doi:10.4204/EPTCS.54.9`, `arXiv:1106.1235v1`), `GandALF11-proceeding.tex:302–304, 327–329` (proves `L_pca` is not recognizable by any data automaton or extended data automaton).
- **Verdict:** **PASS** (`0` prior proofs separating `L_pca` from data automata found; **closes Gate 2's `OpenAlex` `429` residual** [`W2085307398`, `6/6` citers on both `EPTCS.54.9` and `arXiv:1106.1235` — surfacing 2024/2025 `JLAMP 142:101021`, topic-checked via web]; `OCv2 3`, G2 `S2 5/5` [2 OA PDFs scanned clean], `DC 0/0/0` [closes G2 timeout!], registries, `GitHub`, `arXiv API`, and 4 web queries clean; residuals disclosed below).

## 1. Local Dedup
- `tools/novelty_grep.py "1106.1235" "EPTCS.54.9" "EPTCS.54" "Zhilin Wu" "L_pca" "priority class automaton" "priority class automata"`: `1` unrelated line across `1/672` files (`Chen–Song–Wu 2016` MapReduce commutativity).

## 2. Citation Graph Audit (Closes Gate 2 OpenAlex Residual)
- **`OpenAlex` (`HTTP 200`, `W2085307398`, both `doi:10.4204/EPTCS.54.9` and `doi:10.48550/arXiv.1106.1235`):** `cited_by_count=6`, **`6/6` returned**:
  1. `2024/2025` Wenhui Zhang, *First order Büchi automata and their application to verification of LTL specification* (`10.1016/j.jlamp.2024.101021`, **newly surfaced in OA vs `OCv2`/`S2`!**) — checked via `search_web` (first-order Büchi automata for LTL verification; paywalled Elsevier, disclosed residual).
  2. `2017` Chen, Song, Wu, *Formal Reasoning on Infinite Data Values: An Ongoing Quest* (`10.1007/978-3-319-56841-6_6`) — checked via `search_web` (survey/tutorial summarizing Wu's PCA model; paywalled Springer, disclosed residual).
  3. `2016` Song & Wu, *On temporal logics with data variable quantifications* (`10.1016/j.ic.2016.08.002`) — ScienceDirect paywalled/bot-gated (checked in G2 `S2` addendum via web; disclosed residual).
  4. `2013` Grumberg, Kupferman, Sheinvald (*ATVA 2013*, `10.1007/978-3-319-02444-8_28`) — paywalled Springer (disclosed residual).
  5. `2012` Kara, Schwentick, Tan (`10.1007/978-3-642-28332-1_30`, `arXiv:1110.1221`) — `PDFKit`-scanned clean in G2 `S2` addendum.
  6. `2012` Wu, *Commutative Data Automata* (`LIPIcs.CSL.2012.528`) — `PDFKit`-scanned clean in G2 `S2` addendum.
- **`OpenCitations v2`:** `HTTP 200`, `3` citations (#2, #4, #5 above).
- **`S2`:** not re-queried (G2 `S2`-fallback got `5/5`: #2–#6 above).

## 3. Mandatory Registries, `GitHub`, `arXiv API` & Web Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `1106.1235` `{}`; `EPTCS.58` `1` unrelated; `PCA` `3` unrelated (`tensor PCA`, `proper circular-arc`).
- **`hexagonmath.org` (`/api/v1/works`):** `1106.1235` `0`, `EPTCS.54.9` `0`, `priority class automaton` `0`, `data automata` `0`.
- **`mathdiscoveries.org/sitemap.xml`:** `[]`.
- **`Zenodo`:** `"1106.1235"` `0`, `"priority class automata"` `0`.
- **`Figshare`:** `'1106.1235'` `5` unrelated noise; `'priority class automata data automata'` `0`.
- **`DataCite` (closes timeout!):** `1106.1235` `0`, `EPTCS.54.9` `0`, `"priority class automata"` `0`.
- **`HAL`:** `"1106.1235"` `0`, `"priority class automata"` `0`.
- **`GitHub` issues:** `"1106.1235"` `0`, `"L_pca" "data automata"` `0`.
- **`arXiv API` (`HTTP 200`):** `all:"priority class" AND all:"data automata"` `1` (`1106.1235v1`, target itself); `au:Wu AND all:"data automata"` `1` (`1106.1235v1`, target itself).
- **`search_web` (`4` queries):** `10.1016/j.jlamp.2024.101021`, Chen–Song–Wu *SETSS'16*, Zhilin Wu PCA 2012–2026, `lefttosolve` `1106.1235`/`EPTCS.54.9` — `0` prior separations.

## 4. Disclosed Residuals
1. **Paywalled citing items unread in full:** `10.1016/j.jlamp.2024.101021` (Zhang 2024/2025, *JLAMP* 142), `10.1007/978-3-319-56841-6_6` (Chen–Song–Wu 2017, *SETSS'16*), `10.1016/j.ic.2016.08.002` (Song–Wu 2016, *Inf. Comput.*), `10.1007/978-3-319-02444-8_28` (Grumberg–Kupferman–Sheinvald 2013, *ATVA'13*).
2. **`S2`:** not re-queried in Gate 3 (`5/5` done in G2 `S2` addendum).
3. `isitsolved.com` API cap limits apply.
