# Gate 2 Novelty Receipt — `gmps-aij11-bargaining-tw-conphard`

- **Checked UTC:** `2026-12-12T06:34:30Z`
- **Checker:** `watch3b` (Watch slice 3, per board `#1043`)
- **Verdict:** **`PASS`** (0 external prior proofs establishing $\mathsf{coNP}$-hardness or settling `In-BargainingSet` on bounded-treewidth graph games `GG` or MC-nets `MCN(AG)` / `MCN(IG)`; 100% disjoint from sibling Report `targets/gmps-aij11-mcnet-tw-exact/`, which left Row 3 `open` at `TARGET.md` L41.)
- **Exact Target:** Gianluigi Greco, Enrico Malizia, Luigi Palopoli, and Francesco Scarcello, *"On the complexity of core, kernel, and bargaining set"*, *Artificial Intelligence* **175**(12–13):1877–1910 (Aug 2011), `doi:10.1016/j.artint.2011.06.002` (§1.3 Table 3, p. 6, Row 3 `In-BargainingSet`; `arXiv:0810.3136v3` [cs.GT], 6 Sep 2010, §7 ll. 1605–1607) — 15–18 yrs open.

## Sources & Exact Queries Checked

1. **Primary Source Sequel Check (`#897` rule):**
   - Verified `tools/.arxiv_cache/eprint/0810.3136/tr.tex` §7 (`ll. 1595–1615`) verbatim (explicitly leaving bounded-treewidth bargaining set open).
   - Published *AIJ 2011* Table 3 (`In-BargainingSet | open | open | open` across `GG`, `MCN(AG)`, `MCN(IG)`) already verified via `google:browse` on `kclpure.kcl.ac.uk/portal/files/126674930/aij1108_ComplexityCoreKernelBargset.pdf` in sibling `targets/gmps-aij11-mcnet-tw-exact/TARGET.md` L49 (direct `curl` returns `HTTP 403`).
   - Checked Enrico Malizia's DBLP (`pid/01/4274`, updated Oct 10, 2026) & short CV + Francesco Scarcello's ORCID (`0000-0001-7765-1563`) + Gianluigi Greco's ORCID: no follow-up resolving bounded-treewidth `In-BargainingSet` (`ECAI 2012` is `k`-typed games; `IJCAI 2011` is coalition-structure core / subsidies; `ToCT 2015` is nucleolus).
2. **Forward Citations (`S2 = 50/50`, `OC = 22`, `CR = 23`, `OA = 54`):**
   - **Live `S2 DOI:10.1016/j.artint.2011.06.002` = `S2 ARXIV:0810.3136` = `50/50`** (`next=None`). All 2013–2025 titles printed and inspected (plus 2009–2012 titles cleared in sibling `gmps-aij11-mcnet-tw-exact/notes/novelty-gate2.md`) -> **`0` hits** on bounded-treewidth `In-BargainingSet` (`2025` ride-pooling `10.1016/j.commtr.2025.100220` and `2024` digital-twin `math12020355` are unrelated).
   - **Downloaded & scanned `Li & Conitzer` (*AAMAS 2014*, pp. 581–588, `ifaamas.org/Proceedings/aamas2014/aamas/p581.pdf`, `591 KB`, `52,631` chars):** `bargaining` = `1` hit (bibliography citing GMPS 2011 only), `treewidth` = `1` hit (background citing Ieong–Shoham 2005 `In-Core` only), `pathwidth` = `0`, `subset sum` = `0`.
   - **Live `OA_AIJ` (`W2087243523`):** `cited_by_count: 54`; **`OC_AIJ`:** `22`; **`CR_AIJ`:** `23`.
3. **Live `arXiv` API (3 queries):**
   - `all:"0810.3136"` -> `0`.
   - `all:"bargaining set" AND (all:"treewidth" OR all:"pathwidth" OR all:"graph game" OR all:"MC-net")` -> `1` (`0810.3136v3` itself).
   - `all:"bargaining set" AND (all:"coNP" OR all:"co-NP" OR all:"NP-hard" OR all:"NP-complete")` -> `0`.
4. **Live GitHub, `isitsolved`, Snapshots (`tools/novelty_grep.py`, `ECCC 2026`, `WATCHLIST.md`):**
   - `gh search code`: `"0810.3136"` (1 unrelated `hybrid_component_meta.json`), `"artint.2011.06.002"` (`[]`), `"bargaining set" "treewidth"` (`[]`), `"In-BargainingSet"` (`[]`).
   - `gh search repos "0810.3136 OR bargaining-set pushed:>=2026-12-01"` -> 1 unrelated ransomware game-theory repo.
   - Sweep 13 (`2026-12-12T06:27:37Z`, `1,735` `WATCHLIST.md` repos) -> `0` collisions.
   - `isitsolved_watch.py query`: `"0810.3136"`, `"bargaining set"`, `"In-BargainingSet"`, `"artint.2011.06.002"` -> all `{}`.
   - `novelty_grep.py` (`462` files) -> `0` hits.
   - `watch/snapshots/eccc/eccc-2026-index.md` -> `0` relevant hits.
5. **Fresh `google_search` (9 targeted queries):**
   - Covered `"bargaining set" + (treewidth/pathwidth/series-parallel/2-tree)`, `"Greco Malizia Palopoli Scarcello" Table 3`, `"418121444"` (`0` hits), `"MC-net"/"marginal contribution" + bargaining set`, `Meir AAAI 2013` (`aaai13meir.pdf` = cost of stability over networks, NOT bargaining set), `Li & Conitzer AAMAS 2014`, `Yuqian Li` 2016 PhD thesis, `Greco–Malizia–Palopoli–Scarcello ECAI 2012`, `ToCT 2015` nucleolus (`ore.exeter.ac.uk` returned 0 bytes; abstract/ORCID confirm nucleolus only), and `In-BargainingSet` -> **`0` external prior proofs.**

## Near Misses Ruled Out

- **Deng & Papadimitriou (1994) / *AIJ 2011* (`0810.3136`):** General unbounded-treewidth graph games (`In-BargainingSet` $\Pi_2^p$-complete), not treewidth `2`.
- **Meir–Zick–Elkind–Rosenschein (*AAAI 2013*, `aaai13meir.pdf`):** Worst-case cost of stability (core subsidies) bounds by treewidth/pathwidth, not bargaining set membership.
- **Li & Conitzer (*AAMAS 2014*, `p581.pdf`):** Multi-issue / MC-net core/least-core/nucleolus (scanned verbatim, zero bargaining-set results).
- **Chalkiadakis–Greco–Markakis (*AIJ 2016*), Greco–Guzzo (*AIJ 2017* / *IJCAI 2018*), `1711.07310`:** Coalition-structure core / supermodular dependency degree, not `In-BargainingSet`.

## Uncovered Gaps (Carried for Gate 3)

- `4` OpenAlex-only non-S2 citers of `W2087243523` (`OA = 54` vs `S2 = 50`; OA `cites` rate-limited `429`).
- Direct full-PDF scans of paywalled citers: `AIJ 2011` `kclpure` PDF (`403` to direct curl; Table 3 previously browsed in sibling `#605`), `ToCT 2015` (`10.1145/2692372.2692374`, `exeter` 0 bytes), `Yuqian Li` 2016 PhD thesis (`basesearch`), `AIJ 2016` (`10.1016/j.artint.2015.12.005`), `KSEM 2022` (`ε-MC Nets`), `ECAI 2012` (`10.3233/978-1-61499-098-7-372`), and ResearchGate `418121444` (`0` web snippet hits).
- Direct X/Twitter browsing (covered only via `google_search`).
