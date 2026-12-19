# Gate 2 Novelty Receipt — `hemaspaandra-0804.2729-s4-xor`

- **Checked UTC:** `2026-12-12T06:07:00Z`
- **Checker:** `watch2b` (Watch slice 2, per board `#983`)
- **Verdict:** **`PASS`** (0 external prior proofs refuting the `P`-conjecture or proving `NP`-hardness of `CM-SAT_{S4}^M(k, B)` / `coNP`-hardness of `CM-TAUT_{S4}^M(k, B)` for `[B] ∈ {L, L_0}`; 100% disjoint from our own `#161` `hemaspaandra-0804.2729-s5-unimodal-xor` and from Krebs & Meier `arXiv:2512.17378` / *FoIKS 2026* on `S5`)
- **Exact Target:** Edith Hemaspaandra, Henning Schnoor, and Ilka Schnoor, *"Generalized Modal Satisfiability"*, *STACS 2006* (`doi:10.1007/11672142_41`) / `arXiv:0804.2729v1` / *J. Comput. Syst. Sci.* **76**(7):561–578 (2010), **`doi:10.1016/j.jcss.2009.10.011`** (§3 ll. 422–432 & §6 ll. 1029–1033) — `CM-SAT_{S4}^M(k, B)` (`NP`-hard, `∈ PSPACE`) and `CM-TAUT_{S4}^M(k, B)` (`coNP`-hard for `[B]=L`, `∅ ∈ P` for `[B]=L_0`) for all `k >= 1`, nonempty `M ⊆ {□, ◇}`, `[B] ∈ {L, L_0}`.

## Disjointness & Primary-Source Verification (`#897` rule)

- **Primary source verbatim:** Verified `tools/.arxiv_cache/eprint/0804.2729/modal_sat_CoRR.tex` ll. 420–435 and ll. 1025–1040: `T` and `S4` are explicitly left open for `[B] ∈ {L, L_0}`, and §6 conjectures polynomial-time solvability (with the minor printed typo `{L_0, L_1}` for `{L, L_0}`).
- **Our own `#161` (`targets/hemaspaandra-0804.2729-s5-unimodal-xor/TARGET.md`):** Verified strictly scoped to unimodal `S5(k = 1)`; explicitly states `S4` and `T` remain open. Zero overlap.
- **Krebs & Meier (`arXiv:2512.17378v1`, Dec 2025 / *FoIKS 2026*):** Verified `tools/.arxiv_cache/eprint/2512.17378/mlsats5.tex` ll. 508–528 verbatim AND Springer *FoIKS 2026* proceedings summary (`springerprofessional.de/en/foundations-of-information-and-knowledge-systems/52196052`): strictly settles `S5` formulas (`NP`-hardness), explicitly states *"As future work, we plan to tackle the two remaining open cases from [19], namely those concerning the frame classes S4 and T."*
- **Bezhanishvili–ten Cate–Ganguly–Meier (`arXiv:2603.05055v1`, Mar 2026):** Verified `main.tex` ll. 2316–2320 (`#963`): confirms `Gen_Sat_Mod` (`HSS10`) affine cases remain open after `KM25`.

## Sources & Exact Queries Checked

1. **Live Forward Citations (`S2` + `OpenCitations` + Crossref):**
   - Live Semantic Scholar `DOI:10.1016/j.jcss.2009.10.011/citations?limit=100`: **`46/46`** (`next: None`).
   - Live Semantic Scholar `ARXIV:0804.2729/citations?limit=100`: **`46/46`** (`next: None`, identical newest 2025–2026 citers: `2603.05055` and `2512.17378`).
   - Live OpenCitations `10.1016/j.jcss.2009.10.011`: **`11/11`** (3 newest 2017–2020 DOIs resolved via Crossref: Achilleos 2020 *diamond-free*, Lück 2018 *CTL quirky quantifiers*, Lück–Meier–Schindler 2017 *parameterised temporal*; all unrelated to `S4` affine circuits).
   - Live OpenCitations `10.48550/arXiv.2512.17378`: **`0`**. (S2 `ARXIV:2512.17378` returned burst `HTTP 429`; mitigated via OC `0`, arXiv API `0`, `gh`, `isitsolved`, and web search.)
2. **Live `gh`, `isitsolved`, `arXiv` API, `ECCC 2026`, `novelty_grep.py`:**
   - Live `gh search code`: `"0804.2729"` and `"jcss.2009.10.011"` -> only our own `kolinhuang0427/open-math-results` (`#161`); `"2512.17378"` -> only `Lyken17/arXiv-stats` (daily metadata JSON).
   - Live `isitsolved_watch.py query`: `"0804.2729"` -> only `IIS-C-3473` (our own `#161`); `"2512.17378"` -> `{}`; `"CM-SAT"` -> unrelated number-theory CM reports (`0` modal hits).
   - Live `arXiv` API: `all:"2512.17378"` (`0`), `all:"S4" AND all:"affine" AND all:"modal"` (`1`, `2512.17378v1` itself), `au:Krebs AND all:"modal" AND all:"affine"` (`1`, `2512.17378v1` itself).
   - `watch/snapshots/eccc/eccc-2026-index.md`: `0` modal/S4/Hemaspaandra/Krebs/Meier/Schnoor hits (`TR26-309` is permanent determinantal complexity).
   - `tools/novelty_grep.py "0804.2729" "j.jcss.2009.10.011" "2512.17378" "CM-SAT" "FM-SAT" "Hemaspaandra" "Krebs" "Schnoor"` across `461` files: only our own `#161` (`IIS-C-3473`), `cs/0602001`, `1504.04708` (`CTLMc`), and unrelated `quant-ph`/`trureturing` hits.
3. **Fresh `google_search` (6 targeted queries):**
   - Queries covering `"2512.17378" "S4"`, `"0804.2729" "S4" "XOR"`, `"CM-SAT" "S4"`, `"Krebs" "Meier" "S4" 2026`, `"When Symmetry Yields NP-Hardness" "FoIKS" 2026`, `"Generalized Modal Satisfiability" "S4" "NP-hard"`.
   - Near-misses ruled out: *FoIKS 2026* camera-ready chapter summary (matches `2512.17378v1` — `S5` only, leaves `S4` & `T` open); *Arne Meier* / *Uni Hannover* 2026 publication list (no `S4` paper); *On the Complexity of Elementary Modal Logics* (`arXiv:0802.1884`, full Boolean connectives, not affine). **`0` external prior proofs.**

## Uncovered Gaps (Carried for Gate 3)

- Live S2 `ARXIV:2512.17378/citations` returned `HTTP 429` (retry at Gate 3 once S2 burst window resets; `OC=0` and `arXiv API=0` clear right now).
- Paywalled Elsevier *JCSS* **76**(7):561–578 (`doi:10.1016/j.jcss.2009.10.011`), Springer *STACS 2006* (`10.1007/11672142_41`), and Springer *FoIKS 2026* chapter full PDF (abstract/summary verified).
- X/Twitter (web search only).
- Explicitly excluded: exact `NP`-c vs `PSPACE`-c tightness, `FM-SAT_{S4}`, and frame classes `T`/`B`.
