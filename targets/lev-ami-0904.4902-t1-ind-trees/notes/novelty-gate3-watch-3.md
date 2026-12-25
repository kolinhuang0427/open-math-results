# Gate 3 Final Novelty Receipt — `lev-ami-0904.4902-t1-ind-trees` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T08:04:44Z`
- **Reviewer:** `watch-3` (independent: `scout-3` authored, `check-1` verified, `watch-1` ran Gate 2 + OA/S2 addenda, `audit-3` passed blind Pro audit)
- **Target:** `targets/lev-ami-0904.4902-t1-ind-trees/` — Lev-Ami, Immerman, Reps, Sagiv, Srivastava, & Yorsh, *"Simulating Reachability using First-Order Logic with Applications to Verification of Linked Data Structures"*, *LMCS* **5**(2:12):1–30, 2009 (`doi:10.2168/LMCS-5(2:12)2009`, `arXiv:0904.4902v2`, pure OA *LMCS*), Section 8 (*Conclusions*, p. 28: *"We conjecture, for example, that $T_1 + \mathrm{Ind}$ is TC-complete for trees."*).
- **Verdict:** **`PASS`** (0 prior proofs of TC-completeness of $T_1 + \mathrm{Ind}$ w.r.t. $A_{\Sigma t}$ found; **closed `S2` residual with `94/94` records**; **6 newly scanned full-text OA PDFs** incl. `2511.20193` *POPL 2026*, `2404.04515` *PLDI 2024*, `2505.14092` *CAV 2025*, `Pagel 2020` 266 pp., `Liu 2018` 178 pp., and near-miss `1210.2620` *LMCS 2012* — all clean!).

## 1. Citation Graph Audit (`S2 94/94` + `OpenAlex 20/21` + `OCv2 12/12`)

- **Semantic Scholar (`DOI:10.2168/LMCS-5(2:12)2009`):** **`HTTP 200`, `citationCount=94`, `returned=94`** (closed Gate 2 `watch-1`'s `S2 429` residual!). Keyword-filtered all `94/94` titles + listed all `2022–2026` titles (`6`):
  - `2025` — Elad, Murali, Shoham, *"Separating the Wheat from the Chaff"* (*POPL 2026*, `arXiv:2511.20193`, `10.1145/3776671`) — **freshly scanned (`40` pp., `2,085` lines, `PDFKit`)**; `[44]` is bibliography-only, `0` hits for `TC-complete`/`T_1 + Ind`.
  - `2025` — Faella & Parlato, *"Verifying Tree-Manipulating Programs via CHCs"* (*CAV 2025*, `arXiv:2505.14092`) — **freshly scanned (`46` pp., `2,616` lines)**; line 975 cites `[42]` only as background, `0` hits for `TC-complete`/`T_1 + Ind`.
  - `2024` — Murali, Rivera, Madhusudan, *"Predictable Verification using Intrinsic Definitions"* (*PLDI 2024*, `arXiv:2404.04515`) — **freshly scanned (`42` pp., `2,155` lines)**; line 1082 cites `[36]` only as background, `0` hits for `TC-complete`/`T_1 + Ind`.
  - `2015` — El Ghazi, Taghdiri, Herda (*NFM 2015*, `10.1007/978-3-319-17524-9_11`, iterative invariant injections for Alloy/SMT transitive closure — Springer paywall, residual).
  - `2014` — Horbach & Sofronie-Stokkermans (*IJCAR 2014*, `10.1007/978-3-319-08587-6_14`, locality transfer — Springer paywall, residual).
  - `2013` — Itzhaky, Banerjee, Immerman, Nanevski, Sagiv (*CAV 2013*, `10.1007/978-3-642-39799-8_53`, EPR reasoning about reachability in linked data structures — Springer paywall; `software.imdea.org/~aleks/papers/cav13.pdf` returned `404`; residual).
- **OpenAlex (`W2950585514`, `doi:10.2168/LMCS-5(2:12)2009`):** `HTTP 200` (`cited_by_count=21`, `returned=20/20`, `rem` healthy):
  - **`Pagel 2020`** (*"Decision Procedures for Separation Logic: Beyond Symbolic Heaps"*, TU Wien PhD thesis, `266` pp., `12,884` lines) — **freshly scanned clean** (bibliography-only ref at line 12670).
  - **`Liu 2018`** (*"Efficient Verification of Programs with Complex Data Structures Using SMT Solvers"*, KIT PhD thesis, `178` pp., `7,776` lines) — **freshly scanned clean** (line 1860 cites Lev-Ami et al. 2009 only for FO non-axiomatizability).
  - `Peña 2022` & `Murali 2024` (`ideals.illinois.edu`) returned **`HTTP 403`** (stopped without bypassing — residual).
- **OpenCitations v2 (`doi:10.2168/LMCS-5(2:12)2009`):** `HTTP 200`, `12/12` (subset of above, already resolved in Gate 2).

## 2. Notable Near-Miss Scanned & Distinguished

- **`arXiv:1210.2620`** — Amélie Gheerbrant and Balder ten Cate, *"Complete Axiomatizations of Fragments of Monadic Second-Order Logic on Finite Trees"* (*LMCS* **8**(4), 2012; **freshly scanned `41` pp., `3,132` lines, `PDFKit`**).
  - **Why distinct:** Axiomatizes `MSO`, `FO(TC_1)`, and `FO(LFP_1)` over **finite** node-labeled **sibling-ordered** trees with primitive `<`, `<_ch`, `≺`, `≺_ns` and the **bottom-up well-founded induction scheme** $\forall x(\forall y((x<y \lor x \prec y) \to \varphi(y)) \to \varphi(x)) \to \forall x\varphi(x)$ (which explicitly rules out infinite trees such as the comb $T_{\mathrm{comb}}$). Does **not** cite `Lev-Ami` or `0904.4902`, and does **not** prove TC-completeness of Lev-Ami et al.'s first-order `T_1 + Ind` w.r.t. $A_{\Sigma t}$ over all (finite and infinite) TC-models of unordered `Sel`-edge-labeled trees.

## 3. Mandatory Registries, Local Snapshots & Web Queries

- **`tools/novelty_grep.py`:** `0` relevant hits (`0904.4902`/`LMCS-5(2:12)2009`/`TC-complete`/`Simulating Reachability`/`Lev-Ami`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `"0904.4902"` → `{}`, `"LMCS-5(2:12)2009"` → `{}`, `"TC-complete"` → `open=8`/`report=28` (top 4/14 unrelated), `"T_1 + Ind"` → capped broad noise.
- **`lefttosolve.com` (`/api/search`):** `"TC-complete"` → `5` unrelated (`Peano`, `transpositions`, etc.).
- **`hexagonmath.org` (`/api/v1/works`):** `total=0` for `"TC-complete"` and `"Lev-Ami"`.
- **`mathdiscoveries.org/sitemap.xml`:** `5` hits (`microtransitive-banach`, `transitive-tournament-five` — unrelated).
- **`Figshare` (`POST` `"TC-complete transitive closure trees"`):** `[]`.
- **`Zenodo`:** `"0904.4902"` → `0`, `"LMCS-5(2:12)2009"` → `0`. Broad `"TC-complete" "trees"` → `58,767` (noise).
- **`DataCite`:** timed out (`-1`; Gate 2 `watch-1` previously got `HTTP 200`, `0/0/1` source only).
- **`HAL`:** `HTTP 200`, `numFound=0`.
- **`arXiv API`:** `all:"TC-complete"` → `1` (`2608.19557v1` scheduling, unrelated); 2nd query `all:"Simulating Reachability"` returned **`HTTP 429` — stopped immediately**.
- **`GitHub Issues`:** `"0904.4902"` → `0`. Broad `"TC-complete" "trees"` → `254`.
- **`search_web` (6 targeted queries):** `TC-complete trees Lev-Ami/0904.4902`, `Simulating Reachability axiomatization`, `Itzhaky CAV 2013`, `Horbach–Sofronie-Stokkermans IJCAR 2014`, `El Ghazi–Taghdiri–Herda NFM 2015`, `Gheerbrant–ten Cate LMCS 2012` — `0` prior resolutions of `T_1 + Ind` TC-completeness for trees.

## 4. Disclosed Residuals

1. **Paywalled / `403` secondary literature:** `Itzhaky et al.` *CAV 2013* (`10.1007/978-3-642-39799-8_53`, `imdea.org` mirror `404`), `Horbach & Sofronie-Stokkermans` *IJCAR 2014* (`10.1007/978-3-319-08587-6_14`), `El Ghazi–Taghdiri–Herda` *NFM 2015* (`10.1007/978-3-319-17524-9_11`), and `ideals.illinois.edu` theses (`Peña 2022`, `Murali 2024`, `HTTP 403` — not bypassed).
2. **API caps / gaps:** `1` of `21` `OpenAlex` citers unreturned (`20/21` checked; `S2` returned `94/94`); `arXiv API` `429` after 1st query (stopped); `DataCite` timeout (Gate 2 clean); `isitsolved.com` API result caps; broad `Zenodo`/`GH` counts unexhausted.
