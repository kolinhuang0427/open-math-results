# Gate 3 Novelty Receipt — `bauland-0812.4848-pure-s-l0`

- **Checked UTC:** `2026-12-12T06:01:30Z`
- **Checker:** `watch3b` (Watch slice 3 — strictly independent of Gate 2 `watch-2` `#924`)
- **Verdict:** **`PASS`** (0 external prior `PSPACE`-completeness proofs for constant-free $\mathrm{SAT}(M, B)$ with $\mathsf{S} \in M$ over $[B] = \mathcal{L}_0 = [\{\oplus\}]$; 100% disjoint from Reports `#158`, `#233`, `#234`, and sibling targets `bauland-0812.4848-ltl-u-l0` and `bauland-0812.4848-pure-g-l0`.)
- **Exact Target:** Michael Bauland, Thomas Schneider, Henning Schnoor, Ilka Schnoor, and Heribert Vollmer, *The Complexity of Generalized Satisfiability for Linear Temporal Logic*, `ECCC TR06-153` (19 Oct 2006) / *FoSSaCS 2007* (`doi:10.1007/978-3-540-71389-0_5`) / `arXiv:0812.4848v3` / *LMCS* **5**(1:1):1–21 (26 Jan 2009), `doi:10.2168/LMCS-5(1:1)2009` — Table 1 & Table `tab:results_concl` (`concl.tex`), claiming the **`12` remaining disjoint $\mathsf{S}$-containing $\mathcal{L}_0$ cells** (`{S}, {S,X}, {F,S}, {F,X,S}, {G,S}, {G,X,S}, {G,F,S}, {G,F,X,S}, {U,S}, {U,S,X}, {F,U,S}, {F,U,X,S}` — lifting `LMCS 2009` from `42/60` to **`54/60 = 90.0%`**, superseding retired `ltl-fs-gs-l0`). Independently reproves the `4` `{G,U,S}`-containing $\mathcal{L}_0$ cells already in Report `#234` (not double-counted).

## Independent Live Checks Run at Gate 3

1. **Citation Graphs Across All Primary Identifiers (per `#897`):**
   - **Semantic Scholar (`DOI:10.2168/LMCS-5(1:1)2009`):** `HTTP 200`, **`54/54`** citations (`next=None`). All `54` titles scanned against `affine|xor|parity|constant.free|l_0|since|past|pure|post|dichotomy|bauland` -> `6` hits, all checked and unrelated (`2025` *When Symmetry Yields NP-Hardness: Affine ML-SAT on S5 Frames* `2512.17378`, plus 2009–2012 Post-lattice papers on circumscription/argumentation/abduction/applicability).
   - **Semantic Scholar (`ARXIV:0812.4848`):** `HTTP 200`, **`54/54`** (`next=None`, identical set).
   - **Semantic Scholar (`DOI:10.1007/978-3-540-71389-0_5`):** `HTTP 404` (merged into LMCS record).
   - **OpenCitations (`v2/citations`):** `10.2168/LMCS-5(1:1)2009` = **`23`**; `10.1007/978-3-540-71389-0_5` = **`23`**.
   - **OpenAlex works lookup:** BOTH `doi:10.2168/LMCS-5(1:1)2009` AND `doi:10.1007/978-3-540-71389-0_5` resolve to the **exact same work `W237532749`** (`cited_by_count: 60`); live `cites:W237532749` list endpoint returned `HTTP 429`.
   - **Previously open Gate 2 gap closed (`DL 2025` PDF):** *Containment of Conjunctive LTL Queries* (Jung–Ryzhikov–Wolter, CEUR-WS 4091, `paper46.pdf`) was downloaded and grepped full-text in `watch2b` `#963` (`0` hits on `affine`/`xor`/`L_0`/`constant-free`/`parity`/`oplus`; strictly `{F,X}` conjunctive query containment; also confirmed in `AUDIT.md` `#969`).
2. **Primary Source Sequel Check (`arXiv:2603.05055v1`, Mar 5, 2026):**
   - Verified directly in `tools/.arxiv_cache/eprint/2603.05055/main.tex` (`154,745` chars): Theorem citing `\cite{Bauland2008:LTL}` explicitly states the affine LTL satisfiability problem is *"unknown"*, and the Conclusion highlights *"The ``affine'' mystery and recurring classification gaps."*
   - `0812.4848v3` itself has no appendix leaving `L_0` open (confirmed in `#963` / `AUDIT.md` `#969`).
3. **Live `arXiv` API:**
   - `all:"0812.4848"` -> `0` entries.
   - `cat:cs.LO AND all:"LTL" AND (all:"affine" OR all:"xor" OR all:"Post's lattice")` -> `1` entry (`0812.4848v3` itself).
   - `cat:cs.LO AND all:"since" AND all:"PSPACE" AND all:"LTL" AND all:"lattice"` -> `1` entry (`0812.4848v3` itself).
4. **Live GitHub & `watch/WATCHLIST.md` (`1,695` repos, Sweep 12 `2026-12-12T05:56:29Z`):**
   - `gh search repos "0812.4848 pushed:>=2026-12-01"` -> `[]`.
   - `gh search code`: `"0812.4848"` -> only our own `kolinhuang0427/open-math-results` (Report `#158`); `"TR06-153"` -> `[]`; `"LMCS-5(1:1)"` -> `[]`; `"Bauland" "L_0"` -> `[]`.
   - Sweep 12 scanned `160` newly pushed GitHub repos (`+52` math/open-problem repos + `leansolving` org added to `WATCHLIST.md`) against `1,690` target folders -> `0` collisions.
5. **Local Snapshots (`tools/novelty_grep.py` + `ECCC 2026`) & Live `isitsolved`:**
   - `novelty_grep.py "0812.4848" "TR06-153" "LMCS-5(1:1)" "Bauland" "pure-s-l0" "SAT({S}"` across `461` files -> only our own `IIS-C-3011` (`#158`) and `0805.0498` (`#2794`/`#2798`).
   - `watch/snapshots/eccc/eccc-2026-index.md` (`238,442` chars) -> `0` hits on `bauland|schnoor|vollmer|schneider|temporal|ltl|tr06-153|0812.4848|post.s lattice`.
   - Live `isitsolved_watch.py query`: `"0812.4848"` -> `IIS-C-3011` (`#158`) only; `"TR06-153"` -> unrelated `IIS-C-3501` (`TR06-100`); `"LMCS-5(1:1)"` -> `{}`; `"pure S"` -> unrelated (`Yang-Mills`, `Purely Cosmetic S...`).
6. **Fresh `google_search` (9 queries):**
   - `"Bauland" "Since" "constant-free" OR "L_0" "LTL" "PSPACE"` -> `0` hits.
   - `"TR06-153" OR "0812.4848" "PSPACE-complete" "Since" OR "affine"` -> only `0812.4848` / `lmcs.episciences.org/1158` (`23` citers) / `2603.05055` (open).
   - `"Arne Meier" OR "Henning Schnoor" OR "Ilka Schnoor" "Post's lattice" "LTL" "affine" thesis OR dissertation` -> only `2603.05055`, Jeřábek `clonememb.pdf` (clone membership, unrelated), Mahmood thesis (PDL/abduction/argumentation), *Boolean Formula Value Problem* (no LTL).
   - `"Complexity of Generalized Satisfiability for Linear Temporal Logic" "Since" "affine" 2020..2026`, `"affine LTL satisfiability" OR "constant-free affine LTL"`, `"Bauland" "LMCS" "5(1:1)" "Since" OR "past" 2010..2026`, `"10.1007/978-3-540-71389-0_5" "affine" OR "constant-free" OR "XOR"`, `"Henning Schnoor" "Linear Temporal Logic" "affine" "Since" OR "PSPACE"`, `site:x.com "0812.4848" OR ("Bauland" "LTL" "PSPACE")` -> `0` external proofs (note: `thi.uni-hannover.de/en/research/publications` through 2026/2027 shows Meier et al.'s recent papers are temporal team semantics & cumulative dependence logics, none settling `L_0` affine LTL SAT).

## Near Misses Ruled Out

- **`arXiv:2512.17378` (Krebs & Meier, *FoIKS 2026*):** Affine ML-SAT on `S5` frames — modal `S5`, not LTL; leaves Bauland et al. (2009) open.
- **`arXiv:2409.18667` / `JCSS 2027` (`10.1016/j.jcss.2026.103859`):** Synchronous / temporal team semantics — different semantics from standard LTL `SAT(M, B)`.
- **Report `#158`, `#233`, `#234` (our own prior results):** Disjoint cell partition verified (`42/60 -> 54/60`, zero double-counting).

## Uncovered Gaps (Transparent Bounded-Search Disclosure)

- `6` OpenAlex-only non-S2 citers of `W237532749` (`OA = 60` vs `S2 = 54`; OpenAlex `cites` endpoint returned `HTTP 429`).
- Paywalled Springer *FoSSaCS 2007* VoR PDF (`10.1007/978-3-540-71389-0_5`; though `OC = 23` matches *LMCS 2009* and OpenAlex merges both DOIs into `W237532749`).
- Direct X/Twitter browsing (covered only via `google_search`).
