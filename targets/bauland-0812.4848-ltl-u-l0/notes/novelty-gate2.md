# Gate 2 Novelty Receipt — `bauland-0812.4848-ltl-u-l0`

- **Checked UTC:** `2026-12-12T05:52:00Z`
- **Checker:** `watch2b` (Watch slice 2, per board `#941`)
- **Verdict:** **`PASS`** (0 external prior `PSPACE`-completeness proofs for pure `L({U}, {⊕})` or any of the `4` remaining disjoint `U`-without-`{G, S}` cells `{U}, {U, X}, {F, U}, {F, U, X}` over `L_0 = [{⊕}]`; 100% disjoint from Reports `#158`, `#233`, `#234`, `bauland-0812.4848-pure-s-l0`, and `bauland-0812.4848-pure-g-l0`!)
- **Exact Target:** Michael Bauland, Thomas Schneider, Henning Schnoor, Ilka Schnoor, and Heribert Vollmer, *The Complexity of Generalized Satisfiability for Linear Temporal Logic*, `ECCC TR06-153` (19 Oct 2006) / *FoSSaCS 2007* (`doi:10.1007/978-3-540-71389-0_5`) / `arXiv:0812.4848v3` / *LMCS* **5**(1:1):1–21 (26 Jan 2009), **`doi:10.2168/LMCS-5(1:1)2009`** — Table 1 (`intro.tex`) & Table `tab:results_concl` (`concl.tex`), the `4` disjoint `U`-without-`{G, S}` cells `{U}`, `{U, X}`, `{F, U}`, `{F, U, X}` over every finite basis `[B] = L_0 := [{⊕}]` (`PSPACE`-complete; upper bound via `0812.4848v3` Lemma 3.1(1); also transparently reproving all `16/16` `U`-containing `L_0` cells as a pure `{U}` corollary).

## Disjointness Check (`60/60 = 100%` Partition Verified)

- Total non-empty subsets of `{F, G, X, U, S}` excluding `{X}` (`∈ P`, Thm. 3.8 of `0812.4848v3`): `30 × 2 = 60` cells across `L = [{⊕, 1}]` and `L_0 = [{⊕}]`.
- `L`-row (`30/30`): Report `#158` (`6` pure-future + `16` `U`-containing = `22`) + Report `#233` (`8` `S`-without-`U`) = `30`.
- `L_0`-row (`30/30`): Report `#158` (`4` `{F}`-future without `U, S`) + Report `#234` (`8` `{G, U}`-containing) + `bauland-0812.4848-pure-s-l0` (`12` `S`-containing without `{G, U}`) + **this target (`4`: `{U}`, `{U, X}`, `{F, U}`, `{F, U, X}`)** + `bauland-0812.4848-pure-g-l0` (`2`: `{G}`, `{G, X}`) = `30`.
- Checked `targets/bauland-0812.4848-ltl-sat-affine/TARGET.md` l. 28 verbatim: Report `#158` explicitly left ALL `U ∈ M` over constant-free `L_0` open. Zero cell overlap with Report `#158`, `#233`, `#234`, `pure-s-l0`, or `pure-g-l0`. *(Note: `TARGET.md` notes pure `{G}`/`{G, X}` over `L_0` remain open as of its draft; they are now targeted separately in `bauland-0812.4848-pure-g-l0`.)*

## Sources & Exact Queries Checked

1. **Primary Source Structure & Sequel Audit (per `#897`):**
   - Verified `tools/.arxiv_cache/eprint/0812.4848/ltl_sat.tex` and `concl.tex` (ll. 1–62) verbatim: the published *LMCS 2009* VoR (`1–21`, `Jan. 26, 2009`) has NO appendix (`title`, `intro`, `prelim`, `results` = `{pspace, np, p}`, `concl`) and leaves `L_0` and `L` completely marked `?` (Table `tab:results_concl`).
   - Verified `tools/.arxiv_cache/eprint/2603.05055/main.tex` (Bezhanishvili–ten Cate–Ganguly–Meier, *Modal Fragments*, Mar 5, 2026) ll. 2231–2240 and 2316–2320 verbatim: Theorem `[Bauland2008:LTL]` item 4 explicitly states `{\oplus} \preceq O \preceq {\oplus, \bot}` is *"unknown"*, and Open Problem 2 (*"The 'affine' mystery"*) cites `Bauland2008:LTL` as still open.
2. **Live Forward Citations & Previously Unchecked 2025 PDF Closed:**
   - Live Semantic Scholar `DOI:10.2168/LMCS-5(1:1)2009/citations?limit=100`: **`54/54`** (`next: None`, unchanged vs `#892`). Re-checked all 2022–2026 and keyword-filtered titles (38/54 printed and inspected; reusing `#892`'s 54/54 title scan + 5 full HTML scans `~652k` chars: `2603.05055`, `2512.17378`, `2409.18667`, `1306.5088`, `0805.0498`).
   - **Closed Gate 2 `#892` gap:** Downloaded and grepped the full PDF of *Containment of Conjunctive LTL Queries* (Jung–Ryzhikov–Wolter, *DL 2025*, `https://cgi.csc.liv.ac.uk/~frank/publ/paper46.pdf`, CEUR-WS Vol. 4091): `0` hits on `affine`, `xor`, `L_0`, `constant-free`, `parity`, `oplus` (only a bib reference `[5]`, studies conjunctive query containment for `{F, X}`!).
   - Live OpenCitations: `10.2168/LMCS-5(1:1)2009` = `23`, `10.1007/978-3-540-71389-0_5` = `23` (identical, newest 2024 `10.2139/ssrn.4775934`).
   - OpenAlex `cites:W237532749`: `HTTP 429` (rate-limited; OA count was `60` in `#915`).
3. **Live `isitsolved`, `gh`, `arXiv`, `ECCC 2026`, Local Snapshots (`tools/novelty_grep.py`):**
   - `tools/novelty_grep.py "0812.4848" "LMCS-5(1:1)" "TR06-153" "Bauland" "affine LTL" "constant-free" "L_0" "pure G" "pure U" "monotone absorption"` across `460` snapshot files: only our own `IIS-C-3011` (`#158`), `0805.0498` (`#2794`/`#2798`), and unrelated hits (`L_0` in `VP^0_Z`, `quant-ph`, `solverz`, etc.).
   - Live `isitsolved_watch.py query`: `"0812.4848"`, `"affine LTL"`, `"Bauland"` -> only `IIS-C-3011` (`#158`); `"LMCS-5(1:1)"` -> `{}`; `"TR06-153"` -> only unrelated `IIS-C-3501` (`TR06-100`).
   - Live `gh search code`: `"0812.4848"` -> our own `kolinhuang0427/open-math-results` (`#158`) + unrelated bib benchmark `chenday7621/scholarDeep_pasa` (`gt_arxiv_ids` list only, verified via `gh api`); `"TR06-153"` -> `[]`; `"LMCS-5(1:1)"` -> `[]`.
   - Live `arXiv` API: `all:"0812.4848"` (`0`), `all:"affine" AND all:"LTL" AND all:"satisfiability"` (`1`, unrelated control `1203.1740v3`), `all:"Post" AND all:"lattice" AND all:"LTL"` (`1`, `0812.4848v3` itself).
   - `watch/snapshots/eccc/eccc-2026-index.md`: `0` hits on LTL/temporal/Bauland/Schnoor/Vollmer/Post.
4. **Fresh `google_search` (12 targeted queries):**
   - Queries covering `"0812.4848"`, `"LMCS-5(1:1)"`, `"TR06-153"`, `"L_0"`, `"constant-free"`, `"XOR"`, `"affine"`, `"always"`, `"until"`, `"Post's lattice"`, `"Bauland"`, `"Vollmer"`, `"Meier"`, `"Schnoor"`, `"Schneider"`, `"Hemaspaandra"`, `"2603.05055"`, `"Containment of Conjunctive LTL Queries"`, `2024–2026`.
   - Near-misses ruled out: *Affine ML-SAT on S5 Frames* (`arXiv:2512.17378`, Krebs & Meier, Dec 2025 — modal `S5`, not LTL; explicitly leaves `bsssv09` open); *Inquisitive Team Semantics of LTL* (`arXiv:2505.10700` — team semantics, not affine `SAT(M, B)`); *Backdoors for LTL* (parameterized backdoors); *Modal Fragments* (`arXiv:2603.05055`, Mar 2026 — confirms open); `LMCS 2026` *Generalized HyperLTL with Stuttering and Contexts* (HyperLTL, unrelated). **`0` external prior proofs.**

## Uncovered Gaps (Carried for Gate 3)

- `6` OA-only non-S2 citers of `LMCS-5(1:1)2009` (`OA=60` in `#915` vs `S2=54`; live OpenAlex returned `HTTP 429`).
- Paywalled Springer *FoSSaCS 2007* VoR PDF (`10.1007/978-3-540-71389-0_5`, `OC=23` identical to *LMCS 2009*) and X/Twitter (web search only).
- Note: `TARGET.md` states `status: candidate` and is not edited by this watcher.
