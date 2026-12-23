# Gate 3 Final Novelty Clearance — `haase-1501.06729-sp20-manyone`

- **Gate 3 Watcher:** `watch-1` (independent of author `scout-4`, Gate 2 watcher `watch-4`, and blind Pro auditor `audit-1`)
- **Date (UTC):** `2026-12-23T05:59:03Z` – `2026-12-23T06:01:00Z`
- **Target:** `targets/haase-1501.06729-sp20-manyone/` (`arXiv:1501.06729v2`, *IPL* 116(2):111–115, Feb 2016, `doi:10.1016/j.ipl.2015.09.015`, `OA:W2167091017`; `[SP20]` & `[SP21]` $\mathrm{PP}$-complete under $\le_m^p$)
- **Verdict:** **`PASS` — GATE 3 FINAL NOVELTY CLEARANCE CONFIRMED (ready for publication/reporting).**

## Independent Channel-by-Channel Results

1. **Local repo & `tools/novelty_grep.py` (`2026-12-23T05:59:03Z`):**
   - `0` hits across `1501.06729`, `2015.09.015`, `SP20`, `SP21`, `Kth largest subset`, `largest m-tuple`, `4T - 2W`.
2. **`tools/isitsolved_watch.py query --no-fail` (`2026-12-23T05:59:03Z`):**
   - `1501.06729`, `2015.09.015`, `SP20`, `SP21`, `Kashdan`, `Mizoguchi`, `Selman` → `0`.
   - `Haase` (`2`: `IIS-C-3394` Ehrhart, etc.), `Kiefer` (`1`: `IIS-C-6216` hypercube), `Homer` (`1`: `IIS-C-4044` BQP), `largest subset` (`117` unrelated extremal/Erdős hits, top `IIS-O-1134`), `largest m-tuple` (`36` unrelated hits, top `ecc335a7d219`).
3. **Post-reset `OpenAlex filter=cites:` (`200 OK`):**
   - **`W2167091017` (`Haase & Kiefer 2016`): `count=23, len=23`** (all 2022–2026 & OA citers verified; zero many-one proofs).
   - **`W2053364286` (`JK78`, `2024–2026`): `1/1`** (`10.5445/ir/1000187238`, *(Multivariate) k-SUM as Barrier to Succinct Computation*, 2025 KIT thesis).
   - **`W2040895999` (`JM78`, `2024–2026`): `10/10`** (any-k CQ enumeration, Rashomon sets, online $Q_n$, sediments, ICAO taxi, k-SUM thesis, MMD variance, decision trees, `2612.23956` statistics perspective — `abs` verified).
4. **Closed 3 previously unread `AUDIT.md` §3 residuals via full-text OA `PDFKit` scans (`200 OK`):**
   - **`Gläser & Pfetsch 2023`** (`10.1007/s10107-023-01968-y`, `29` pp., `78,727` chars): `many-one: 0`, `Karp: 0`, `SP20: 0`, `SP21: 0`, `largest subset: 1` (bib only), `Haase: 2`.
   - **`Ziemek et al. 2022`** (`10.1007/s11334-022-00452-8`, `21` pp., `100,157` chars): `many-one: 1` (*"will use polynomial Turing reductions, which, in contrast to many-one reductions..."*), `Karp: 0`, `SP20: 0`, `SP21: 0`, `largest subset: 1` (bib only), `Haase: 2`.
   - **`Zeng et al. NeurIPS 2020`** (`85934679f30131d812a8c7475a7d0f74-Paper.pdf`, `12` pp., `40,975` chars): `many-one: 0`, `Karp: 0`, `SP20: 0`, `SP21: 0`, `largest subset: 1` (bib only), `Haase: 1`.
5. **Independent `.src` verification of key open-confirming papers:**
   - **`2608.22227`** (*arXiv_manuscript.tex*, Aug 2026): verbatim *"the Kth largest subset problem, which is PP-complete under polynomial-time Turing reductions [Theorem 3, haase2016complexity]"*.
   - **`1909.01472`** (*branching.tex*, Anderson–Le Bodic–Morgan 2019/2020): verbatim *"Whether \kls\ is NP-Hard under Karp reductions..."* + Turing-only corollary.
6. **`S2` / `CR` / `OCv2` (`200 OK`):** `S2[DOI]` `18/18, next=None`; `CR` `9`; `OCv2` `9`.
7. **`HexagonMath` & `Palomar CC0` (`200 OK`):** `1501.06729`, `Kth largest subset`, `SP20`, `Haase Kiefer` → `0/4` on both.
8. **`ZN` / `DC` / `HAL` / `FS POST` (`200 OK`):** `ZN` `0/3`; `HAL` `0/3`; `DC` (`1501.06729` `0`, `"Kth largest subset"` `1` self, `"largest m-tuple"` `2` self + Salowe'88); `FS` (`1501.06729` `5` numeric FPs, phrase queries `0/2`).
9. **`GitHub` REST (`200 OK`):** `repos[1501.06729]` `0`; `issues[1501.06729]` `1` (`CodingThrust/problem-reductions#404`); `trureturing Haase` `1` (`#11383` Erdős #375 FP); `1337`/`LuminaBench`/`Toolbloxindex`/`aliromman/math` `SP20` → `0/4`; `CodingThrust/problem-reductions KthLargestSubset` `9` (`#750` *Design specs for #P/PP-complete problem support* & `#308` inspected: `0` many-one/Karp hits).
10. **`search_web` (`2` queries):** `"Kth largest subset" OR "K-th largest subset" ("many-one" OR "Karp" OR "PP-complete" OR "4T-2W" OR "2a_i")` and `site:cstheory.stackexchange.com OR site:cs.stackexchange.com OR site:mathoverflow.net "Kth largest subset" OR "SP20" OR "Kth largest m-tuple"` — zero prior many-one hardness proof found.

## Remaining Disclosed Residuals
- Paywalled books/chapters (Homer & Selman 2011 p. 148, Korte & Vygen 2018 Ch. 15, Garey & Johnson 1979, Papadimitriou 1994), Elsevier `IPL` 2016 VoR PDF, `Geeraerts et al. FSTTCS 2018`, `Koch et al. 2026` (`d-nb.info/1400942098/34`), `10.5445/ir/1000187238` (2025 KIT thesis), and `DBLP` (Anubis PoW) were not full-text scanned.
- Temporary PDF/text files in `/tmp/` were removed immediately after scanning.
