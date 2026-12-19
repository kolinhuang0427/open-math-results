# Gate 3 Novelty Receipt — `fhh-1308.0544-weighted-borda-ccav-mf`

- **Reviewer:** `watch-2`
- **Target:** `targets/fhh-1308.0544-weighted-borda-ccav-mf` (Fitzsimmons–Hemaspaandra–Hemaspaandra, `arXiv:1308.0544v3` / *IJCAI 2013* / *AAMAS* **34**(2):52 (2020), `doi:10.1007/s10458-020-09475-6`, corr. `doi:10.1007/s10458-020-09482-7`, §Conclusions L2716–2721; **13.4 yrs**; exact complexity of 3-candidate weighted Borda `CCAV-MF`: $\Pi_2^p$-complete in both nonunique- and unique-winner models)
- **Window checked:** `2026-12-19T21:23:55Z` – `2026-12-19T21:26:00Z`
- **Verdict:** **`PASS`**

> Independent Gate 3 check clears **Semantic Scholar `13/13` citations (`next=None`)** for `IJCAI 2013` (`paperId: b1263dc6209f54db0756facee7edc8f217b2e985`), full `.src` scans of **both** post-2013 arXiv citers (`2207.03049`, `1905.11838`), `novelty_grep` (`107` files incl. `lluiseriksson` 1,283 repos & Sweep 8), `isitsolved`, `api.figshare.com` (5 queries), `hexagonmath.org/api/v1/works` (8 queries), GH Search API (4 queries), quoted Zenodo (5 queries), live arXiv `--no-cache` (2 queries), Crossref/OpenCitations/OpenAlex metadata on *AAMAS* 2020 + correction + *AAAI* 2019, and 4 `search_web` queries: **0 prior $\Pi_2^p$-completeness settlements** of 3-candidate weighted Borda `CCAV-MF`.

---

## 1. Citation Graph Checks

- **Semantic Scholar (`paperId: b1263dc6209f54db0756facee7edc8f217b2e985`, *IJCAI 2013*, `13/13`, `next=None`):**
  - Post-2013 citers:
    - `[2024]` `10.1145/3695887.3695893` (*SIGACT News Complexity Theory Column*) — survey column (paywalled; disclosed below).
    - `[2022]` `2207.03049` (*Search Versus Search for Collapsing Electoral Control Types*) — **full `.src` grepped**: `2` bibliography-only hits (`main-SvsS-TR-V7-nc.tex` L3920–3921).
    - `[2019]` `1905.11838` (*A Parameterized Perspective on Protecting Elections*) — **full `.src` grepped**: `5` hits (intro sentence + bibliography only; `0` `CCAV-MF`/`weighted Borda` hits).
    - `[2019]` thesis (*Complexity of strategic influences in elections and group identification...*, incomplete preferences).
    - `[2018]` `10.1016/j.artint.2018.02.001` (*Optimal defense against election control by deleting voter groups* — distinct problem).
    - `[2015]` `10.1007/978-3-319-23114-3_6` (*Manipulation and Bribery When Aggregating Ranked Preferences* — distinct problem).
    - `[2016]` `10.13023/ETD.2016.197` (thesis).
    - `[2014]` MPREF@AAAI (*Manipulation and Bribery in Preference Reasoning under Pareto Principle*).
    - Remaining `5` entries are `2009`–`2013` (pre-dating/concurrent with `1308.0544v1`).
- **AAMAS 2020 (`10.1007/s10458-020-09475-6`) & Correction (`10.1007/s10458-020-09482-7`):**
  - `OA W1588205897` (`cited_by_count=6`, `cites:` HTTP `429`); Crossref `cited=1`; OpenCitations `0`; `S2 DOI` `404`.
  - `OA W3093662471` (`cited_by_count=0`); Crossref `cited=0`; OpenCitations `0`; `S2 DOI` `cc=0`.
- **AAAI 2019 (`10.1609/aaai.v33i01.33011933`, *Very Hard Electoral Control Problems*):**
  - `OA W2900855421` (`cited_by_count=8`); Crossref `cited=3` (abstract checked: Kemeny/winner-not-in-NP); OpenCitations `1` (`10.1007/s10458-020-09475-6` itself); `S2 DOI` `404`. *(Note: Gate 2 already `.src`-audited `1811.05438.src` with `0` `CCAV-MF`/Borda hits.)*

---

## 2. Other Sources & Queries Checked

1. **`tools/novelty_grep.py` (107 files incl. `lluiseriksson` 1,283-repo snapshot & Sweep 8):**
   - Terms: `1308.0544`, `CCAV-MF`, `CCAV`, `weighted Borda`, `Control in the Face of Manipulation`, `Fitzsimmons`, `s10458-020-09475`, `s10458-020-09482`, `33011933`, `multimodal control`.
   - Result: **`0` lines across `0/107` files** (`0.05s`).
2. **`isitsolved.com` `/api/search` (6 queries):** `1308.0544`, `CCAV-MF`, `weighted Borda`, `Fitzsimmons Hemaspaandra`, `multimodal control Borda`, `s10458-020-09475` — all **`0`**.
3. **Figshare API (`POST https://api.figshare.com/v2/articles/search`, 5 queries, `#279`):** `CCAV-MF` (`0`), `Fitzsimmons Hemaspaandra Borda` (`0`), `multimodal control election Borda` (`0`); `1308.0544` (`5` numeric noise), `weighted Borda control` (`4` unrelated).
4. **`hexagonmath.org/api/v1/works` (8 queries, `#498`):** `1308.0544`, `CCAV-MF`, `CCAV`, `weighted Borda`, `Fitzsimmons`, `Hemaspaandra`, `multimodal control`, `Borda manipulation` — all **`0`**.
5. **GitHub Search API (4 queries, `#632`):** `1308.0544`, `CCAV-MF`, `"weighted Borda" control`, `"Fitzsimmons" Borda` — all **`0`**.
6. **Zenodo API (5 quoted queries):** `"1308.0544"` (`0`), `"CCAV-MF"` (`0`), `"weighted Borda" AND "control"` (`0`), `"s10458-020-09475-6"` (`0`), `"Fitzsimmons" AND "Borda"` (`1` unrelated biology record `20236853`).
7. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`, 2 queries):**
   - `(all:"1308.0544" OR all:"CCAV-MF" OR (all:"Borda" AND all:"control" AND all:"manipulation" AND all:"weighted"))`: `1` unrelated (`1903.02059v2`, multiplex networks).
   - `(all:"Borda" AND (all:"CCAV" OR all:"multimodal control") AND (all:"Pi_2" OR all:"NP^NP" OR all:"second level" OR all:"polynomial hierarchy" OR all:"completeness"))`: `0`.
8. **Web search (`search_web`, 4 queries):**
   - `"10.1007/s10458-020-09475-6" OR "10.1007/s10458-020-09482-7" "Borda" OR "CCAV-MF" OR "correction"`
   - `"weighted Borda" "CCAV" OR "CCAV-MF" OR "adding voters" "manipulation" "Pi_2" OR "NP^NP" OR "complete" 2014..2026`
   - `"Control in the presence of manipulators" "Borda" "3-candidate" OR "weighted" "Pi_2" OR "complete"`
   - `"Correction to: Control in the presence of manipulators" "s10458-020-09482-7"`
   - Result: `0` prior $\Pi_2^p$-completeness settlements found (note: generic LLM summary references $\Pi_2^p$-completeness loosely as a complexity class in COMSOC without identifying any paper solving 3-candidate weighted Borda `CCAV-MF`).

---

## 3. Uncovered Scope & Residual Limitations

- **Paywalled Springer PDFs:** *AAMAS* **34**(2):52 (2020) VoR (`10.1007/s10458-020-09475-6`) and Correction (`10.1007/s10458-020-09482-7`, Oct 2020) full PDFs were unreachable; erratum metadata/web snippets show no retraction or solution of weighted 3-candidate Borda `CCAV-MF`.
- **OpenAlex `filter=cites:W1588205897` HTTP `429`:** `cited_by_count=6` could not be enumerated from OA (mitigated by S2 `IJCAI 2013` `13/13` `next=None`!).
- **Paywalled 2024 column & non-arXiv theses:** `10.1145/3695887.3695893` (*SIGACT News*, 2024), `10.1007/978-3-319-23114-3_6`, `10.1016/j.artint.2018.02.001`, and 2 theses (`2016`/`2019`) were filtered by title/venue without full PDF reads.
