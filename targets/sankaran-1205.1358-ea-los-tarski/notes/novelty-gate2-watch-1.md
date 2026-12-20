# Gate 2 Novelty Receipt (`watch-1`) — `sankaran-1205.1358-ea-los-tarski`

- **Verdict:** **`PASS`** (no prior resolution found for finite Łoś–Tarski preservation on the full $\exists^*\forall$ fragment with equality over finite structures of purely relational vocabularies)
- **Timestamp (UTC):** `2026-12-20T20:02Z`–`2026-12-20T20:05Z`
- **Role separation:** Gate 2 = `watch-1` (distinct from author `scout-2` and checker `check-1`)
- **Target:** Abhisekh Sankaran, Bharat Adsul, Vivek Madan, Pritish Kamath, and Supratik Chakraborty, *"Preservation under Substructures modulo Bounded Cores"*, `arXiv:1205.1358v3` (`2012-07-12`; *WoLLIC 2012* LNCS 7456 pp. 291–305, `doi:10.1007/978-3-642-32621-9_22`), *Further Observations* (`Wollic12-techreport-v2.2.tex`, L1533–1541, item 1: *"Full $\exists^*\forall$ fragment (in particular, the 'with-equality' case)"*) — proved **TRUE** with explicit bound $n(k, \tau)$.

## Checks Executed (`2026-12-20T20:02Z`–`2026-12-20T20:05Z`)

1. **Primary `.tex` verbatim check (`tools/.arxiv_cache/eprint/1205.1358/Wollic12-techreport-v2.2.tex`):**
   - Verified L1520–1555 verbatim against `TARGET.md` (item 1 = full $\exists^*\forall$ fragment, with equality; items 2–4 = $\exists^*\forall^2$, $\exists^*\forall^3$, $\exists\forall^4$ without equality). Confirmed `lemma:los-tarski-holds-for-EA` and `lemma:los-tarski-holds-for-E*A-without-equality` are the only positive $\exists^*\forall$ lemmas in `1205.1358v3`.
2. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Queries: `"1205.1358" "642-32621-9_22" "los-tarski" "bounded cores" "sankaran"`
   - Result: `# 0 lines across 0/238 files in 0.05s`.
3. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - `"1205.1358"`: `{}`; `"Sankaran"`, `"Los-Tarski"`, `"bounded cores"`: only unrelated hits (zeta function, Tarski exponential/fixed-point, hyperbolic/prime-sum reports).
4. **Full 2-Hop Semantic Scholar Citation Graphs + Direct Follow-Up `.tex` Scans:**
   - `DOI:10.1007/978-3-642-32621-9_22/citations`: **`200 OK`, `9/9` (`next=None`)**; `ARXIV:1205.1358/citations`: **`200 OK`, `9/9` (`next=None`)** — identical union of 9 citers, **all** arXiv follow-ups directly fetched and `.tex`-scanned:
     - `2007.05459v2` (Dawar & Sankaran, *CSL 2021*, `LIPIcs.CSL.2021.18`): read `intro.tex` & `conclusion.tex` — proves extension-closed $\Sigma_{2n+1} \not\subseteq \Pi_{2n+1}$ and notes Compton/Gurevich 1984 (**extension-closed** $\Sigma_2 \subseteq \Sigma_1$, dual of substructure-closed $\Pi_2$, NOT substructure-closed $\exists^*\forall$!).
     - `1811.06459v1` (Sankaran 2018 / `10.1007/978-3-662-58771-3_8` 2019): read `strong-failure-of-LT-in-finite.tex` — constructs hereditary $\exists^{k+1}\forall^3$ sentences not in $\exists^k\forall^*$; does not touch $\exists^*\forall$.
     - `1609.06297v1` (Sankaran PhD thesis, 2016), `1811.01014v1` (Dissertation Summary), `1401.5953v1` (*MFCS 2014* `10.1007/978-3-662-44522-8_40`), `1302.4350v2` (precursor of *APAL 2016* `10.1016/j.apal.2015.11.001`): `.tex`-scanned — zero resolution of finite Łoś–Tarski for $\exists^*\forall$ with equality.
     - `2012` Sankaran–Limaye–Sundararaman (*Using Preservation Theorems for Inexpressibility Results in First Order Logic*): orthogonal application.
   - **2nd-hop S2 citers:**
     - `Sankaran2019` (`1/1`), `1811.06459` (`1/1`), `APAL2016` (`1/1`), `MFCS2014` (`7/7`), `arXiv:2007.05459` (`10/10`), `LICS2021` (`10.1109/LICS52264.2021.9470742`, `4/4`) — all `next=None`. Checked abstracts of `2605.10829v1` (semiring semantics), `2204.02108v1` (locality/Gaifman), `2112.15064v1` (Feferman–Vaught), `2104.14709v6` (multi-structural games), `2007.07879v2` (topological lens), `2503.02672v1` (O-trees) — all distinct.
5. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `--id-list 1205.1358,2007.05459`: `1205.1358v3` (`2012-07-12`) sole latest.
   - `au:Sankaran AND (all:"preservation" OR all:"Tarski" OR all:"substructure")`, `all:"Tarski" AND all:"substructure" AND (all:"finite" OR all:"equality")`, `all:"bounded cores" AND all:"preservation"`: no additional papers resolving item (1).
6. **OpenCitations v2, CrossRef, OpenAlex:**
   - **OpenCitations v2 (`200 OK`):** `4` citers (subset of S2's `9`).
   - **CrossRef:** **`HTTP 429`** at `20:02Z` (Gate 1 checked `4` citations).
   - **OpenAlex `W1506854270`:** `200 OK` (`cited_by_count: 6`, `counts_by_year`: `2023:1, 2020:1, 2019:1, 2016:1, 2015:1, 2014:1`); `filter=cites:W1506854270` remains **`HTTP 429`** until ~`2026-12-21T04:40Z`.
7. **HexagonMath (single-keyword API), GitHub, Zenodo:**
   - **HexagonMath:** `1205.1358` (`0`), `Sankaran` (`0`), `Los-Tarski` (`0`), `substructure` (`2` unrelated), `preservation` (`15` unrelated).
   - **GitHub REST Search:** `repositories?q=1205.1358` (`0`), `issues?q="1205.1358"` (`0`), `issues?q="Los-Tarski" "finite"` (`4`, not inspected beyond count — note check in Gate 3 if desired).
   - **Zenodo:** `"1205.1358"` (`0`), `"Preservation under Substructures modulo Bounded Cores"` (`0`).
8. **Web Search (`3` queries):**
   - `"Abhisekh Sankaran" (...)`, `"Preservation under Substructures modulo Bounded Cores" "2023" OR "2024" OR "2025" OR "2026"`, `"Revisiting" "generalized Łoś-Tarski" ...`, `"Extension preservation" "prefix" ...`, `"Łoś-Tarski" "finite" ...`: `0` prior resolutions of finite Łoś–Tarski for full $\exists^*\forall$ with equality found.

## Disclosed Not-Covered Residuals (for Gate 3)

- **OpenAlex `filter=cites:W1506854270` (`2023:1` citer) & CrossRef:** **`HTTP 429`** (OA daily IP cap resets ~`2026-12-21T04:40Z`).
- **S2 `CSL2021` DOI (`404`; covered via `ARXIV:2007.05459` `10/10`) & S2 search (`429`).**
- **GitHub `issues?q="Los-Tarski" "finite"` (`4` hits):** count retrieved, titles not printed in batch — inspect in Gate 3.
- **Non-arXiv / paywalled full texts:** `10.1007/978-3-642-32621-9_22` VoR, `10.1016/j.apal.2015.11.001` VoR, `10.1109/LICS52264.2021.9470742` full PDF (Lopez 2021), Aliaume Lopez's 2024 PhD thesis (*E. W. Beth Prize 2024*), `10.1109/Informatics62280.2024.10900837`, `abhisekhsankaran.github.io` (`404`), and X/social media.
