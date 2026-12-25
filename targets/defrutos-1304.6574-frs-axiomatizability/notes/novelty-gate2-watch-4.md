# Gate 2 Novelty Check — `defrutos-1304.6574-frs-axiomatizability`

- **Reviewer:** `watch-4` (independent; did not author target; therefore **excluded from Gate 3** on this target)
- **UTC timestamp:** `2026-12-23T22:01:50Z` – `2026-12-23T22:03:49Z`
- **Verdict:** **PASS** (no prior resolution of the final-ready simulation `fRS` / `≤_I^{bf}` finite unconditional axiomatizability conjecture found across verified open sources, citation graph, and registries; see disclosed residuals below).

---

## 1. Verbatim Statement & Journal VoR Verification
- **Journal VoR:** Downloaded `https://lmcs.episciences.org/983/pdf` (DOI `10.2168/LMCS-9(2:11)2013` resolves to `https://lmcs.episciences.org/983`; saved to `scratch/lmcs-983.pdf`, 73 PDF pages, printed pagination `1–74`, submitted Mar. 6, 2012, published Jun. 26, 2013).
  - **Title nit:** VoR p. 1 title is *"Unifying the Linear Time-Branching Time Spectrum of **Strong** Process Semantics"* (`TARGET.md` omitted the word `"Strong"`).
  - **Printed p. 36 (PDF p. 36, right after Example 4.49 / Figure 12, before Definition 4.50):**
    > *"This example shows that it is quite difficult to characterize this semantics as a simulation one. Furthermore, we conjecture that it is not finitely axiomatizable in the classic way (that means using only unconditional axioms). As a matter of fact, we were also unable to find any conditional axiomatization, what we interpret as a ``proof'' of the fact that these new branching semantics are quite strange."*
  - **Definition 4.50 & Theorem 4.51 (VoR p. 36):** Define `final-ready simulation` (`p ⊑_fRS q`) and prove `p ⊑_fRS q iff p ≤_I^{bf} q`.
  - **Conclusions (VoR p. 70):** No further discussion of `fRS` axiomatizability.
- **arXiv LaTeX source (`scratch/1304.6574/1304.6574v1.tex`):**
  - Lines 992–994 confirm `"we abbreviate ground-completeness for completeness because this is the only kind we use along the paper"`.
  - Line 813 introduces `BCCSP(Act)` for an arbitrary set of actions `Act` (neither explicitly restricted to finite nor explicitly required to be infinite), matching `TARGET.md`'s finite/infinite `Act` dichotomy.
  - Line 3332 matches VoR p. 36 verbatim.
  - Grep for `final-ready|fRS|fFS|bf\}|conjecture`: no other occurrences beyond §4.4 (lines 3288–3366) and an unrelated resolved remark on line 1214.

---

## 2. Local Dedup & Registry Checks
- **`tools/novelty_grep.py`:** Scanned 532 files for `"1304.6574" "LMCS-9(2:11)2013" "de Frutos" "Frutos Escrig" "fRS" "ready simulation" "finite ready simulation" "axiomatizability"` — all 20 returned lines (truncated across 8 files) are unrelated (`frsb` spin-glass repos, `befrs_lower` Erdős 1182, Clote–Krajíček Problem 5, base64 commit blob). **0 collisions.**
- **`tools/isitsolved_watch.py query`:**
  - `1304.6574`: `counts={}`
  - `ready simulation`: `counts={'outclaim': 1}` (unrelated total eight-coloring)
  - `Frutos Escrig`: `counts={}`
- **`lefttosolve.com/api/problems?q=...`:**
  - `BCCSP`: `total=0`; `Frutos`: `total=0`
  - `1304.6574`: `total=15` (top hits unrelated: `mo-65742`, `mo-130469`, `arxiv-2302.13040`)
  - `final-ready simulation`: `total=983` (top hits unrelated token matches: `wpc-final-state-conjecture`, `lucys-moonlight-bb6`, `mo-411897`)
- **`hexagonmath.org/api/v1/works?q=...`:**
  - `1304.6574`, `final-ready`, `Frutos`: **0 works** each.
- **`HAL` (`https://api.archives-ouvertes.fr/search/`):**
  - `"final-ready simulation"`, `"de Frutos Escrig" "axiomatization"`, `"de Frutos" "BCCSP"`: **0 hits** each.
- **`Zenodo` (`https://zenodo.org/api/records`):**
  - `"final-ready simulation"`: `0`; `1304.6574`: `0`; `"de Frutos Escrig" BCCSP`: `3` unrelated basal-cell-carcinoma (`BCC`) hits.
- **`Figshare` (`https://api.figshare.com/v2/articles/search`):**
  - `final-ready simulation`: 10 unrelated hits; `1304.6574`: 10 unrelated hits; `de Frutos Escrig`: 5 unrelated Petri-net/pi-calculus hits (Oct 2026).
- **`DataCite` (`https://api.datacite.org/dois`):**
  - `1304.6574`: `0` hits; `LMCS-9(2:11)2013`: `0` hits; `final-ready simulation`: 10 unrelated Zenodo/Dryad token hits.
- **`GitHub` (`api.github.com/search/{repositories,issues}`):**
  - Repos `1304.6574`, `final-ready simulation`, `de Frutos Escrig`: **0** each.
  - Issues `1304.6574`: **0**; `final-ready simulation`: top 10 of 15,956 token hits unrelated.

---

## 3. Citation Graph (`OCv2` 1st-hop + 2nd-hop) & `arXiv` / Web
- **`OCv2` 1st-hop (`scratch/defrutos_ocv2.json`):**
  - `doi:10.2168/lmcs-9(2:11)2013`: **10/10** citers retrieved (`arxiv:1304.6574` returned HTTP 400 on OCv2). All 9 DOIs titled via `OC Meta v1` and the 1 arXiv ID checked via `arXiv API`:
    1. `arxiv:2305.17671` — Bisping & Jansen, *"Linear-Time--Branching-Time Spectroscopy Accounting for Silent Steps"* (energy-game characterization of weak LTBT spectrum; abstract checked — distinct).
    2. `10.4230/lipics.concur.2020.18` — Aceto, Castiglioni, Fokkink, Ingólfsdóttir, Luttik, *"On the Axiomatisability of Parallel Composition: A Journey in the Spectrum"* (*CONCUR 2020* — parallel composition axiomatisability, distinct).
    3. `10.46298/lmcs-18(3:19)2022` — Bisping & Jansen, *"Deciding All Behavioral Equivalences At Once: A Game For Linear-Time--Branching-Time Spectroscopy"* (*LMCS* 2022 — decidability games, distinct).
    4. `10.1016/j.tcs.2018.12.004` — Aceto, Della Monica, et al., *"When Are Prime Formulae Characteristic?"* (*TCS* 2019 — journal version of #6, distinct).
    5. `10.1007/978-3-662-48057-1_6` — Aceto, Della Monica, et al., *"When Are Prime Formulae Characteristic?"* (2015 — distinct).
    6. `10.1016/j.jlamp.2018.06.006` — Gregorio-Rodríguez, Llana, et al., *"An Axiomatic Semantics For Iocos_ Conformance Relation"* (*JLAMP* 2018 — `iocos_`, distinct).
    7. `10.1007/978-3-662-43613-4_7` — Gregorio-Rodríguez, Llana, et al., *"Effectiveness For Input Output Conformance Simulation Iocos_"* (2014 — distinct).
    8. `10.1007/978-3-031-66438-0_3` — Muroya & Sanada, *"Preorder-Constrained Simulations For Program Refinement With Effects"* (2024 — effectful refinement, distinct).
    9. `10.1016/j.tcs.2021.09.036` — Zhang, Zhu, Zhang, *"Encoding Safety In CLL"* (*TCS* 2022 — distinct).
    10. `10.4204/eptcs.412.6` — Bisping & Jansen, *"One Energy Game For The Spectrum Between Branching Bisimilarity And Weak Trace Semantics"* (*EXPRESS/SOS 2024* — distinct).
- **`OCv2` 2nd-hop:** All **9** hop-1 DOIs queried; **100%** of unique hop-2 identifiers (**16 DOIs + 3 arXiv IDs**) titled/checked:
  - `arxiv:2006.05463` / `10.1016/j.jlamp.2022.100778` (regular monitors)
  - `arxiv:2305.17671` (same as hop-1 #1)
  - `arxiv:2405.13697` / `10.4204/eptcs.428.3` (complexity of deciding characteristic formulae in branching-time spectrum)
  - `10.1007/978-3-031-15629-8_1` (CSP parallel composition & CCS restriction non-finite axiomatisability)
  - `10.1007/978-3-031-37706-8_5` (energy games)
  - `10.1007/978-3-031-66438-0_3` (same as hop-1 #8)
  - `10.1007/978-3-319-51963-0_4` & `10.1016/j.jlamp.2019.04.005` (`iocos` logical characterisations & rule formats)
  - `10.1007/978-3-319-72056-2_1` (modal logic completeness)
  - `10.1007/978-3-662-49192-8_40` (formal e-contracts simulation)
  - `10.1016/j.ic.2023.105009` & `10.1109/lics52264.2021.9470737` (failure trace test suites)
  - `10.1016/j.tcs.2018.12.004` (same as hop-1 #4)
  - `10.1145/2695664.2695853` (mCRL2 ready simulation & `iocos`)
  - `10.1145/3379508` (inputs & outputs in CSP)
  - `10.4204/eptcs.412.6` (same as hop-1 #10)
  - `10.4230/lipics.concur.2022.6` (branching bisimulation congruence over CCS)
  - **0** hits mentioning `fRS` / `final-ready simulation` axiomatizability.
- **`arXiv API`:**
  - `all:final-ready+AND+all:simulation`: 15 recent hits (all unrelated).
  - `all:Frutos+AND+all:Escrig+AND+all:axiomatiz`: only `1008.2108v1` (covariant-contravariant / conformance simulation, pre-2013).
  - `all:Frutos+AND+all:Gregorio+AND+all:Palomino`: `0`; `all:constrained+AND+all:simulation+AND+all:BCCSP`: `0`; `all:ready+AND+all:simulation+AND+all:finite+AND+all:axiomatiz`: `0`.
- **`search_web`:** 9 queries covering `"final-ready simulation"`, `"final failure simulation"`, `"LMCS-9(2:11)2013"`, de Frutos–Gregorio–Palomino–Romero, Aceto–Castiglioni–Fokkink–Ingólfsdóttir–Luttik, `eptcs.412.6`, `j.tcs.2021.09.036`. No prior resolution found.

---

## 4. Disclosed Residuals (for Gate 3)
- **Rate-limited APIs:**
  - `Semantic Scholar` (`ARXIV:1304.6574`): `HTTP 429` (1 shot, stopped cleanly). Note `scout-1`'s `TARGET.md` reports `12` `S2` citations vs `10` in `OCv2` — the `2` extra `S2` citers were **not independently inspected** by `watch-4`.
  - `OpenAlex`: skipped (HTTP 429 holdoff until `~2026-12-24T04:40Z`).
  - `DBLP`: not queried (Anubis PoW).
- **Unread full texts:** Hop-1/hop-2 papers were screened by title/abstract/metadata (not read cover-to-cover), notably `10.46298/lmcs-18(3:19)2022` (OA), `10.4230/lipics.concur.2020.18` (OA), `10.4204/eptcs.412.6` (OA), `10.1007/978-3-031-66438-0_3` (paywalled), and `10.1016/j.jlamp.2018.06.006` (paywalled).
- **Minor bibliographic nit:** `TARGET.md` omits `"Strong"` from the *LMCS* VoR title (*"...of Strong Process Semantics"*).
