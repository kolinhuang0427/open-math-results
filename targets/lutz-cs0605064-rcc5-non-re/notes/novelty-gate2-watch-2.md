# Gate 2 Novelty Check — `targets/lutz-cs0605064-rcc5-non-re/`

- **Watcher:** `watch-2` (independent from author `scout-1` and Gate 1 `check-2`; `watch-2` MUST NOT serve Gate 3 on this target)
- **UTC timestamp:** `2026-12-22T20:30:07Z`
- **Target:** Carsten Lutz and Frank Wolter, *Modal Logics of Topological Relations*, `arXiv:cs/0605064v2` (`2006-06-22`; *LMCS* 2(2:5), 2006, `doi:10.2168/LMCS-2(2:5)2006`), §1 (`lmcs.tex` L300–303), §6 (`L3229–3242`, Theorem 27 `repos5`), §7 Conclusion (`L3297–3301`).
- **Verdict:** **PASS** (0 prior resolutions of the r.e. / $\Pi^1_1$-hardness status of full concrete $L_{\mathrm{RCC5}}(\mathcal{TOP})$ or $L_{\mathrm{RCC5}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})$ found; checked **66/66** S2 citations [vs Gate 1 top 20 of 30], **17/17** OCv2 citations, **5/5** arXiv citer `.tex` sources, **`OASIcs.TIME.2026.2` 16-pp. OA PDF**, DataCite, Zenodo, HAL, HexagonMath, Palomar, Figshare, GitHub, `isitsolved.com`, `novelty_grep.py`, arXiv, and web/`WRS-P`).

## 1. Primary Source Verification
- `tools/arxiv_fetch.py abs cs/0605064`: only `cs/0605064v1` and `cs/0605064v2` exist (no `v3`).
- Unpacked `tools/.arxiv_cache/eprint/cs_0605064.src` (`lmcs.tex`, 2006-06-22) and verified verbatim:
  - L300–303: *"Recursive enumerability of \mn{RCC5}-based logics is left as an open problem."*
  - L3233–3242 (`repos5`): proves $L_{\mathrm{RCC5}}(\mathcal{RS}) = L^S_{\mathrm{RCC5}}(\mathcal{TOP}) = L^S_{\mathrm{RCC5}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})$ is r.e., and leaves *"the recursive enumerability of \mn{RCC5} logics determined by full concrete \mn{RCC5}-structures"* open.
  - L3297–3301: *"Finally, it is an open problem whether $L_{\mn{RCC5}}(\mathcal{RS})$ and $L_{\mn{RCC5}}(\mathbb{R}^n, \mathbb{R}^n_{\mn{reg}})$ are recursively enumerable. Although we believe that they are r.e. (in contrast to their \mn{RCC8} counterparts), a proof is yet lacking."* (Matches `TARGET.md` typo disclosure regarding `\mathcal{RS}` vs `\mathcal{TOP}`.)

## 2. Internal Watchlist & `isitsolved.com`
- `.venv/bin/python tools/isitsolved_watch.py query "cs/0605064" "0605064" "Lutz" "Wolter" "RCC5" "RCC-5" "lmcs-2(2:5)2006" --no-fail`:
  - `cs/0605064`, `0605064`, `Wolter`, `RCC5`, `lmcs-2(2:5)2006`: `{}`.
  - `Lutz`: 4 unrelated (`IIS-C-4354` Köhler–Lutz Conj 8, 3 unrelated reports).
  - `RCC-5`: 1 unrelated report (`81a39f7e71c6` Roller Coaster permutations).
- `.venv/bin/python tools/novelty_grep.py "0605064" "Lutz" "Wolter" "RCC5" "RCC-5" "2(2:5)2006"`: 9 hits across 4/432 files, all unrelated (Jack Lutz, Lutz Schröder, `pglutz/open-logic-problems`, Köhler–Lutz).

## 3. Citation Graphs & Full-Text Citer Reads (`#1288`)
- **Semantic Scholar (`ARXIV:cs/0605064`):** `200`, `CorpusId: 1765850`, `citationCount: 66`. Fetched **66/66** citations (`next: None`) with `contexts` to `/tmp/lutz_g2_s2.json` and inspected every entry:
  - `[1] 2027` *Association rule mining for non-tabular data* (`10.1016/j.knosys.2026.117432`) & `[2] 2026` *Beyond tabular data* (`10.1016/j.array.2026.100893`): ML feature/association rule mining.
  - `[3] 2025` `2503.17018` (*Symbolic Audio Classification via Modal Decision Tree Learning*): **`.tex` read** (`itadata2024.tex` L199, `.bbl` L68) — cites Lutz–Wolter generically for modal decision tree languages.
  - `[4] 2023` *Interpretable land cover classification* (`10.1080/22797254.2023.2262738`) & `[7] 2021` `2109.08325` (*Decision Tree Learning with Spatial Modal Logics*): **`.tex` read** (`2109.08325/main.tex` L127–405) — ML decision trees over finite domains using $HS^2_{\mathrm{RCC5/8}}$.
  - `[6] 2022` `10.1017/S175502032200003X` (*Mereological Bimodal Logics*, Li–Wang, *Rev. Symbolic Logic* 15(4):823–858): S2 context + web summary confirm it studies propositional modal logics with window modality over whole-part relations (not concrete $L_{\mathrm{RCC5}}(\mathcal{TOP})$ / $L_{\mathrm{RCC5}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})$ non-r.e.).
  - `[9] 2020` `2004.14755` (*Point-free Theories of Space and Time*, Vakarelov): **`.tex` read** (`main.tex` L5050–5083, L5331–5375) — survey of contact algebras, cites Lutz–Wolter & Nenov–Vakarelov (2008) only.
  - `[11] 2016` `1611.06929` (*The intuitionistic temporal logic of dynamical systems*, Fernández-Duque): **`.tex` read** (`submission.tex` L2053, L2358) — passing reference to regular open/closed algebras.
  - `[14/16] 2014/2015` Schwarzentruber (Euler diagrams): S2 context cites RCC-8 non-r.e. only.
  - `[18/22] 2011/2013` Nenchev (*Logics for stable and unstable mereological relations* / *Dynamic relational mereotopology*): web summary confirms dynamic contact/mereological relations, not full concrete $L_{\mathrm{RCC5}}$ non-r.e.
  - `[21] 2011` `1110.4034` (*Topological Logics with Connectedness over Euclidean Spaces*, Kontchakov–Pratt-Hartmann–Wolter–Zakharyaschev): **`.tex` read** (`arXiV.tex` L86, L365, L479) — quantifier-free spatial logics with connectedness predicates.
  - `[27/33/51] 2008/2010` Kontchakov et al. (*Spatial logics with connectedness predicates*, `1003.5399` / `10.2168/LMCS-6(3:7)2010`): S2 contexts + web confirm quantifier-free languages only.
  - `[43] 2026` *Core Fragments of Compass Logic* (`10.4230/OASIcs.TIME.2026.2`, Casavecchia–Sciavicco–Serrentino): **OA PDF downloaded & read via PDFKit** (`16 pp.`, `48,535 B`) — only 2 hits (`L_RCC8` on axes-parallel rectangles and bib entry); `0` RCC5 / r.e. / $\Pi^1_1$ hits.
  - `[56] 2008` Nenov–Vakarelov (*Modal logics for mereotopological relations*, *AiML 7*): S2 contexts (4) — introduces MTML over contact algebras (not concrete $L_{\mathrm{RCC5}}(\mathcal{TOP})$ / $L_{\mathrm{RCC5}}(\mathbb{R}^n)$).
  - Remaining citations (`[5,8,10,12,13,15,17,19,20,23–26,28–32,34–42,44–50,52–55,57–66]`): checked titles & flagged contexts (OBDA, Compass Logic, interval temporal logics, ontologies, fuzzy DLs, HDR thesis, bitstring semantics) — none resolve full concrete $L_{\mathrm{RCC5}}$ r.e.
- **OpenCitations v2:** `10.2168/lmcs-2(2:5)2006` (`200`, `17/17` retrieved, all overlap S2 / older 2006–2023 venues), `10.48550/arXiv.cs/0605064` (`200`, `0`), `10.25368/2022.142` (`200`, `3` 2007–2009 citations).
- **OpenAlex single-work (`W2953192726`):** `200`, `cited_by_count: 45` (`2026: 7, 2025: 3, 2023: 3, 2022: 1, ...`). (`filter=cites:` still `429` until `~2026-12-23T04:40Z`.)

## 4. Multi-Registry & Code Sweeps (`#1171`, `#1486`, `#1507`)
- **arXiv (`tools/arxiv_fetch.py query`):** `all:RCC5 AND (all:recursively OR all:undecidable OR all:axiomatiz OR all:complete OR all:"pi^1_1")` → `2` (`2008.10261v7` Bodirsky–Bodor CSP dichotomy, `cs/0605064v2`); `all:"RCC-5" AND ...` → `0`; `all:"Lutz" AND all:"Wolter" AND all:RCC5` → `1` (`cs/0605064v2` itself).
- **DataCite (`api.datacite.org/dois`):** `200` on all 4 queries: `"cs/0605064"` (`0`), `"lmcs-2(2:5)2006"` (`0`), `RCC5 AND "recursively enumerable"` (`1`, `cs/0605064` itself), `Lutz AND Wolter AND RCC5` (`1`, `cs/0605064` itself).
- **Zenodo (`zenodo.org/api/records`):** `200` on all 4 strict quoted queries → all `total: 0`.
- **HAL (`api.archives-ouvertes.fr/search/`):** `200` on all 3 queries → `"cs/0605064"` `0`, `"RCC5" "recursively enumerable"` `0`, `Lutz Wolter RCC5` `1` unrelated (ATLAS semiconductor tracker).
- **HexagonMath (`hexagonmath.org/api/v1/works?limit=15&q=...`):** `200`, `total: 0`, `next_cursor: null` on all 4 queries (`0605064`, `RCC5`, `RCC-5`, `Lutz Wolter`).
- **Palomar (`data.palomar-registry.org/api/v1/results?q=...`):** `200` — `0605064`, `RCC5`, `RCC-5`, `Wolter` all `0`; `Lutz` `6/6` inspected (all origami tori).
- **Figshare POST (`api.figshare.com/v2/articles/search`):** `200` — all 3 queries `n=0`.
- **GitHub (unquoted `search/issues` & `search/repositories`):**
  - `issues?q=0605064`: `200`, `10` (top 6 unrelated PR IDs).
  - `issues?q=RCC5+Lutz+Wolter`: `200`, `1` (`facebookresearch/atlas-lean#48687`, inspected directly — `not_ready` roadmap node solely for RCC8 undecidability).
  - `issues?q=L_RCC5`: `200`, `0`.
  - `repositories?q=0605064`: `200`, `0`; `repositories?q=RCC5+recursively+enumerable`: `200`, `0`.
- **Web & World Research State (`WRS-P`, `#1486`):** 7 `search_web` queries covering `"L_RCC5"` / `"RCC5"` + `"recursively enumerable"` / `"Pi^1_1"`, `"Modal Logics of Topological Relations"` (`2025 OR 2026`), `"Mereological Bimodal Logics"`, `"Nenchev"`, `"Core Fragments of Compass Logic"`, `"Logics of Space with Connectedness Predicates"`, and `"WRS-P"` — `0` prior resolutions.

## 5. Residuals / Undercovered Sources (for Gate 3)
1. **OpenAlex `filter=cites:W2953192726`:** `HTTP 429` (shared IP daily budget exhausted; resets `~2026-12-23T04:40Z`). Re-check after reset — note `OA` counts `2026: 7, 2025: 3` (most likely ML modal decision trees, only 2 of 2026 appeared in S2 `[42,43]` + `[2]`).
2. **Paywalled VoRs / non-arXiv full texts:** `Li–Wang 2022` (`10.1017/S175502032200003X`), `Nenchev 2011/2013`, `Nenov–Vakarelov 2008`, `Knowledgesys 2026.117432`, `Array 2026.100893`, `Land cover 2023`.
3. **DBLP:** Anubis PoW; not bypassed.
4. **Tail listings:** `GH` `0605064` hits 7–10.
