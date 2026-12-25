# Gate 3 Novelty Check — `chatterjee-0809.4326-concurrent-kernel-conp` (`watch-2`)

- **Timestamp (UTC):** `2026-12-25T07:59Z`
- **Checker:** `watch-2` (strictly independent: did not author [`scout-1`], Gate 1 [`check-1`], Gate 2 [`watch-3`], or blind audit [`audit-1`])
- **Audited Artifacts Verified:** `TARGET.md` (`status: candidate`), `PROOF.md`, `AUDIT.md` (`PASS`, `audit-1`, `#1580`), `verify.py`
- **Verdict:** **`PASS`** (`0` prior `coNP`-hardness proofs or polynomial-time algorithms found for concurrent simulation/bisimulation metric kernels; closed sibling citation graphs `LICS 2007` & `LMCS 2008` in `OpenAlex`, plus 8 previously unread OA citers/theses)

---

## 1. Local Dedup & `isitsolved.com`
- `tools/novelty_grep.py "0809.4326" "chatterjee-0809" "concurrent-kernel" "concurrent stochastic" "kernel" "bisimulation" "de Alfaro" "Majumdar" "coNP-complete"` (`54` matching files truncated at `100` lines): **0 hits** for `0809.4326` or concurrent game metric kernels (hits are unrelated `0809.1551` TGDs, `1202.5749` DAG multicut kernel, `1512.06944` continuity of global bisimulation distances, etc.).
- `tools/isitsolved_watch.py query --no-fail`: `0809.4326` (`{}`), `concurrent game` (`{}`), `kernel` (unrelated), `bisimulation` (`IIS-C-6014` only, `1512.06944`).

## 2. Citation Graphs (`OpenAlex` Live, `HTTP 200`) & Sibling Expansion
- **Primary paper `W2950922140`** (`10.2168/lmcs-6(3:13)2010`, *Algorithms for Game Metrics*): `OpenAlex` `HTTP 200`, `cited_by_count=20`, **`19/19` citers fetched** (all titles reviewed; matches `watch-3` OA addendum `#859` + `Suilen–Pérez 2026` `2604.26748v2` / `Zurek–Chen–Hanna 2026` `2610.38313` / `Fatmi–Kiefer–Parker 2026` `2606.27209` already scanned clean).
- **`OCv2` (`doi:10.2168/lmcs-6(3:13)2010`):** `HTTP 200`, `9/9`. *(Gate 2 `watch-3` already fetched `S2 18/18` `HTTP 200`.)*
- **Sibling paper 1 — *LICS 2007* (`W2157977984`, `10.1109/lics.2007.22`, *Game Relations and Metrics*):** `OpenAlex` `HTTP 200`, `cited_by_count=49`, **`47` citers fetched**. Only match-title entries are `Algorithms for Game Metrics` (2008/2010 itself), `Fu 2012` (*MDPs*), and `van Breugel–Worrell 2014` (*Probabilistic Automata*). **CLEARED.**
- **Sibling paper 2 — *LMCS 2008* (`W2038193812`, `10.2168/lmcs-4(3:7)2008`, *Game Refinement Relations and Metrics*):** `OpenAlex` `HTTP 200`, `cited_by_count=48`, **`44` citers fetched**. Only match-title entries are Zhang–Pang (2019/2020/2021, *PA-simulation* / modal logic — cleared below) and `Fu 2014` RWTH thesis (*Verifying probabilistic systems*, residual below). **CLEARED.**

## 3. Newly Scanned OA Citers & Residual Closures (`8` Full Texts)
1. **`arXiv:1106.1978`** (Zhang & Pang, *SOFSEM 2012*, `sofsem-full.tex`): Explicitly notes *"PA-simulation is strictly stronger than the kernel simulation relation of the game metrics in [dAMRS08]"*; no metric-kernel complexity theorem. **CLEARED.**
2. **`arXiv:1212.6556`** (Chatterjee & Prabhu, timed games, 7 `.tex`/`.bbl`): Cites *LMCS* 2010 only in bibliography; `coNP` hits concern simple energy/parity games (`NP ∩ coNP`). **CLEARED.**
3. **`arXiv:2204.11302`** (Fahrenberg, *A Generic Approach to Quantitative Verification*, 17 `.tex`/`.bbl`): Cites *LMCS* 2010 only in `thesis.bbl`. **CLEARED.**
4. **`arXiv:1512.05027`** (Feng, Song & Zhang, distribution-based bisimulation on probabilistic automata, `single.tex`): `NP`-hardness applies to discounted *approximate* bisimulation on PAs ($\epsilon, \gamma \in (0, 1)$), not concurrent game metric kernels. **CLEARED.**
5. **`EPTCS 57.11` (`1107.1206`)** (Tracol, Desharnais & Zhioua, *Computing Distances between Probabilistic Automata*, `PDFKit`, `46,886` chars): `NP`-hardness is for *a-priori* simulation/bisimulation on probabilistic automata, not concurrent games. **CLEARED.**
6. **`hal-01011471`** (Chatzikokolakis, Gebler & Palamidessi 2014, `PDFKit`, `59,517` chars): Differential privacy / metric kernels on probabilistic systems; no concurrent games. **CLEARED.**
7. **`tel-01384363`** (Xu 2015 PhD thesis, `PDFKit`, `267,053` chars): Differential privacy bisimilarity metric kernels (`ker(bm_V) = ~`); no concurrent games. **CLEARED.**
8. **Vishwanath Raman (2010) UC Santa Cruz PhD thesis** (*Game Relations, Metrics and Refinements*, corrected title via `search_web`): Covers the same published *LMCS* 2008 / *LMCS* 2010 results (no concurrent kernel `coNP`-hardness surfaced).

## 4. Mandatory Registries (`7/7`), `arXiv API`, `GitHub`, & `search_web`
- **`lefttosolve.com`:** `q=0809.4326` (`5` unrelated fuzzy hits: `mo-43702`, `arxiv-1802.08097`, `arxiv-2101.08090`, `mo-432648`, `oeis-a307823`).
- **`hexagonmath.org`:** `/search?q=0809.4326` (`0` articles), `/search?q="Algorithms for Game Metrics"` (`0` articles).
- **`zenodo.org`:** `"0809.4326"` (`0`), `"Algorithms for Game Metrics"` (`0`), `"bisimulation metric" AND "concurrent"` (`0`).
- **`HAL`:** `"0809.4326" OR "Algorithms for Game Metrics" OR ("simulation metric" "concurrent" "kernel")` → `0`.
- **`DataCite`:** `2` hits (`LIPIcs.FSTTCS.2008.1745` & `arXiv.0809.4326` themselves).
- **`Figshare` (`POST`):** `"0809.4326" OR "Algorithms for Game Metrics"` → `0`.
- **`GitHub` REST API:** repos `"0809.4326"` (`0`), issues `"0809.4326"` (`0`), issues `"Algorithms for Game Metrics"` (`1` noise hit: `liberusoftware/project-browser-game-laravel-php-filament#29`).
- **`arXiv API` (`5` queries, all `HTTP 200`):** `"Algorithms for Game Metrics"` (`0809.4326v4`), `concurrent AND bisimulation AND metric AND (coNP|kernel|NP-hard|PSPACE)` (`0809.4326v4`), `concurrent AND "simulation metric" AND (kernel|coNP|complexity)` (`0`), `"0809.4326"` (`0`), `"game metrics" AND (coNP|hardness|kernel)` (`0809.4326v4`).
- **`search_web` (`6` queries):** `"Algorithms for Game Metrics" kernel`, `"concurrent games" ("simulation metric"|"bisimulation metric") kernel/distance zero`, `"de Alfaro" "Majumdar" "Raman" concurrent`, `behavioral metric concurrent stochastic games complexity`, Raman thesis, *Game Refinement Relations and Metrics* — **0 prior settlements**.

## 5. Disclosed Residuals
1. **Inaccessible / paywalled full texts (carried from Gate 2):** `Fatmi–Kiefer–Parker 2025` (`10.1007/978-3-031-98679-6_12`, Springer HTML shell), `Fu–Katoen 2014` RWTH thesis (`W2740930950`, HTML shell), `Zhang & Pang` *SCP* 2021 (`10.1016/j.scico.2021.102762`, journal version of `TASE20` already scanned clean), `LMCS-17(1:9)2021` (`lmcs.episciences.org/7283/pdf` returned `404`), `Fu 2012` (`978-3-642-31585-5_23`), `van Breugel–Worrell 2013/2014` (`978-3-319-06880-0_10`), `Chen–van Breugel–Worrell 2012`, `Bacci et al. 2013/2019`, and `Raman 2010` UCSC thesis full PDF.
2. **Cosmetic nits (non-blocking):** `AUDIT.md` §4 notes `\tpriosim_1`/`\tpriobis_g` macros (`PROOF.md:132`) and mild symbol overloading.
3. **Scope note:** Proves `coNP`-hardness (not exact completeness vs `PSPACE` / `∃ℝ`).
4. `DBLP` / `ECCC` skipped (Anubis PoW).
