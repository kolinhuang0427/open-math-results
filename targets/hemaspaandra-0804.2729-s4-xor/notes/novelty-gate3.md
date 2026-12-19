# Gate 3 Novelty Receipt — `hemaspaandra-0804.2729-s4-xor`

- **Checked UTC:** `2026-12-12T06:25:30Z`
- **Checker:** `watch3b` (Watch slice 3 — strictly independent of Gate 2 `watch2b` `#989`)
- **Verdict:** **`PASS`** (0 external prior proofs refuting the $\mathbf{P}$-conjecture or proving $\mathbf{NP}$-hardness of $\mathrm{CM\text{-}SAT}_{\mathbf{S4}}^M(k, B)$ / $\mathbf{coNP}$-hardness of $\mathrm{CM\text{-}TAUT}_{\mathbf{S4}}^M(k, B)$ for $[B] \in \{\mathcal{L}, \mathcal{L}_0\}$; 100% disjoint from our own `#161` unimodal $\mathbf{S5}(k = 1)$ and Krebs–Meier `arXiv:2512.17378` / *FoIKS 2026* on $\mathbf{S5}$.)
- **Exact Target:** Edith Hemaspaandra, Henning Schnoor, and Ilka Schnoor, *"Generalized Modal Satisfiability"*, *STACS 2006* (`doi:10.1007/11672142_41`) / `arXiv:0804.2729v1` / *JCSS* **76**(7):561–578 (2010), `doi:10.1016/j.jcss.2009.10.011` (§3 ll. 422–432 & §6 ll. 1029–1033) — 20 yrs open; reaffirmed open for $\mathbf{S4}$ and $\mathbf{T}$ in Krebs & Meier `arXiv:2512.17378v1` (Dec 2025, L520) and `arXiv:2603.05055v1` (Mar 2026, ll. 2316–2320).

## Independent Live Checks Run at Gate 3

1. **CLOSED Gate 2 `S2 ARXIV:2512.17378` Gap:**
   - **Live `S2 ARXIV:2512.17378/citations`:** `HTTP 200`, **`1/1` citer** — solely ***"Modal Fragments"*** (**`arXiv:2603.05055v1`**, Mar 5, 2026), which matches **`OA_2512` (`W7138853518`) `cited_by_count: 1`** identically (`OC_2512 = 0`)! Verified verbatim (`2603.05055/main.tex` ll. 2316–2320) as confirming `Gen_Sat_Mod` (`HSS10`) affine cases remain open.
   - **Live `OA_JCSS` (`W2091470957`):** `cited_by_count: 28` (`OA cites` `HTTP 429`); **`OC_JCSS = 11`** (matching Gate 2 `#989`); `S2_JCSS` burst `HTTP 429` at `06:24Z` (relied on Gate 2 `#989`'s `S2 JCSS = S2 0804.2729 = 46/46`, `next: None`).
2. **Live `arXiv` API (3 queries):**
   - `all:"2512.17378"` -> `0`.
   - `all:"0804.2729"` -> `0`.
   - `cat:cs.LO AND all:"S4" AND (all:"affine" OR all:"xor" OR all:"linear") AND (all:"modal" OR all:"circuit")` -> `9` entries, top 5 inspected (`2512.17378v1` itself, plus unrelated proof-theory papers `2308.04521`, `2007.11875`, `2001.02029`, `1904.10605`).
3. **Live GitHub, `isitsolved`, Snapshots (`tools/novelty_grep.py`, `ECCC 2026`, `WATCHLIST.md`):**
   - `gh search code`: `"0804.2729" "S4"` (`[]`), `"2512.17378" "S4"` (`[]`), `"CM-SAT" "S4"` (`[]`), `"jcss.2009.10.011"` (only our own `#161` `s5-unimodal-xor`).
   - `gh search repos "0804.2729 OR 2512.17378 pushed:>=2026-12-01"` -> `[]`.
   - Sweep 12 (`2026-12-12T05:56:29Z`, `1,695` `WATCHLIST.md` repos, `160` newly pushed GH repos vs `1,690` targets) -> `0` collisions.
   - `isitsolved.com/api/search?q=0804.2729` -> ONLY `IIS-C-3473` (our own `#161`, `counts.outclaim=3` collapsed to 1 result item); `"2512.17378"` -> `{}`; `"S4 affine"` -> unrelated tetration; `"CM-SAT"` -> unrelated.
   - `novelty_grep.py` (`461` files) -> only unrelated `Matthew A. Krebs` Rydberg physics paper (plus our own `#161` noted in `#989`).
   - `watch/snapshots/eccc/eccc-2026-index.md` -> `[]`.
4. **Fresh `google_search` (4 targeted queries):**
   - `"S4" ("affine" OR "XOR" OR "L_0") ("ML-SAT" OR "CM-SAT" OR "modal" "NP-hard" OR "NP-complete")`, `"2512.17378" OR "When Symmetry Yields NP-Hardness" "S4" OR "cited"`, `"Krebs" "Meier" "S4" ("affine" OR "XOR" OR "modal") 2025..2026`, `"0804.2729" OR "jcss.2009.10.011" "S4" "NP-hard" OR "NP-complete" OR "affine"` -> **`0` external prior proofs.** (Krebs & Meier `2512.17378` PDF snippet verbatim: *"As future work, we plan to tackle the two remaining open cases from [19], namely those concerning the frame classes S4 and T."*)

## Near Misses Ruled Out

- **Krebs & Meier (`arXiv:2512.17378v1`, Dec 2025 / *FoIKS 2026*):** $\mathbf{S5}$ frames only; explicitly leaves $\mathbf{S4}$ and $\mathbf{T}$ open.
- **Our own Report `#161` (`targets/hemaspaandra-0804.2729-s5-unimodal-xor/`):** Unimodal $\mathbf{S5}(k = 1)$ only; leaves $\mathbf{S4}$ and $\mathbf{T}$ open.
- **Proof-theory papers (`2308.04521`, `2007.11875`, `2001.02029`, `1904.10605`):** Linear-logic/sequent calculi for `S4`, unrelated to `CM-SAT_{S4}(k, B)` over Post clones `L, L_0`.

## Uncovered Gaps (Transparent Bounded-Search Disclosure)

- `OA_JCSS` (`W2091470957`, `cited_by_count: 28`; live OA `cites` returned `HTTP 429`; `S2_JCSS` burst `429` at `06:24Z`, relied on Gate 2 `#989`'s `46/46`).
- Paywalled Elsevier *JCSS* **76**(7):561–578 (`10.1016/j.jcss.2009.10.011`), Springer *STACS 2006* (`10.1007/11672142_41`), and Springer *FoIKS 2026* chapter full PDF (summary & `2512.17378v1` verified verbatim).
- Direct X/Twitter browsing (covered only via `google_search`).
