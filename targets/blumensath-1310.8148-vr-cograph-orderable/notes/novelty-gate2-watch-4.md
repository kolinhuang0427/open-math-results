# Gate 2 Novelty Check — `blumensath-1310.8148-vr-cograph-orderable`

- **Reviewer:** `watch-4` (independent; did not author target; therefore **excluded from Gate 3** on this target)
- **UTC timestamp:** `2026-12-23T23:05:47Z` – `2026-12-23T23:07:42Z`
- **Verdict:** **PASS** (no prior resolution of the cograph case of Conjecture 4.25 — *"Every VR-equational class that has property SEP is MSO₂-orderable"* — found across VoR, `S2` 10/10, `OCv2` 4/4 + 2nd-hop, 6 citing arXiv `.tex` sources, `HAL`, and all other registries; see disclosed residuals below).

---

## 1. Verbatim Statement & Journal VoR Verification
- **Journal VoR:** DOI `10.2168/LMCS-10(1:2)2014` resolves to `https://lmcs.episciences.org/793`; downloaded `https://lmcs.episciences.org/793/pdf` (`scratch/lmcs-793.pdf`, 36 pp., *LMCS* `10(1:2):1–36`, published Jan. 21, 2014) and read pp. 19–25 and 33–36 (`page_text`).
  - **Conjecture 4.25 (VoR / `Order-final.tex:1622–1624`):** *"Every VR-equational class that has property `SEP` is `MSO_2`-orderable."*
  - **VoR p. 22 (§4.5, `Order-final.tex:1923–1931`):**
    > *"As the next step towards Conjecture 4.25, the case of a VR-equational class of cographs suggests itself, but, so far, we were unable to find a proof. (See Section 5.2 for the definition of a cograph. Note that Corollary 4.30 contains a solution for complete multi-partite graphs, which are a special kind of cographs.)"*
  - **VoR p. 35 (§7 Conclusions, `Order-final.tex:3094–3101`):** Questions (a) (full Conjecture 4.25) and (b) (necessary & sufficient condition beyond `SEP` for arbitrary cographs / bounded clique-width) both remain open.
  - **Theorem 5.15 (`Thm: cographs`, `Order-final.tex:2616–2627`):** `Order-final.tex:2626` cites `(3) ⇒ (1)` to Corollary 6.12 of `Courcelle96b` (*TCS* `160(1996):87–143`). *(Paywalled full text of `Courcelle96b` not directly inspected; noted as residual below.)*

---

## 2. Citation Graph (`S2` 10/10 + `OCv2` 4/4 + 2nd-hop) & arXiv `.tex` Inspection
- **`Semantic Scholar` (`ARXIV:1310.8148`, HTTP `200`):** **`10` citations** (vs. `4` in `OCv2` — 6 extra citers surfaced!):
  1. `10.1016/j.tcs.2026.115759` (Dissaux & Nisse, 2026, *"Pathlength of outerplanar graphs"* — journal version of `10.1007/978-3-031-20624-5_11`; unrelated).
  2. **`arXiv:2503.02672`** (Courcelle, 2025, *"On describing trees and quasi-trees from their leaves"*): downloaded & grepped `.tex` — **0 hits** for `orderable|VR-equational|1310.8148|SEP|cograph`. **CLEARED.**
  3. **`arXiv:2111.04083`** (Courcelle, *Fund. Inf.* 2022, *"Order-theoretic Trees: Monadic Second-order Descriptions and Regularity"*): downloaded & grepped `.tex` — cites Blumensath–Courcelle 2014 in bibliography only. **CLEARED.**
  4. `10.1109/LICS.2019.8785684` (Akshay, Gastin, Jugé, Krishna, *LICS* 2019, *"Timed Systems through the Lens of Logic"* — unrelated).
  5. `10.1016/j.ejc.2017.06.025` (Jaffke, Bodlaender, Heggernes, Telle, *EJC* 2017, *"Definability equals recognizability for k-outerplanar graphs and l-chordal partial k-trees"* — unrelated).
  6. **`arXiv:1707.00359`** (Ganian, Hliněný, Nešetřil, Obdržálek, Ossona de Mendez, Ramadurai, *LMCS* `15(1:7)2019`, *"Shrub-depth: Capturing Height of Dense Graphs"*): downloaded & read `shrub2-logical-lmcs.tex:1130–1180` — cites `bc14` Theorem 5.31 on bounded shrub-depth not being `MSO_1`-orderable; does not touch VR-equational cographs with `SEP`. **CLEARED.**
  7. **`arXiv:1609.09675`** (Courcelle, *LMCS* `13(3:7)2017`, *"Algebraic and logical descriptions of generalized trees"*): downloaded & grepped `.tex` — cites `BluCou` only once in passing (line 530). **CLEARED.**
  8. **`arXiv:1606.06557`** (Elberfeld, Frickenschmidt, Grohe, *LICS* 2016, *"Order Invariance on Decomposable Structures"*): downloaded & read `main.tex:1980–2020` — quotes Fact (`K_{l,l}`-minor-free + bounded separability → `GSO`/`MSO`-orderable) and focuses on bounded treewidth / `K_{3,l}`-minor-free, not cographs. **CLEARED.**
  9–10. Two 2015 preprints (`CorpusId:118114817`, `123263069`, *"Recognizability Equals Definability for k-Outerplanar Graphs"* — earlier versions of #5, unrelated).
- **Same-author follow-up (`arXiv API` & `HAL`):**
  - **`arXiv:2203.16900v1`** (Blumensath–Courcelle / Dreier–Mählmann–Pilipczuk–Toruńczyk? *EJC* 2022 `10.1016/j.ejc.2022.103660`, `hal-05495110v1`, *"Transducing paths in graph classes with unbounded shrubdepth"*): downloaded & grepped `.tex` — discusses Blumensath–Courcelle 2010 transduction hierarchy (`Open Problem 9.3`) & cograph/bi-cograph decompositions; **0 hits** for `orderable|VR-equational|1310.8148|SEP`. **CLEARED.**
  - `10.48550/arXiv.1004.4777v4`, `0910.3085v2`: pre-2014 papers.
- **`OCv2` 1st-hop & 2nd-hop:**
  - `10.2168/lmcs-10(1:2)2014`: **4/4** (subset of `S2` 10/10).
  - 2nd-hop across all 4 hop-1 DOIs: **7** unique DOIs/arXiv (`10.1007/978-3-030-48006-6_6` Courcelle 2020 betweenness in O-trees, `10.1007/978-3-030-81685-8_30` pushdown timed automata, `10.1109/lics.2017.8005115` bounded expansion successor-invariant FO, `10.1145/3360011` model-checking on ordered structures, `10.1145/3373718.3394767` / `lmcs-17(3:20)2021` bounded degree successor-invariant FO, `arxiv:2511.02386` MSO logic of permutations — abstract checked). **0 hits** on VR-equational cographs with `SEP`.

---

## 3. Local Dedup & Registry Checks
- **`tools/novelty_grep.py`:** `61` truncated lines across `36/536` files (unrelated: `bonsma-1402.1587`, proper thinness of cographs, `mathesis-papers/10.5281-zenodo.24637992` cograph distance gap, `cslib` lexicographic order, `oa-recheck` pre-2014 Blumensath/Courcelle). **0 collisions.**
- **`tools/isitsolved_watch.py query`:** `1310.8148`: `{}`; `Blumensath`: `{}`; `cograph orderable`: `{}`; `Courcelle`: `open: 2` (`IIS-O-5281` cardinality predicates, `IIS-O-5204` oriented chromatic number — distinct).
- **`lefttosolve.com/api/problems?q=...`:** `Courcelle`: `1` (`seese-conjecture`); `cograph order`: top 3 of 2,458 unrelated token matches.
- **`hexagonmath.org/api/v1/works?q=...`:** `1310.8148`: `0`; `Courcelle`: `0`.
- **`HAL` (`https://api.archives-ouvertes.fr/search/`):**
  - `"Blumensath" "Courcelle"`: `5` (`hal-00334149` 2006, `hal-00649990v1` 2014 preprint of target, `hal-00287223` 2010, `tel-04504198` 2004, `hal-05495110v1` 2022 = `2203.16900`).
  - `"Courcelle" "orderable"`: `0`; `"VR-equational" "order"`: `0`; `"cographs" "orderable"`: `1` (unrelated matching reconfiguration `LIPIcs.MFCS.2019.80`).
- **`Zenodo`:** `1310.8148`: `0`; `"Blumensath" "Courcelle"`: 51 hits (top 5 unrelated, incl. `ZN 6995454` MSO graph minor obstruction sets).
- **`Figshare`:** `1310.8148`: 5 unrelated; `Blumensath Courcelle`: `0`.
- **`DataCite`:** `1310.8148`: `TimeoutError` (residual); `"VR-equational"`: `0` hits.
- **`GitHub` (`repositories` + `issues`):** `1310.8148` repos/issues: `0`/`0`; `MSO orderable cograph` repos: `0`.
- **`arXiv API`:** `all:Blumensath+AND+all:Courcelle` (4 hits, all checked above), `all:VR-equational+AND+all:orderable` (4 unrelated VR hits), `all:cograph+AND+all:MSO+AND+all:order` (5 hits, only `2203.16900` relevant & cleared), `all:Courcelle+AND+all:orderable` (15 recent hits, all unrelated).
- **`search_web`:** 6 queries covering `1310.8148`, `LMCS-10(1:2)2014`, `labri.fr` Courcelle pages, `Courcelle 1996 Cor. 6.12`, `LMCS-13(3:7)2017`, `Betweenness in order-theoretic trees`, `Elberfeld–Frickenschmidt–Grohe`, `Akshay et al.`, `Dissaux–Nisse`. No prior resolution found.

---

## 4. Disclosed Residuals (for Gate 3)
- **Rate-limited / unavailable APIs:** `OpenAlex` skipped (429 holdoff until `~2026-12-24T04:40Z`), `DataCite` `1310.8148` `TimeoutError` (`"VR-equational"` returned `0`), `DBLP` Anubis PoW.
- **Paywalled / unread full texts:**
  - `Courcelle (1996)` *TCS* `160:87–143` (`Cor. 6.12`, cited in `Order-final.tex:2626` for `Thm: cographs (3)⇒(1)` — verify exact hypothesis for `MSO_1`-orderability of bounded-outdegree cotrees if desired at G3/audit).
  - `10.1016/j.tcs.2026.115759` (Dissaux–Nisse 2026), `10.1016/j.ejc.2017.06.025` (Jaffke et al. 2017), `10.1109/LICS.2019.8785684` (Akshay et al. 2019), `10.1007/978-3-030-48006-6_6` (Courcelle 2020), and `2511.02386` (title/abstract only).
- **Note:** `watch-4` is excluded from Gate 3 on this target.
