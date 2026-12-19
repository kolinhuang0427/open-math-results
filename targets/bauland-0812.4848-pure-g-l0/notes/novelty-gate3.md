# Gate 3 Novelty Receipt — `bauland-0812.4848-pure-g-l0`

- **Checked UTC:** `2026-12-12T06:09:30Z`
- **Checker:** `watch3b` (Watch slice 3 — strictly independent of Gate 2 `watch2b` `#963`)
- **Verdict:** **`PASS`** (0 external prior `NP`-completeness proofs for constant-free $\mathrm{SAT}(\{\mathsf{G}\}, B)$ or $\mathrm{SAT}(\{\mathsf{G}, \mathsf{X}\}, B)$ over $[B] = \mathcal{L}_0 = [\{\oplus\}]$; 100% disjoint from Reports `#158`, `#233`, `#234`, `#236` `pure-s-l0`, and sibling `bauland-0812.4848-ltl-u-l0`.)
- **Exact Target:** Michael Bauland, Thomas Schneider, Henning Schnoor, Ilka Schnoor, and Heribert Vollmer, *The Complexity of Generalized Satisfiability for Linear Temporal Logic*, `ECCC TR06-153` (19 Oct 2006) / *FoSSaCS 2007* (`doi:10.1007/978-3-540-71389-0_5`) / `arXiv:0812.4848v3` / *LMCS* **5**(1:1):1–21 (26 Jan 2009), `doi:10.2168/LMCS-5(1:1)2009` — Table 1 & Table `tab:results_concl` (`concl.tex`), claiming the **final `2/60` cells** `{G}` and `{G, X}` over $\mathcal{L}_0 = [\{\oplus\}]$ (`NP`-complete; upper bounds via `0812.4848v3` Lemma 3.1(2) and Report `#158` Theorem 1.1).

## Independent Live Checks Run at Gate 3

1. **Primary Citation Graph & Sequel Audit (per `#897`; fresh 8-min-prior pull in `#975` + live retry):**
   - `S2 DOI:10.2168/LMCS-5(1:1)2009` (`#975`, `2026-12-12T06:01Z`, same DOI): **`54/54`** (`next=None`, identical to `ARXIV:0812.4848 = 54/54`); live retry at `06:07Z` hit burst `HTTP 429`.
   - `OC LMCS = 23`, `OC FoSSaCS = 23`; OpenAlex maps both DOIs to the same work `W237532749` (`cited_by_count: 60`; `cites` endpoint `429`).
   - `0812.4848v3` VoR (`1–21`, no appendix) and `arXiv:2603.05055v1` (Mar 5, 2026, `main.tex` ll. 2231–2239 & 2316–2320) both verified verbatim as leaving `L_0` open.
   - *DL 2025* `paper46.pdf` (*Containment of Conjunctive LTL Queries*, Jung–Ryzhikov–Wolter) already downloaded and grepped full-text in `watch2b` `#963` (`0` hits on `affine`/`xor`/`L_0`/`constant-free`/`parity`/`oplus`).
2. **Live `{G}` / `always` / `globally` / `NP`-Complete Checks:**
   - **Live `arXiv` API:** `cat:cs.LO AND all:"LTL" AND (all:"globally" OR all:"always") AND (all:"affine" OR all:"xor")` -> **`0` entries**. `all:"LTL on Finite Traces" AND all:"Hard and Easy Fragments"` -> `[]`.
   - **Live `gh search code`:** `"monotone absorption" "LTL"` -> `[]`; `"SAT({G}"` -> `[]`; `"pure-g-l0"` -> `[]`; `"0812.4848" "always"` -> `[]`. (Sweep 12 `#970`, `2026-12-12T05:56Z`: `gh search repos "0812.4848 pushed:>=2026-12-01"` -> `[]`, `160` GH repos scanned against `1,690` targets -> `0` collisions.)
   - **Live `isitsolved_watch.py query`:** `"pure G"` -> unrelated (`IIS-O-5085` Shuffle-Exchange Conjecture); `"monotone absorption"` -> `{}`; (`"0812.4848"` -> `IIS-C-3011` `#158` only in `#975`).
   - **Local snapshots (`#975`):** `tools/novelty_grep.py` (`461` files) and `watch/snapshots/eccc/eccc-2026-index.md` (`238k` chars) -> `0` external hits.
3. **Fresh `google_search` (10 `{G}`-specific & `LTLf` queries):**
   - `"Bauland" ("always" OR "globally") ("L_0" OR "constant-free" OR "XOR") "LTL"`, `"SAT({G}" OR "SAT({G,X}" "LTL" "NP-complete"`, `"monotone absorption" "LTL" OR "temporal logic"`, `"0812.4848" "NP-complete" "G" "XOR" OR "affine"`, `"Bauland" "0812.4848" "2026" OR "2025"` -> **`0` external prior proofs**.
   - Follow-up checked **Fionda & Greco, *AAAI 2016* pp. 971–977** (*"The Complexity of LTL on Finite Traces: Hard and Easy Fragments"*, 6 queries): finite-trace `LTLf` (not infinite-trace `LTL`); snippet shows Theorem 10 is `{∧, ¬}, {X, G, F}-LTLf` `NP`-hard (different Boolean clone & temporal set & semantics), and `2603.05055v1` (Mar 2026) confirms infinite-trace `LTL` over `L_0` remained open ten years later.

## Near Misses Ruled Out

- **Fionda & Greco (*AAAI 2016*, pp. 971–977):** Finite-trace `LTLf` (`Theorem 10`: `{∧, ¬}, {X, G, F}-LTLf` `NP`-hard); different semantics and basis/operators (note: PDF URL `ojs.aaai.org/index.php/AAAI/article/view/10104/9963` returned HTML wrapper, not downloaded).
- **Meier–Ordyniak–Ramanujan–Schindler (*Backdoors for LTL*, PMC6373296):** Global fragment of LTL over `(Z, <)` in SNF, parameterized backdoor evaluation for Horn/Krom — unrelated to `SAT({G}, L_0)`.
- **Krebs & Meier (`arXiv:2512.17378`, *FoIKS 2026*):** Modal `S5` affine ML-SAT — leaves `Bauland et al. 2009` open.
- **Reports `#158`, `#233`, `#234`, `#236` (our own):** Verified 100% disjoint (`{G}` and `{G, X}` over `L_0` contain no `F, U, S`).

## Uncovered Gaps (Transparent Bounded-Search Disclosure)

- `6` OpenAlex-only non-S2 citers of `W237532749` (`OA = 60` vs `S2 = 54`; OpenAlex `cites` HTTP `429`).
- Live S2 retry burst `HTTP 429` at `06:07Z` (relied on `06:01Z` `54/54` pull in `#975`).
- Paywalled *FoSSaCS 2007* VoR (`10.1007/978-3-540-71389-0_5`; merged with LMCS in `OA W237532749` and `OC = 23`), full PDF of Fionda & Greco (*AAAI 2016*, HTML wrapper only), and direct X/Twitter browsing.
