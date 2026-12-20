# Gate 2 Novelty Audit (`watch-2`) — `sankaran-1205.1358-e1a3-los-tarski`

- **Verdict:** **`PASS`** (zero prior equality-free purely relational $\exists\forall^3$ counterexample refuting items 3 & 4 of `arXiv:1205.1358v3` found across all citing arXiv `.tex` sources, S2/OC/CR closure, repos, or web)
- **Timestamp:** `2026-12-20T20:05Z`–`2026-12-20T20:07Z`
- **Role separation:** `watch-2` ∉ `{scout-2, check-2}`
- **Target:** Abhisekh Sankaran, Bharat Adsul, Vivek Madan, Pritish Kamath, and Supratik Chakraborty, *"Preservation under Substructures modulo Bounded Cores"*, `arXiv:1205.1358v3` (`2012-07-12`, *WoLLIC 2012* LNCS 7456, `doi:10.1007/978-3-642-32621-9_22`), *Further Observations* (`Wollic12-techreport-v2.2.tex` `L1533–1541`), items **3** ($\exists^*\forall^3$) and **4** ($\exists\forall^4$ without equality) — both **DISPROVED (`FALSE`)** via a single equality-free purely relational $\exists\forall^3$ sentence over $\{\le, S, U\}$.

## Checks Executed (`2026-12-20T20:05Z–20:07Z`)

1. **Primary `.tex` verbatim check:** Verified `tools/.arxiv_cache/eprint/1205.1358/Wollic12-techreport-v2.2.tex` `L1528–1562`; matches `TARGET.md` verbatim (`L1539–1540` items 3 & 4; `L1553–1557` confirms Gurevich–Alechina $\chi$ uses constants).
2. **Citation graphs (`S2`, `OC v2`, `CR`):**
   - **CrossRef:** `10.1007/978-3-642-32621-9_22` (*WoLLIC 2012*, `cited: 4`), `10.1016/j.apal.2015.11.001` (*APAL 2016*, `cited: 4`), `10.1007/978-3-662-44522-8_40` (*MFCS 2014*, `cited: 1`).
   - **OpenCitations v2:** `WoLLIC 2012` `4/4` (`CSL 2021.18`, `WoLLIC 2012` self, `MFCS 2014`, `ICLA 2019`); `APAL 2016` `3/3` (`JSL 2024` Chen–Flum, `APAL 2022` Andréka et al., `ICLA 2019`); `MFCS 2014` `0/0`.
   - **Semantic Scholar (`3/3` `200 OK`, `next=None`):**
     - `DOI:10.1007/978-3-642-32621-9_22/citations`: `9/9` (`2007.05459` Dawar–Sankaran *CSL 2021*, `1811.06459` *ICLA 2019*, `1609.06297` Sankaran PhD thesis, `10.1016/j.apal.2015.11.001`, `1401.5953` *MFCS 2014*, `1302.4350`, `CorpusId:5755641` Sankaran et al. 2012 inexpressibility report).
     - `DOI:10.1016/j.apal.2015.11.001/citations`: `1/1` (`1609.06297`).
     - `DOI:10.1007/978-3-662-44522-8_40/citations`: `7/7` (`2008.00420` Chen–Flum *LICS 2021 / JSL 2024*, `1811.01014` thesis summary, `1705.04493` *CSL 2017*, `1609.06297`, `APAL 2016`, `ICALP 2016.97`, `1401.5953`).
3. **Full `.tex` scans of ALL 8 citing arXiv papers + `2607.12970` (`tools/arxiv_fetch.py`):**
   - `2007.05459` (Dawar–Sankaran *CSL 2021*, `intro.tex` & `conclusion.tex` read in full): strengthens to arbitrary quantifier alternation for $\Sigma_{2n+1}$ (with equality / growing vocab); does not refute purely relational equality-free $\exists\forall^3$ or $\exists\forall^4$.
   - `1609.06297` (Sankaran PhD thesis): inspected `need-to-investigate-new-classes.tex` commented `GLT(k)` sketch (uses constants `{≤, S, a, b}` + `U`, not equality-free $\exists\forall^3$); `1811.06459`, `1811.01014`, `1401.5953`, `1302.4350`, `2008.00420`, `1705.04493`: `0` collisions.
   - `2607.12970v2` (July 2026, equality-free fluted fragment Łoś–Tarski): `.tex`-scanned, `0` hits for Sankaran/Alechina/Gurevich/$\exists\forall^3$.
4. **Live `tools/arxiv_fetch.py` (`4/4` OK):** `--id-list 1205.1358` (`v3` latest, `2012-07-12`); `preservation under extensions`, `au:Sankaran`, and `existential universal preservation finite` queries returned no prior equality-free $\exists\forall^3$ counterexample.
5. **Local corpus & `isitsolved.com`:**
   - `tools/novelty_grep.py`: `19` truncated lines across `11/238` files, all unrelated (`Tarski` exp/fixed-point/`FO^3`, `Chakraborty` sumsets/catalytic).
   - `tools/isitsolved_watch.py query`: `1205.1358` `{}`; `Sankaran`/`Los-Tarski`/`preservation under extensions` `0` relevant hits.
6. **GitHub REST API, HexagonMath, Zenodo, Figshare:**
   - **GH:** `repositories` (`1205.1358`, `"los-tarski" finite`) `0/0`; `issues` (`1205.1358`, `Sankaran Los-Tarski`) `0/0`.
   - **HexagonMath (`api/v1/works`):** `Sankaran`/`1205.1358`/`Los-Tarski`/`Alechina` all `0`.
   - **Zenodo:** `"1205.1358"` `0`, `"Preservation under Substructures modulo Bounded Cores"` `0`.
   - **Figshare:** `Sankaran Los-Tarski` `0`, `1205.1358` `5` (unrelated).
7. **Web search (`3` queries):** confirmed Alechina–Gurevich 1997, Dawar–Sankaran *CSL 2021*, and Sankaran et al. 2012 inexpressibility report (`CorpusId:5755641`, distinct); `0` prior equality-free purely relational $\exists\forall^3$ counterexamples found.

## Disclosed Residuals (Not Covered)

- **Semantic Scholar `ARXIV:1205.1358`:** `HTTP 429` (covered via published DOI `10.1007/978-3-642-32621-9_22` `9/9 next=None`).
- **OpenAlex `filter=cites:`:** daily IP `HTTP 429` cooldown until `2026-12-21T04:40Z` (re-check at Gate 3 if after reset).
- **Paywalled full-text PDFs not directly read:** *WoLLIC 2012* LNCS 7456 (`10.1007/978-3-642-32621-9_22`), *APAL 2016* (`10.1016/j.apal.2015.11.001`), *MFCS 2014* (`10.1007/978-3-662-44522-8_40`), *ICLA 2019* (`10.1007/978-3-662-58771-3_8`) — all represented by `.tex`-scanned arXiv counterparts (`1205.1358v3`, `1401.5953`, `1811.06459`, `1609.06297`). Also Alechina–Gurevich 1997 LNCS 1261 PDF not directly read.
- **OEIS / X:** OEIS skipped (irrelevant); X not searched (no `chrome-devtools`).
