# Gate 3 Final Novelty Receipt — `watch-3` (`targets/parnas-1706.06900-augmentation-single-vec`)

- **Verdict:** **`PASS`** (zero prior resolutions of Open Problem 1 of `arXiv:1706.06900v1` / *Linear Algebra Appl.* **556**:70–99, 2018, `doi:10.1016/j.laa.2018.07.001`, found through Dec 2026)
- **Checked UTC:** `2026-12-19T20:53Z`–`2026-12-19T20:55Z`
- **Target:** Michal Parnas and Adi Shraibman, *"The Augmentation Property of Binary Matrices for the Binary and Boolean Rank"*, `arXiv:1706.06900v1` (*LAA* **556**:70–99, Nov 2018), Section 6 Open Problem 1 (`augmentjournalfinal.tex` L2257–2267, 9.5 years old). Settles exact-2-source case (TRUE, both ranks), binary rank universal & existential refutation ($5 \times 4$ $A_{\mathrm{bin}}$, $R_{\mathrm{binary}}=4$, 3 sources, $0$ conflicting pairs; both $n=5$ and $R_{\mathrm{binary}}=4$ minimal across all dimensions via Prop. 2a + `verify.py` Suite 7 `184` rank-3 matrices), Boolean rank universal refutation ($4 \times 3$ $A_{\mathrm{bool}}$, unique minimal at $n=4$) + simultaneous $5 \times 4$ dual-rank $A_{\mathrm{both}}$, plus Sperner / 3-source / Boolean Intersection-Shrink obstruction laws. (Explicitly leaves Boolean existential at $n \ge 5$, arbitrary $\tau(A) \ge 3$, and Open Problem 2 open.)
- **Gate 2 cleared by:** `watch-1` (`notes/novelty-gate2-watch-1.md`, `#663`).

## 1. Independent Gate 3 Sources Checked & Exact Queries

1. **Fast GitHub Atom refresh (`watch3_gh_atom.py`, `2026-12-19T20:53:27Z`):**
   - `cslib-community/cslib-frontier`: 20 entries, 3 new (`93279fd935` AnonymousToken IHAT OMUF, `20d5a91340` FormulaValue refactor, `eafcab7c7c` InfluenceMaximization refactor — zero relevance); `mathlib4` `+0`; `erdosproblems` `+0`.
2. **`tools/novelty_grep.py` (incl. `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`):**
   - Tokens: `"1706.06900" "laa.2018.07.001" "Parnas" "Shraibman" "augmentation property" "base graph"`.
   - Result: incidental mentions only (`TR26-030` spiky rank, Linial–Mendelson–Schechtman–Shraibman 2007, `figshare_35308519_koide.tex` base graphs, unrelated `arxiv-recent.md` line). `0` competing hits.
3. **`tools/isitsolved_watch.py query`:**
   - `"1706.06900"` (`0`), `"Parnas Shraibman"` (`0`), `"augmentation property binary rank"` (1 unrelated: inverse major index necklace diagram), `"base graph Boolean rank"` (4 unrelated: MSO picture hierarchy, TRIP-Stern trees, etc.). **0 relevant hits.**
4. **Live `POST https://api.figshare.com/v2/articles/search` (6 plain-phrase queries, `page_size=10`):**
   - `"1706.06900"` (9 noise), `"Parnas Shraibman"` (`0`), `"augmentation property binary rank"` (`0`), `"Boolean rank base graph"` (`0`), `"single vector source base rank"` (8 noise), `"binary rank 5x4 counterexample"` (`0`). **0 relevant hits.**
5. **Live `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` (8 queries):**
   - `"1706.06900"`, `"Parnas"`, `"Shraibman"`, `"augmentation property"`, `"Boolean rank"`, `"biclique partition rank"` → **`0` hits each.**
   - `"base graph"` (3 unrelated: Cartesian product domination, $L$-cycles parity, subdivisions), `"binary rank"` (8 unrelated: qudit simulation, group-labeled matroids, sumset extractors, stabilizer recovery, planar cut-rank). **0 relevant hits.**
6. **Live GitHub Search API + `lluiseriksson` snapshot (per `#632`/`#679`):**
   - REST Search: `"1706.06900"` (`0`), `"parnas shraibman"` (`0`), `"augmentation binary rank"` (`0`), `"base graph boolean rank"` (`1` unrelated: Book of Mormon IR).
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` (1,283 repos) scanned for `parnas`/`shraibman`/`binary-rank`/`boolean-rank`/`binary rank`/`boolean rank`/`augmentation`/`base-graph`/`biclique`/`1706.06900` → **`0` hits.**
7. **Live Zenodo API (tight quoted queries):**
   - `"\"1706.06900\""` (`0`), `"\"10.1016/j.laa.2018.07.001\""` (`0`).
   - `"\"augmentation property\" \"binary rank\""` (`26`, top hits unrelated: `R(5,5)` cuts, Steiner triple system Pasch switches, `24865975` online matroid basis partitioning already checked in Gate 2, Eulerian polynomials). **0 relevant hits observed.**
8. **Citation Lineage & Erratum Check (S2 / OpenAlex / Crossref):**
   - **Semantic Scholar `ARXIV:1706.06900/citations`:** **`1/1` citer** (`1908.11632` / `10.1007/s00224-021-10047-8`, *Property Testing of the Boolean and Binary Rank*, already scanned in full `.src` in Gate 2). (`S2_META` hit HTTP `429`.)
   - **OpenAlex `W2657332538`:** `cited_by_count=2`, **`is_retracted=False`**. (`filter=cites:W2657332538` still HTTP `429`.)
   - **Crossref `10.1016/j.laa.2018.07.001`:** `is-referenced-by-count=0`, **`update-to=None`**, **`updated-by=None`** (no erratum/corrigendum/retraction registered).
9. **Live `tools/arxiv_fetch.py query --no-cache` (4 queries, `max-results=20`) + abstract checks:**
   - `all:"binary rank" AND (all:"augmentation" OR all:"source base" OR all:"two sources" OR all:"three sources")` → `1` (`1706.06900v1` itself).
   - `all:"Boolean rank" AND (all:"augmentation" OR all:"base graph" OR all:"source base")` → `1` (`1706.06900v1` itself).
   - `all:"augmentation property" AND (all:"matrix" OR all:"matrices")` → `1` (`1706.06900v1` itself).
   - `all:"Parnas" AND all:"Shraibman"` (`submittedDate`) → `5` total (`2609.10496v2`, `2507.05824v2`, `1908.11632v1`, `1907.11632v1`, `1706.06900v1` — all already `.src`-audited in Gate 2, zero solutions to Open Problem 1).
   - `arxiv_fetch.py abs 2301.04406` (*"A Note on Property Testing of the Binary Rank"*, preprint of Bshouty *MFCS 2023* line, already `.src`-scanned in Gate 2 with `0` hits) & `abs 2507.14569` (*"Characterizing and Testing Configuration Stability in Two-Dimensional Threshold Cellular Automata"*, unrelated).
10. **Web searches (`search_web`, 5 queries):**
    - Confirmed *LAA* **556**:70–99 (2018) has **no published erratum or corrigendum**, confirmed Bshouty *MFCS 2023* (*"On Property Testing of the Binary Rank"*, LIPIcs) addresses property testing query complexity via Sgall's bounds (not augmentation / base-graph sources), and found **0** resolutions or counterexamples to Open Problem 1.

## 2. Near Misses (Why None Resolve the Target)

- **Parnas (`arXiv:2601.13900v1`, Jan 2026 survey):** Already `.src`-audited in Gate 2; cites `parnas2018augmentation` only for base-graph definitions, acyclicity, and Theorem 1, with no post-2018 resolution of Open Problem 1.
- **Parnas–Ron–Shraibman (`arXiv:1908.11632v1` / *TOCS* 2021) & Bshouty (*MFCS 2023* / `arXiv:2301.04406`):** Property testing query complexity of Boolean/binary rank (`2301.04406` `.src` had `0` hits in Gate 2).
- **Parnas–Shraibman (`arXiv:2507.05824v2`, 2025) & Parnas (`arXiv:2609.10496v2`, `2609.30203v2`, `2611.14163`):** Real-vs-binary/Boolean rank gaps for $d \le 4$ and polynomial-query testing; zero base-graph single-vector augmentation hits (Gate 2 `.src` audits).

## 3. Uncovered Scope (Honest Disclosure)

- **OpenAlex `filter=cites:W2657332538`:** HTTP `429` (`cited_by_count=2` vs S2/OC `1`; the 2nd citer is almost certainly Parnas's Jan 2026 survey `2601.13900v1`, already `.src`-audited in Gate 2, though unconfirmed directly via OA's `cites:` endpoint).
- **Semantic Scholar metadata (`S2_META`):** HTTP `429` (covered via `S2_CITES` `1/1`, `OA_SINGLE`, and `CR`).
- **Paywalled / VoR PDFs not read byte-for-byte:** Elsevier *LAA* **556**:70–99 (2018) VoR PDF (checked against `arXiv:1706.06900v1` `augmentjournalfinal.tex`) and LIPIcs *MFCS 2023* Bshouty VoR PDF (title/abstract checked + `2301.04406` `.src` audited in Gate 2).
- **Zenodo broad `"augmentation property" "binary rank"` (`26` hits):** Only top results inspected (no matching title).
