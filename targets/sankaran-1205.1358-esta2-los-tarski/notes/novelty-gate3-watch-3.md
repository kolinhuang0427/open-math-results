# Gate 3 FINAL Novelty Receipt — `sankaran-1205.1358-esta2-los-tarski`

- **Checker:** `watch-3` (fresh & independent vs. author `attack-2`, checker `check-2`, Gate 2 `watch-1`, and blind auditor `audit-1`)
- **Timestamp (UTC):** `2026-12-21T00:45Z`
- **Verdict:** **PASS (NOVEL / CLEAR — READY FOR VERIFICATION & REPORT)**
- **Target:** `arXiv:1205.1358v3` (`Wollic12-techreport-v2.2.tex`, Section 5, L1334 & L1533–1541, item 2: finite Łoś–Tarski for full $\exists^*\forall^2$ with equality over finite purely relational vocabularies; *WoLLIC 2012* LNCS 7456 `doi:10.1007/978-3-642-32621-9_22`, paywalled VoR unverified for Section 5). Proved **TRUE** with explicit bound $N(k, \tau)$.

## 1. Local Tools & Repo Check
- **`tools/novelty_grep.py` (9 terms):** `6` lines across `4/260` files — `IIS-C-6012` / `IIS-C-6013` (this repo's own sibling claims for items 1 and 3–4) and 2 `watch-1` HexagonMath snapshots mentioning `"two universal constants"` (communication complexity, unrelated).
- **`tools/isitsolved_watch.py query`:** `1205.1358` → `IIS-C-6012`, `IIS-C-6013` (own siblings only); `Sankaran`, `Los-Tarski`, `preservation under extensions` → `0` relevant hits.

## 2. Live arXiv & Direct `.tex` Scans (`tools/arxiv_fetch.py`)
- `abs 1205.1358`: `v3` (`2012-07-12`, no newer version).
- `all:"preserved under extensions" AND all:finite AND (all:quantifier OR all:prefix OR all:first-order)`: `4` (`2607.12970v2`, `2605.10829v1`, `2204.02108v1`, `1511.05888v2`).
- `all:"upward closed" AND all:"induced substructures" AND all:"first-order"`: `0`.
- `au:Dawar AND au:Sankaran`: `2` (`2011.02894v2` MSO undecidability, `2007.05459v2` *CSL 2021*).
- `au:Lopez AND (all:preservation OR all:Tarski OR all:"substructures")`: `20` (unrelated Lopez names in top 10 checked).
- `au:Chen AND au:Flum AND (all:Tarski OR all:preservation OR all:"induced subgraph")`: `1` (`2008.00420v1`).
- **Direct `.tex` scans:** `2605.10829/preservation-semirings.tex` (Brinke–Dawar–Grädel–Pago, May 2026: only 1 passing citation to `DawarSan21` in intro; `0` hits for `1205.1358`/`forall^2`/`exists^2`/`two universal`/`two existential`) and `2607.12970/main.tex` (Yiwen Ding, Aug 2026: `0` hits for same tokens).

## 3. Citation Graphs (`S2`, `OpenAlex` single-work, `OpenCitations v2`, `CrossRef`)
- **Semantic Scholar:**
  - `DOI:10.1007/978-3-642-32621-9_22/citations` & `ARXIV:1205.1358/citations`: **`HTTP 200`, `next=None`, `count=9`** (identical list: `2007.05459`, `ICLA 2019`/`1811.06459`, `1609.06297`, *APAL* 2016 `10.1016/j.apal.2015.11.001`, `MFCS 2014`/`1401.5953`, `1302.4350`, and `2012` TR `CorpusId:5755641`).
  - `DOI:10.1017/jsl.2023.99`: `HTTP 404`; `CorpusId:5755641`, `ARXIV:2007.05459/citations`, `ARXIV:1302.4350`: `HTTP 429`.
- **OpenAlex single-work (`filter=cites:` still `HTTP 429` until `~2026-12-21T04:40Z`):**
  - `10.1007/978-3-642-32621-9_22` (`W1506854270`): `cit=6`, `cby=[2023:1, 2020:1, 2019:1, 2016:1, 2015:1, 2014:1]`, `retracted=False` (note `2023:1` aligns with Lopez 2023 thesis `tel-04534568v2`, PDFKit-closed in Gate 2 / `AUDIT.md`).
  - `10.1017/jsl.2023.99` (`W4390584878`): `cit=1`, `cby=[2026:1]`, `retracted=False`.
  - `10.4230/LIPIcs.CSL.2021.18` (`W3041384841`): `cit=8`, `cby=[2026:1, 2025:1, 2024:1, 2023:1, 2022:1, 2021:2, 2020:1]`, `retracted=False`.
  - `10.1016/j.apal.2015.11.001` (`W2250429043`): `cit=10`, `cby=[2024:1..2014:1]`, `retracted=False`.
  - `10.46298/lmcs-21(1:10)2025` (`W3157558637`, *Multi-Structural Games and Number of Quantifiers*, 2025) and `10.1109/lics52264.2021.9470756` (`W3176329934`, LICS 2021): OA abstracts verified orthogonal.
- **OpenCitations v2:** `10.1007/978-3-642-32621-9_22` (`4`), `10.1017/jsl.2023.99` (`0`), `10.4230/LIPIcs.CSL.2021.18` (`3`: `2104.14709`, `lmcs-21(1:10)2025`, `lics52264.2021.9470756`).
- **CrossRef:** `10.1007/978-3-642-32621-9_22` `HTTP 200` (`cit=4`); `10.1017/jsl.2023.99` `HTTP 429`.

## 4. Other Registries & `AUDIT.md` Residual Checks
- **Registries:** `HexagonMath v1 (?q=)` `5/5` → `0`; `Zenodo` `4` queries → `0` relevant hits (noise: Cullinane/spider taxonomy); `Figshare` `3` queries → `0` relevant hits; `GitHub REST` repos `3/3` → `0` & issues `2/2` → `0`; `HAL` `3/3` → `0`; `OEIS` → `0`.
- **Web residual checks (`4` queries):**
  - **Sankaran 2012 TR (`CorpusId:5755641`, *Using Preservation Theorems for Inexpressibility Results in First Order Logic*):** summary confirms alternative inexpressibility route over arbitrary structures (not finite $\exists^*\forall^2$ Łoś–Tarski).
  - **Sági 2024:** surfaced Bogaerts–ten Cate–McLean–Van den Bussche (*LMCS* 2024, Tarski's relation algebra) and Gábor Sági's algebraic-logic work; no IEEE 2024 paper resolving finite $\exists^*\forall^2$ Łoś–Tarski found.
  - **Dawar & Sankaran (*EJC* 123, `103700`, 2025):** *MSO Undecidability for Hereditary Classes of Unbounded Clique-width* (`2011.02894v2`), orthogonal (Seese's conjecture).
  - **Lopez 2022 *Rapport de Mi-Parcours*:** internal PhD progress report, not publicly indexed (preceded LICS 2022 `2204.02108` and 2023 thesis `tel-04534568v2`, PDFKit-closed in Gate 2 / `AUDIT.md`).
  - **Dual `preserved under extensions` ($\forall^*\exists^2$ / $\exists^*\forall^2$) & `10.1017/jsl.2023.99` (2025–2026):** `0` prior resolutions found.

## 5. Honest Disclosures (Not Covered / Blocked / Unread)
- **OpenAlex `filter=cites:`** `HTTP 429` until `~2026-12-21T04:40Z` — **explicitly queued `W1506854270`, `W4390584878 [2026:1]`, `W3041384841 [2026:1]`, and `W2250429043`** for post-reset check.
- **Paywalled / unindexed unread texts:** *WoLLIC 2012* LNCS 7456 pp. 291–305 (Section 5 attributed to `arXiv:1205.1358v3` `Wollic12-techreport-v2.2.tex`), *APAL* 2016 (`10.1016/j.apal.2015.11.001`; arXiv `1302.4350`/`1401.5953`/`1609.06297` covered), *JSL* 2024 (`10.1017/jsl.2023.99`; `2008.00420` covered), *EJC* 2025 (`2011.02894` covered), Sankaran 2012 TR `CorpusId:5755641` PDF (`S2 429`), Lopez 2022 internal *Rapport de Mi-Parcours* (unindexed), and any unindexed Sági 2024 IEEE item.
- **`S2` `429`/`404`:** `CorpusId:5755641`, `2007.05459/citations`, `1302.4350`, `10.1017/jsl.2023.99`; **`CrossRef 429`:** `10.1017/jsl.2023.99`; **`dblp`:** Anubis PoW not accessed.
