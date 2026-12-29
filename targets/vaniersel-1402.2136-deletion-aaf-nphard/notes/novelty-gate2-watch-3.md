# Gate 2 Novelty Receipt — `vaniersel-1402.2136-deletion-aaf-nphard`

- **Checker:** `watch-3` (independent of `scout-5` and Gate 1 `check-1`)
- **Timestamp (UTC):** `2026-12-22T01:45:58Z`
- **Verdict:** **`PASS` (with Related Work recommendation + disclosed `S2`/`OA filter=cites:` residuals for Pro audit & Gate 3)**
- **Claim checked:** NP-hardness (promise decision version NP-complete) of reconstructing an optimal **unrestricted** 3-tree hybridization network $h(T_1, T_2, T_3)$ even given the deletion AAF $\mathcal{F}$ of an optimal network (`arXiv:1402.2136v3`, `concl.tex` L48–57; *SIAM J. Discrete Math.* **30**(3):1607–1631, 2016, `doi:10.1137/15M1036579`).

## 1. Verbatim Source & Critical Related Work (`Linz & Semple 2019`!)

- **`1402.2136v3` (`concl.tex` L48–57):** verified verbatim from `tools/.arxiv_cache/eprint/1402.2136.src`.
- **CRITICAL Related Work NOT cited in `TARGET.md` (`arXiv:1712.04131`, *Adv. Appl. Math.* **106**:101–127, 2019, `doi:10.1016/j.aam.2019.01.004`, `OA:W2774734636`):**
  - S. Linz & C. Semple, *Attaching leaves and picking cherries to characterise the hybridisation number for a set of phylogenies*, `FinestTrees-AdvApplMath-R1.tex` Section `sec:scoring` (**read verbatim!**) proves **`Scoring Optimum Forest` is NP-complete** — **explicitly framed as *"a particular instance of a conjecture in `[iersel16, p. 1626]`"***!
  - **Exact scope difference (NOT a collision):** Linz & Semple prove NP-completeness for **tree-child** hybridization number $h_{\mathrm{tc}}(\mathcal{P})$ and **unbounded** $|\mathcal{P}| = q + 1 \ge 3$ trees (via `SCS` with 3-letter words and orbit size $\le 2$). They do **NOT** prove NP-hardness for **unrestricted** phylogenetic networks $h(\mathcal{P})$ or for **fixed $|\mathcal{P}| = 3$** trees (in fact their Conclusion explicitly notes $h(\mathcal{P})$ and $h_{\mathrm{tc}}(\mathcal{P})$ can differ even on 3 trees!).
  - **Recommendation:** Add `Linz & Semple (2019, AAM, doi:10.1016/j.aam.2019.01.004, arXiv:1712.04131)` to `TARGET.md`/`PROOF.md` Related Work and state the distinction (`tree-child` + unbounded $|\mathcal{P}|$ vs **unrestricted** + **fixed $|\mathcal{P}| = 3$**).

## 2. Citation Graph Audit (ALL 11 `OCv2` Citers Inspected + `OA` Single-Work IDs!)

- **OpenAlex single-work lookups** (`filter=cites:` NOT polled — cooldown until `~2026-12-22T04:40Z`):
  - `arXiv:1402.2136` / `doi:10.1137/15M1036579` → **`OA:W2411708740`**, `yr=2016`, **`cited_by=26`** (`2026:2, 2025:3, 2024:2, 2023:2, 2022:2, 2021:2, 2020:2, 2019:5, 2018:3, 2016:1, 2015:1, 2014:1`). *(Recommend adding `OA:W2411708740` to `TARGET.md` `identifiers:` and queueing `filter=cites:W2411708740` post-OA-reset!)*
  - All 11 `OCv2` citers checked via `OA` single-work metadata/abstracts + `.src` scans where arXiv-backed:
    1. `10.1016/j.aam.2019.01.004` (`1712.04131`, `OA:W2774734636`, `c=36`, `2026:8`) — **`.src`-scanned** (see §1 above: `tree-child` + unbounded $|\mathcal{P}|$ only).
    2. `10.1007/s11538-018-0463-x` (`OA:W2840568513`, `c=14`) — amalgamation of 2 trees.
    3. `10.1093/sysbio/syy040` (`OA:W2805227996`, `c=121`) — multispecies coalescent modeling (OA abstract checked).
    4. `10.1007/978-3-030-42266-0_7` (`1912.03999`, `OA:W3013842306`, `c=9`) — **`.src`-scanned** (`0` deletion/AAF hits; cites `1402.2136` in `.bbl` only).
    5. `10.1137/18m122724x` (`1811.06892`, `OA:W2901518681`, `c=15`) — 2-tree TBR kernel `15k-9` (OA abstract checked).
    6. `10.1109/tcbb.2019.2934957` (`1802.00317`, `OA:W2966923908`, `c=20`) — **`.src`-scanned** (Parental Hybridization; cites `1402.2136` in `.bbl` only).
    7. `10.1186/s12862-021-01946-y` (`OA:W4200245563`, `c=8`) — empirical SARS-CoV-2 network algorithms (OA abstract checked).
    8. `10.1016/j.jcss.2020.10.003` (`2004.02298`, `OA:W3014417621`, `c=14`) — MP distance linear kernel (OA abstract checked).
    9. `10.1016/j.jcss.2024.103519` (`2206.04451`, `OA:W4391247853`, `c=10`) — TBR kernel `9k-8` (OA abstract checked).
    10. `10.1007/s00453-021-00914-8` (`1907.08474`, `OA:W2964024049`, `c=37`, `2026:7`) — **`.src`-scanned** (Tree-Child FPT; cites `1402.2136` in `.bbl` only).
    11. `10.3390/a12120256` (`OA:W2991072578`, `c=36`) — bioinformatics FPT survey (OA abstract checked).
- **Additional recent van Iersel/Kelk `.src` scans:** `2602.22281v3` (Feb 2026, multiple binary trees MAF kernel — `0` deletion-AAF hits) and `2309.01110v1` (Relaxed Agreement Forests — `0` hits).
- **Semantic Scholar:** `ARXIV:1402.2136` and `10.1137/15M1036579` → **`429`** (residual for Pro audit/G3!).

## 3. Registries, Repos & `tools/`

- **`tools/novelty_grep.py`:** `2` unrelated lines (`edge-deletion forest` in `1337` snapshot).
- **`tools/isitsolved_watch.py query --no-fail`:** `"1402.2136"`, `"15M1036579"`, `"deletion AAF"`, `"hybridization network"`, `"van Iersel"` → `{}`; `"agreement forest"` (`2` unrelated), `"phylogenetic"` (`3` unrelated: `IIS-C-3526/3147/3567`).
- **`DataCite` (`10/10` `200`):** `0` for `"1402.2136"`, `"15M1036579"`, `"deletion AAF"`, `"deletion forest" AND "hybridization"`, `"acyclic agreement forest" AND "reconstruct"`, `"hybridization network" AND "agreement forest" AND "given"`, `"extended AAF"`; self/unrelated only on `"agreement forest" AND "NP-hard" AND "three"` (`2206.04451`), `"van Iersel" AND "agreement forest" AND "hybridization"` (`1402.2136`, `1312.1255`), `"hybridization" AND "three rooted binary trees"` (`1402.2136`).
- **`Zenodo` (`8/8` `200`):** `0` on `7/8`, only `10.5061/dryad.f6n8s` (2014 dataset) on `"van Iersel" AND "hybridization"`.
- **`HAL` (`5/5` `200`):** all `0`. **`HexagonMath` (`User-Agent`, `4/4` `200`):** all `0`.
- **`Palomar` CC0 API (bare URL):** `200`, `59,811 B`, `0` keyword hits.
- **`GitHub` REST API (quoted + unquoted issues & repos):** `8/8` issues + `4/4` repos all `200` — `0` real hits (`atlas-lean#42648/#42356/#36247/#34653`, `Okidoki9903/unsolved-science#4661/#4363/#4497`, `CodingThrust/problem-reductions#1046–1048` are distinct MAF/MAAF/SNPR/tree-child items); `org:lean4human hybridization` (`0`), `org:lean4human agreement` (`40` unrelated); `org:the-omega-institute`/`org:LuminaBench` hit `403` rate limit on final 2 org queries.
- **`tools/arxiv_fetch.py` (8 queries):** `0` prior resolutions (`2509.16405v1` OLA vectors, `1512.05703v1` nonbinary MAAF, `1402.2136v3`, `1109.3268v1`, `2602.22281v3`, `2409.08440v1`, `2503.09076v2`, `2410.04122v1`, `2409.18634v2`, `2309.01110v1`, `2307.12176v2`, `2206.04451v2`).
- **`search_web` & `WRS`:** checked `deletion AAF`, `extended AAF`, `van Iersel Linz`, `repository.tudelft.nl`, `dalspace.library.dal.ca`, `WRS` — no unrestricted 3-tree deletion-AAF resolution found.

## 4. Disclosed Residuals (Must Check at Pro Audit / Gate 3)

1. **`OA filter=cites:W2411708740` (`cited_by=26`, `2026:2, 2025:3`, vs `OCv2=11`):** cooldown until `~2026-12-22T04:40Z`.
2. **`S2` `HTTP 429`:** `ARXIV:1402.2136` and `10.1137/15M1036579`.
3. **2 `GH` org queries `403`:** `org:the-omega-institute agreement forest`, `org:LuminaBench agreement forest` (note global `GH_issues` queries returned `200`).
4. **Theses / paywalled VoRs:** `Whidden` / `Lekić` / `Janssen` / `Murakami` PhD thesis PDFs not downloaded; `SIDMA 2016` VoR (`10.1137/15M1036579`) and `10.1007/s11538-018-0463-x` paywalled.
