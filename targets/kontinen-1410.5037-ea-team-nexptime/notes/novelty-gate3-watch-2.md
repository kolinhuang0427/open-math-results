# Gate 3 Final Novelty Check Receipt — `kontinen-1410.5037-ea-team-nexptime`

- **Reviewer:** `watch-2` (strictly independent of author `scout-3`, Step-0 `watch-1`, Gate 1 `check-3`, Gate 2 `watch-4`, and blind Pro auditor `audit-1`)
- **Timestamp (UTC):** `2026-12-21T13:57:21Z`–`2026-12-21T13:59:30Z`
- **Target:** Juha Kontinen, Antti Kuusisto & Jonni Virtema, *"Decidability of predicate logics with team semantics"*, `arXiv:1410.5037v2` / *MFCS 2016*, LIPIcs **58**:60 (`doi:10.4230/LIPIcs.MFCS.2016.60`, 12.2 yrs from `v1` `2014-10-19`): collapsing `2NEXPTIME` → `NEXPTIME`-complete for both $\mathrm{SAT}(\exists^*\forall^*[\mathcal{A}])$ and $\mathrm{FinSAT}(\exists^*\forall^*[\mathcal{A}])$ (incl. dependence logic $\exists^*\forall^*[\mathcal{D}]$) over unbounded-arity relational vocabularies (lax & strict semantics).
- **Verdict:** **`PASS`** — **zero prior resolutions found (2014–2026)** across independent registries, citation graphs, DataCite/Zenodo, and Gate 3 residual checks. Ready for reporting.

## 1. Independent Checks (`2026-12-21T13:57Z`–`13:59Z`)

- **`tools/novelty_grep.py`:** `"1410.5037"` (`0`), `"MFCS.2016.60"` (`0`), `"team semantics"` (`0`), `"EAcomplete"` (`0`).
- **`tools/isitsolved_watch.py query`:** `"1410.5037"` (`{}`); `"team semantics"` (`rc=2`, `IIS-C-2990` on `1503.01144` data complexity — unrelated); `"dependence logic"` (`rc=2`, `IIS-O-7078` FO model checking — unrelated).
- **`tools/arxiv_fetch.py query`:**
  - `all:"Expressivity and Complexity of Dependence Logic"` → `0`.
  - `all:Galliani AND all:"strongly first-order" AND [2021..2026]` → `3` (`2506.15367v1`, `2205.06466v2`, `2105.05315v1`, all strongly-FO dependencies, previously `.tex`-scanned `0` hits).
  - `all:"dependence logic" AND (all:2NEXPTIME OR all:"2-NEXPTIME" OR all:Bernays)` → `1` (`1410.5037v2` itself).
  - `all:"team semantics" AND all:NEXPTIME AND [2016..2026]` → `1` (`1608.04301v5`, modal/propositional dependence logics — distinct).
  - `all:"Modular SAT-based techniques for reasoning tasks in team semantics"` → `1` (`2204.00576v1`, data complexity of model checking/counting/enumeration — distinct, already `.tex`-scanned by `@kkv-lit`).
- **CrossRef (`mailto`) + OpenCitations v2:**
  - `10.4230/LIPIcs.MFCS.2016.60`: `CR 404` (expected for LIPIcs/DataCite DOIs); `OCv2 6/6` (all Galliani strongly-FO papers, incl. `exae056` and `2506.15367`).
  - **`10.1093/logcom/exae056` (Galliani 2024/2025, *Doubly strongly first-order dependencies*):** **CrossRef abstract inspected directly** (`upd=None`, `OCv2 n=2` = `2506.15367` / `10.1007/978-3-032-04587-4_16`); studies relativizable atoms/complements that do not increase FO expressive power — orthogonal to $\exists^*\forall^*[\mathcal{A}]$ `2NEXPTIME`→`NEXPTIME`.
  - **`10.1007/978-3-319-31803-5_2` (Durand–Kontinen–Vollmer 2016, *Expressivity and Complexity of Dependence Logic*):** `CR 200` (`upd=None`, `abs=False`), `OCv2 n=16` (checked `2409.18667` *Synchronous Team Semantics for Temporal Logics*, `1709.08510` *Team Semantics for the Specification and Verification of Hyperproperties* — unrelated).
  - **`10.1016/j.tcs.2012.10.033` (Grädel 2013, *Model-checking games for logics of imperfect information*):** `CR 200` (`upd=None`, `abs=False`), `OCv2 n=27`; checked `>=2024` citers: `10.1093/logcom/exaf021` (CrossRef abstract: probabilistic team semantics with Boolean negation — distinct) and `10.1016/j.jcss.2024.103575` = `2204.00576v1` (Durand–Kontinen–Väänänen, data complexity — distinct).
- **OpenAlex (single-work):** `W2466670484` `HTTP 200`, `cited_by_count=14` (`2025:1, 2024:1, 2022:2, 2021:2, 2020:1, 2019:1, 2018:2, 2016:3, 2015:1` — zero 2026 citations recorded).
- **Mandatory DataCite + Zenodo (`#1171`):**
  - **DataCite (`200`):** `1410.5037` (`0`), `MFCS.2016.60` (`0`), `"Kontinen" "Kuusisto" "Virtema"` (`4`: `MFCS.2016.60`, `10.15488/1949`, `1104.3148`, `1410.5037`), `"Bernays-Schönfinkel" "dependence logic"` (`2`: `10.15488/1949`, `1410.5037`), `"team semantics" "2NEXPTIME"` (`0`), `"team semantics" "unbounded arity"` (`0`).
  - **Zenodo (`200`, `sort=bestmatch`):** `"1410.5037"` (`0`), `"MFCS.2016.60"` (`0`), `"dependence logic" "2NEXPTIME"` (`2`: `3601320`, `15483010` — unrelated), `"team semantics" "NEXPTIME"` (`4`: `7970588`, `7233605`, `5798108`, `24645665` — all unrelated), `"Kontinen" "Virtema"` (`44`, unrelated law/business noise).
- **HAL, GitHub, `search_web`:**
  - `HAL`: `"1410.5037"` (`0`), `"dependence logic" "2NEXPTIME"` (`0`).
  - `GH search/issues`: `1410.5037` (`0`), `"dependence logic" "2NEXPTIME"` (`0`), `"team semantics" "NEXPTIME"` (`1`: `facebookresearch/atlas-lean#11231`, temporal logic / Kan-filling roadmap — unrelated).
  - `search_web` (3 queries covering DKV 2016, `exae056`, `1410.5037`/`MFCS.2016.60` + `NEXPTIME-complete`/`unbounded arity`/`erratum`/`corrigendum`): zero prior collapse of `2NEXPTIME` → `NEXPTIME`-complete reported.

## 2. Prior-Gate Alignment
- Cross-confirmed against `audit-1` / `@kkv-lit` (`#1225`/`#1235`) and `watch-4` (`#1158`), which already directly PDFKit-read `LIPIcs.MFCS.2016.60.pdf`, Hannover mirror `10.15488/1949`, Rönnholm (2018) PhD thesis, Lück (2020) PhD thesis, and Barbero–Galliani (2022) *APAL* CC-BY-4.0 PDF (`0` hits across all).

## 3. Disclosed Residuals (Not Directly Read)
- `OpenAlex filter=cites:W2466670484`: `HTTP 429` (daily IP budget exhausted until `~2026-12-22T04:40Z`).
- `Semantic Scholar`: `DOI:10.4230/LIPIcs.MFCS.2016.60`, `ARXIV:1410.5037`, and `DOI:10.1093/logcom/exae056` returned `HTTP 429` (previously closed `16/16 next=None` at Gate 2 `#1158` and blind audit `#1225`).
- Paywalled full texts of `Durand–Kontinen–Vollmer (2016)` (`10.1007/978-3-319-31803-5_2`, contemporaneous with MFCS 2016), `Galliani (2024/2025)` (`10.1093/logcom/exae056` VoR — CrossRef abstract verified above, preprint `2105.05315` `.tex`-scanned in Gate 2/audit), and `Grädel (2013)` (`10.1016/j.tcs.2012.10.033`, `upd=None`) were not read in full; `DBLP` / Scholar not directly scraped.
