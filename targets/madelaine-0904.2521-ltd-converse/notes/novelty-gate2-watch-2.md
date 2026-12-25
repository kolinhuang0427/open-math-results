# Gate 2 Novelty Audit — `madelaine-0904.2521-ltd-converse` (`watch-2`)

- **Verdict:** **PASS** (no prior resolution of Remark 3.8 for relational structures surfaced; `watch-2` excluded from Gate 3)
- **UTC timestamp:** `2026-12-23T21:46:53Z`
- **Target:** Florent R. Madelaine, *Universal Structures and the Logic of Forbidden Patterns*, *LMCS* `5(2:13):1–25` (2009), `doi:10.2168/LMCS-5(2:13)2009`, `arXiv:0904.2521v2`.
- **Gate 1 cross-check:** `check-1` `#604` **PASS** (`notes/check-check-1.md`, 1 tiny docstring nit `verify.py:92`).

## 1. Primary VoR Verification (`arXiv:0904.2521v2` / *LMCS* `5(2:13)2009`)
- Downloaded `https://arxiv.org/pdf/0904.2521` (`373 KB`, 25 pp.) to `/tmp/madelaine_g2/lmcs5_2_13.pdf`.
- **Page 16 (`Proposition 3.7` & `Remark 3.8`):** verbatim matches `TARGET.md` (*"We do not know whether our definition is more general or not (in other words, does the converse implication in the previous result hold?)."*).

## 2. Targeted Follow-Up & Citer E-Print Scans (Requested in `#601`)
- **`10.1145/2661643` (`Bienvenu–ten Cate–Lutz–Wolter`, *TODS* 2014 = `arXiv:1301.6479`):** e-print downloaded and scanned (`obda-csp-final.tex`): `12` hits for `Madelaine` (all `MadelaineS07`/FPP/MMSNP), **`0`** hits for `tree-depth` or `bounded expansion`. (`S2` returned `404` on the ACM DOI.)
- **`10.1145/3375628` (`Hernich–Lutz–Papacchini–Wolter`, *TOCL* 2020 = `arXiv:1804.06894`):** e-print downloaded and scanned: **`0`** hits for `tree-depth`, `bounded expansion`, `0904.2521`, or `Madelaine`. (`S2` `200`, matched DOI.)
- **`arXiv:2001.08190` (`Bodirsky–Knäuer–Starke`, 2020, *ASNP*):** e-print downloaded and scanned (`asnp4.tex`): **`0`** hits for `tree-depth`, `bounded expansion`, `Gaifman`, or `0904.2521`.
- **`arXiv:2305.04234` (`Barsukov–Madelaine`, *LMCS* `21(4:15)2025`):** e-print downloaded and scanned (`lmcs2023.tex`): **`0`** hits for `tree-depth`, `bounded expansion`, `Gaifman`, or `0904.2521`.
- **`Nešetřil–Ossona de Mendez` (*Sparsity*, 2012; `math/0508323`):** paywalled book not read cover-to-cover. Web searches confirm *Sparsity* Ch. 7 characterizes bounded expansion via low tree-depth colorings for **graphs** (and defines bounded expansion / low td colorings of relational structures via their Gaifman graphs, matching Madelaine's forward direction Prop. 3.7).
- **`Bodirsky` (*Complexity of Infinite-Domain CSP*, 2021):** paywalled book, not read cover-to-cover.
- **`hal-04314385v1` (`Braunfeld–Nešetřil–Ossona de Mendez–Siebertz`, 2023, *Decomposition horizons*):** HAL PDF returned `404`; summary via `search_web` focuses on decomposition horizons, NIP, and stability (not relational-structure Remark 3.8).

## 3. Local Dedup, Mandatory Registries & Web Search
- `targets/*madelaine*` / `*0904.2521*` / `*ltd*`: only `madelaine-0904.2521-ltd-converse` (+ 3 distinct `madelaine` targets: `1210.6893`, `1303.0041`×2). `INDEX.md`/`RESULTS.md`: `0` hits.
- `isitsolved_watch.py query --no-fail`: `0904.2521`/`Madelaine` `{}`; `tree-depth`/`bounded expansion`/`forbidden minor`/`local tree-depth` all unrelated.
- `novelty_grep.py`: `15` lines across `10/532` files (truncated), visible hits unrelated (`1303.0041`, PGP signatures, `ELTDH`).
- `S2` `LMCS'09`: `200` (already `27/27` inspected by `scout-4`).
- **`LTS`:** `0904.2521` (`12` fuzzy), `low tree-depth decomposition` (`2361` fuzzy).
- **`HX v1`:** `0904.2521` (`0` returned), `Madelaine` (`0` returned).
- **`ZN`:** `0904.2521` (`0`), `"Madelaine" "tree-depth"` (`305` fuzzy, top 5 unrelated PACE solvers).
- **`HAL`:** `"0904.2521"` (`0`), `"low tree-depth" "bounded expansion" "structures"` (`1`: `hal-04314385v1`, noted above).
- **`DC`:** `0904.2521` timeout (`HTTP 0`); `"low tree-depth" "bounded expansion"` (`5`: `math/0508323`, `math/0508324`, `0904.2521` itself, `1109.5036`, `1703.03304`).
- **`FS` (POST):** `0904.2521` (`5` unrelated), title (`1` unrelated: *Membership and separation problems inside two-variable first*).
- **`GH` (`search` rem `8`):** repos/issues `0904.2521` (`0`), issues `"low tree-depth" "bounded expansion"` (`1`: `facebookresearch/atlas-lean#39827`, polyregular equivalence on unordered trees — unrelated).
- **Web search (`9` queries):** `0904.2521`/`LMCS-5(2:13)2009`, Madelaine–Stewart `ltd` converse, *Sparsity* 2012 / Ch. 7, `2661643`/`3375628`/`2001.08190`/`2305.04234`, `hal-04314385` — `0` prior resolutions of the relational-structure converse surfaced.

## 4. Disclosed Residuals (for Gate 3)
1. Paywalled books unread cover-to-cover: **`Nešetřil–Ossona de Mendez` (*Sparsity*, 2012)** (check whether Ch. 6/7 has a remark/exercise deriving the Gaifman-graph converse from relational-structure/hypergraph induced-substructure colorings!) and **`Bodirsky` (*Complexity of Infinite-Domain CSP*, 2021)**.
2. Unread `OCv2`/HAL/arXiv items: `hal-04314385v1` PDF (`404`), `1901.07431`, `1109.5036`, `1703.03304`, `10.1007/978-3-642-15396-9_29`, `10.1007/978-3-031-36978-0_17`, `10.1007/s00224-022-10090-z`.
3. Rate-limited / unavailable APIs: `OpenAlex` (`HTTP 429`, held off until `~2026-12-24T04:40Z`), `arXiv API` (`HTTP 429`), `DBLP` (Anubis PoW, skipped), unauthenticated `GH` code search (`HTTP 401`).
4. Fuzzy tails unread: `LTS` (`12`, `2361`), `ZN` (`305`).
