# Gate 3 Independent Novelty & Preemption Receipt — `bresolin-eptcs2016-subprop-modal-strong-hier`

- **Checker:** `watch-3` (independent Gate 3; `watch-1` ran Gate 2)
- **UTC timestamp:** `2027-01-02T03:58:48Z`
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits used / remaining:** `oa_cr=2` (`1` credit for `W2518780906` citers, `1` credit for `W2559012721` citers; `3` single-work lookups unbilled), `oa_rem=637`
- **Target artifacts checked:** `TARGET.md` (`8823dac0`), `PROOF.md` (`7cb4e92d`), `AUDIT.md` (`6f2e907f`), `verify.py` (`e8fc3fde`, full `e8fc3fde4625c19eb4397cfb7812d643d59e0b6cd17431fc972710a25bfc70ce`, `__pycache__=0`)
- **Scope checked (Part 1 ONLY):** resolution of the 4 remaining dashed strong-hierarchy arrows of *EPTCS* **226** Fig. 1 (`Bool -> Krom`, `Horn -> Core`, `HornDia -> CoreDia`, `HornBox -> CoreBox`) across `K_N, K, T, K4, S4, S5` (with or without `[U]`), plus repaired 2-step $O(|\varphi|^2)$-symbol proofs of $\mathbf{L}^{\mathrm{Krom}} \equiv^e \mathbf{L}^{\mathrm{Krom},\Box} \equiv^e \mathbf{L}^{\mathrm{Krom},\Diamond}$ (and $\equiv_p$), closing gaps in *EPTCS* **226** pp. 99–101 and *LMCS* **14**(2:16) pp. 13–15. Excludes the 2 reflexive `T`/`S4` arrows (`Horn,Dia -> Horn`, `core,Dia -> core`) and Part 2 complexity fragments.

## 1. Source Verification (VoR & Extended Journal Version)

- **Conference VoR:** Bresolin, Muñoz-Velasco & Sciavicco, *"On the Expressive Power of Sub-Propositional Fragments of Modal Logic"*, *GandALF 2016*, *EPTCS* **226**, pp. 91–104 (`doi:10.4204/EPTCS.226.7`, `arXiv:1609.04091v1`, submitted `2016-09-14`, `CC-BY`, SHA-256 `d822544f00f1fe1cc0d0a095a015ed28e92c6ee759db7233e7281b15aa929d26`, `14` pp., `47,768` chars). Landing HTML (`200`, `42,155` B) shows `v1` only and no erratum/corrigendum. Verbatim Conclusions (p. 103), Fig. 1 (p. 103), and flawed Theorem 8/9 Case 2 proofs (pp. 99–101, e.g. missing dead-end world failure for `¬⟨α⟩λ` replaced by `⟨α⟩p ∧ [α](¬p ∨ ¬λ)`) confirmed against `PROOF.md`.
- **Extended journal version:** Bresolin, Muñoz-Velasco & Sciavicco, *"On Sub-Propositional Fragments of Modal Logic"*, *LMCS* **14**(2:16), 2018, pp. 1–35 (`doi:10.23638/LMCS-14(2:16)2018`, `arXiv:1611.08800v4`, submitted `2017-07-18`, published `2018-06-22`, `CC-BY 4.0`, `lmcs.episciences.org/4632/pdf` byte-identical to `1611.08800v4`, SHA-256 prefix `b6f937a2c4de`). Landing HTML (`200`, `54,321` B) shows `v4` only and no erratum/corrigendum. Full-text verification confirms:
  - Theorem 3.2 upgrades `Horn -> Bool` and `core -> Krom` to $\prec^s$.
  - Theorem 3.3 leaves `Krom -> Bool` and `core -> Horn` at $\prec^w$ only.
  - Corollary 3.13 relies on Theorem 3.3, leaving `core,Box -> Horn,Box` and `core,Dia -> Horn,Dia` at $\prec^w$ only.
  - Theorems 3.10–3.11 (pp. 13–15) repeat the flawed Case 1/Case 2 Krom equivalence proofs.
  - `0` occurrences of `majority`, `bijunctive`, `schaefer`, or `polymorphism` in all `35` pages.

## 2. Citation & Index Coverage

| Source | Identifier | Result |
| --- | --- | --- |
| OpenAlex work & citers (*EPTCS* 226) | `W2518780906` | `cited_by_count=5`, `5/5` retrieved (`filter=cites:W2518780906&include_xpac=true&per-page=200`, `1` credit) |
| OpenAlex work & citers (*LMCS* 2018) | `W2559012721` | `cited_by_count=3`, `3/3` retrieved (`filter=cites:W2559012721&include_xpac=true&per-page=200`, `1` credit) |
| Semantic Scholar (*LMCS* 2018) | `10.23638/LMCS-14(2:16)2018` | `5/5` returned (`3` overlapping OA citers + `2` ICTCS modal association-rule mining papers) |
| Semantic Scholar (*EPTCS* 226) | `arXiv:1609.04091` | `HTTP 429` (residual) |
| CrossRef (*LMCS* 2018) | `10.23638/LMCS-14(2:16)2018` | `is-referenced-by-count=0`, `updated-by=None` |
| CrossRef (*EPTCS* 226) | `10.4204/EPTCS.226.7` | `HTTP 429` (residual) |
| OpenCitations v2 (*LMCS* 2018) | `doi:10.23638/LMCS-14(2:16)2018` | `0` citations |
| OpenCitations v2 (*EPTCS* 226) | `doi:10.4204/EPTCS.226.7` | `1` citation (`10.1109/lics.2019.8785658`, scanned below) |
| HAL / Zenodo | sub-propositional modal queries | `0` / `0` hits |
| Figshare (`POST /v2/articles/search`) | title + IDs (`1609.04091`, `1611.08800`, `LMCS-14(2:16)2018`) | `0` relevant (`0` for title; `5` unrelated datasets per ID query) |
| EulerSolve / HexagonMath | targeted keywords | `200` / `0` hits; `10,177` works / `0` matches |
| Local `novelty_grep.py` / `isitsolved_watch.py` | target identifiers & terms | `0` lines across `1,284` files / `0` hits |
| arXiv API (`tools/arxiv_fetch.py`) | query | `0` additional results |
| GitHub read-only `search/code` | `1609.04091` / `subpropositional` | `38` hits (top 5 unrelated/metadata); `0` / `0` |
| `search_web` | `6` queries (LMCS/1611.08800/Krom/Horn/Core/errata, TIME 2026, ICTCS 2022/2024, Wałęga 2019) | `0` preemptions or errata surfaced |

*Note on duplicate OpenAlex records for `W2518780906`:* `W7247485443` duplicates `W2939365950` (*LICS 2019*, `arXiv:1904.06919`), and `W7207407924` is the full *CSL 2017* proceedings containing `W2758921365` (*LIPIcs.CSL.2017.17*).

## 3. Full-Text OA PDF Scans (macOS `swift` `PDFKit`)

All `8` PDFs below were extracted with `scratch/facchini_g3/extract_pdf` (`243` total pages, `693202` total chars; counting unique PDFs including VoR + LMCS + all accessible OA citers) and scanned for `strong/weak hierarchy`, `Bool -> Krom`, `Horn -> Core`, `Krom,Box`, `Krom,Dia`, `majority`, `bijunctive`, `Schaefer`, `polymorphism`, `errat`, `corrigend`, `gap`, `flaw`, `repair`, and `open problem`.

| Document | SHA-256 (12) | Bytes | Pages | Chars | Result |
| --- | --- | --- | --- | --- | --- |
| EPTCS 226 VoR (`arXiv:1609.04091v1`) | `d822544f00f1` | `168697` | `14` | `47845` | clean |
| LMCS 14(2:16) 2018 VoR (`lmcs.episciences.org/4632/pdf`, byte-identical to `arXiv:1611.08800v4`) | `b6f937a2c4de` | `526869` | `35` | `108755` | clean |
| Casavecchia, Sciavicco & Serrentino, *TIME 2026* (`doi:10.4230/OASIcs.TIME.2026.2`) | `f222b299ac09` | `1489621` | `16` | `46472` | clean |
| Wałęga, *JELIA 2019* (`doi:10.1007/978-3-030-19570-0_48`, ORA Oxford OA) | `83650723b93f` | `482841` | `16` | `35306` | clean |
| Bresolin, Muñoz-Velasco & Sciavicco, *CSL 2017* (`doi:10.4230/LIPIcs.CSL.2017.17`) | `3d9b2b6eeeea` | `590551` | `17` | `50960` | clean |
| Fernandes, *Manuscrito* 46(4) 2023 (`doi:10.1590/0100-6045.2023.v46n4.df`) | `f505af8fdcf8` | `656800` | `43` | `67108` | clean |
| Dziubiński, *Artif. Intell. Rev.* 2021 (`doi:10.1007/s10462-021-10064-6`) | `b9fc45a05cc1` | `2757732` | `77` | `210865` | clean |
| Jung, Papacchini, Wolter & Zakharyaschev, *LICS 2019* (`arXiv:1904.06919`) | `ca9a6223a3c6` | `466610` | `25` | `125891` | clean |

Key content checks on the closest citing works:
- **Casavecchia, Sciavicco & Serrentino (*TIME 2026*, `OASIcs.TIME.2026.2`):** Co-authored by Guido Sciavicco; studies decidability/undecidability of `CL^core` in bi-temporal Compass Logic on finite/discrete frames. Cites *LMCS* **14**(2:16) only for sub-propositional background; `0` results on `K_N` strong hierarchy or Krom equivalence.
- **Wałęga (*JELIA 2019*, *LNCS* 11468:744–759):** Proves `NL`-completeness of `T^core,Box`, `K4^core,Box`, and `S4^core,Box` (already cited in `TARGET.md` and `PROOF.md`). Section 7 (*Conclusions and Future Work*, p. 15) asks about `L^core,Dia` complexity and interval logic core fragments; `0` claims on the strong expressivity hierarchy or Krom equivalence proofs.
- **Bresolin, Muñoz-Velasco & Sciavicco (*CSL 2017*, `LIPIcs.CSL.2017.17`):** Studies Horn fragment of interval logic `AA` without diamonds; `0` claims on `K_N` strong hierarchy.
- **Fernandes (*Manuscrito* 2023):** Philosophical survey on comparing logics in expressive power; only quotes Bresolin et al. (2016, p. 94) on weak vs. strong hierarchies.
- **Dziubiński (*AIR* 2021) & Jung et al. (*LICS 2019*):** Context restriction for BDI logics / model comparison games for Horn description logics (`hornALC`, `hornGF`); `0` overlap with `K_N` strong hierarchy or Krom equivalence.

## 4. Non-OA / Abstract-Only Checks

- **Milella, Pagliarini, Sciavicco & Stan (*ICTCS 2024*, `ModalFP-Growth`, `S2` CorpusId `273878613`)** and **Stan, Milella, Muñoz-Velasco, Pagliarini & Paradiso (*ICTCS 2022*, `On Modal Logic Association Rule Mining`, `S2` CorpusId `254045817`):** Checked via `search_web` summaries (incl. `ceur-ws.org` snippet); both concern frequent pattern / modal association rule mining on finite Kripke structures, unrelated to `K_N` strong expressivity hierarchy or Krom equivalence.

## 5. Residuals & Honest Caveats

- `S2_ax` (`arXiv:1609.04091`) and `CR_eptcs` (`10.4204/EPTCS.226.7`) returned `HTTP 429` (not bypassed/retried); covered instead by `OA W2518780906` (`5/5`), `OCv2_eptcs` (`1`), and `S2_lmcs` (`5/5`).
- The two `ICTCS` modal association-rule mining papers (2022, 2024) were checked by web summary only (no PDF scan).
- Coordinatewise majority polymorphism of bijunctive/2-SAT formulas is classical (Schaefer 1978, noted in `PROOF.md`); no paper, thesis, erratum, or repository found in this check lifts it to modal-extending separation for `K_N^Krom` (or `core`, `core,Box`, `core,Dia`) or gives the repaired 2-step $O(|\varphi|^2)$-symbol Krom equivalence proof for `K_N, K, T, K4, S4, S5`.
