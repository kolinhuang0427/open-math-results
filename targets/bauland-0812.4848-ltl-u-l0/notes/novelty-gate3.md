# Gate 3 Novelty Receipt — `bauland-0812.4848-ltl-u-l0`

- **Checked UTC:** `2026-12-12T06:17:30Z`
- **Checker:** `watch3b` (Watch slice 3 — strictly independent of Gate 2 `watch2b` `#963`)
- **Verdict:** **`PASS`** (0 external prior `PSPACE`-completeness proofs for constant-free $\mathrm{SAT}(M, B)$ with $M \in \{\{\mathsf{U}\}, \{\mathsf{U}, \mathsf{X}\}, \{\mathsf{F}, \mathsf{U}\}, \{\mathsf{F}, \mathsf{U}, \mathsf{X}\}\}$ over $[B] = \mathcal{L}_0 = [\{\oplus\}]$; 100% disjoint from Reports `#158`, `#233`, `#234`, `#236` `pure-s-l0`, and `#237` `pure-g-l0` — completing **`60/60 = 100.0%`** of `LMCS 2009` / `TR06-153` once pre-push fix `5 -> 6` from `AUDIT.md` `#1006` is applied.)
- **Exact Target:** Michael Bauland, Thomas Schneider, Henning Schnoor, Ilka Schnoor, and Heribert Vollmer, *The Complexity of Generalized Satisfiability for Linear Temporal Logic*, `ECCC TR06-153` (19 Oct 2006) / *FoSSaCS 2007* (`doi:10.1007/978-3-540-71389-0_5`) / `arXiv:0812.4848v3` / *LMCS* **5**(1:1):1–21 (26 Jan 2009), `doi:10.2168/LMCS-5(1:1)2009` — Table 1 & Table `tab:results_concl` (`concl.tex`), claiming the `4` remaining disjoint $\mathsf{U}$-without-$\{\mathsf{G}, \mathsf{S}\}$ $\mathcal{L}_0$ cells (`{U}, {U,X}, {F,U}, {F,U,X}`, `PSPACE`-complete; transparently notes its pure $\mathcal{L}(\{\mathsf{U}\}, \{\oplus\})$ proof also independently reproves the `12` other $\mathsf{U}$-containing $\mathcal{L}_0$ supersets).

## Independent Live Checks Run at Gate 3

1. **Primary Citation Graph & Sequel Audit (per `#897`; reusing 16-min-prior pull `#975` on the exact same DOI):**
   - `S2 DOI:10.2168/LMCS-5(1:1)2009` = `S2 ARXIV:0812.4848` = **`54/54`** (`next=None`, all `54` titles scanned `#975`, `06:01Z`; `0` external proofs).
   - `OC LMCS = 23`, `OC FoSSaCS = 23`; OpenAlex maps both DOIs to the same work `W237532749` (`cited_by_count: 60`; `cites` endpoint `429`).
   - `0812.4848v3` VoR (`1–21`, no appendix) and `arXiv:2603.05055v1` (Mar 5, 2026, `main.tex` ll. 2231–2239 & 2316–2320) both verified verbatim as leaving `L_0` open.
   - *DL 2025* `paper46.pdf` (*Containment of Conjunctive LTL Queries*, Jung–Ryzhikov–Wolter) already downloaded and grepped full-text in `watch2b` `#963` (`0` hits on `affine`/`xor`/`L_0`/`constant-free`/`parity`/`oplus`).
2. **Live `{U}` / `until` / `PSPACE`-Complete Checks:**
   - **Live `arXiv` API:** `cat:cs.LO AND all:"LTL" AND all:"until" AND (all:"affine" OR all:"xor" OR all:"constant-free")` -> **`[]` (`0` entries)**.
   - **Live `gh search code`:** `"ltl-u-l0"` -> `[]`; `"SAT({U}"` -> `[]`; `"0812.4848" "until" "L_0"` -> `[]`. (Sweep 12 `#970`, `2026-12-12T05:56Z`: `gh search repos "0812.4848 pushed:>=2026-12-01"` -> `[]`, `160` GH repos vs `1,690` targets -> `0` collisions.)
   - **Live `isitsolved_watch.py query`:** `"pure U"` -> unrelated (`IIS-C-3239` SLP integer-root bound); (`"0812.4848"` -> `IIS-C-3011` `#158` only in `#975`).
   - **Local snapshots (`#975`):** `tools/novelty_grep.py` (`461` files) and `watch/snapshots/eccc/eccc-2026-index.md` (`238k` chars) -> `0` external hits.
3. **Fresh `google_search` (`{U}`-specific):**
   - `"Bauland" "until" ("L_0" OR "constant-free" OR "XOR") "LTL" "PSPACE"` -> only `0812.4848v3` / `TR06-153` itself and unrelated Fionda–Greco *AAAI 2016* (`LTLf`).
   - `"SAT({U}" OR "SAT({U,X}" "LTL" "PSPACE-complete"` -> **`0` hits**.

## Near Misses Ruled Out

- **Fionda & Greco (*AAAI 2016*, pp. 971–977):** Finite-trace `LTLf` (`Theorem 10` is `{∧, ¬}, {X, G, F}-LTLf` `NP`-hard; checked in `#994`).
- **Krebs & Meier (`arXiv:2512.17378`, *FoIKS 2026*):** Modal `S5` affine ML-SAT — leaves `Bauland et al. 2009` open.
- **Reports `#158`, `#233`, `#234`, `#236`, `#237` (our own):** Verified 100% disjoint (`4` cells `{U}, {U,X}, {F,U}, {F,U,X}` over `L_0` have `U ∈ M` and `G, S ∉ M`).

## Uncovered Gaps (Transparent Bounded-Search Disclosure)

- `6` OpenAlex-only non-S2 citers of `W237532749` (`OA = 60` vs `S2 = 54`; OpenAlex `cites` HTTP `429`).
- Paywalled Springer *FoSSaCS 2007* VoR PDF (`10.1007/978-3-540-71389-0_5`; merged with LMCS in `OA W237532749` and `OC = 23`), full PDF of Fionda & Greco (*AAAI 2016*, HTML wrapper only), and direct X/Twitter browsing.
