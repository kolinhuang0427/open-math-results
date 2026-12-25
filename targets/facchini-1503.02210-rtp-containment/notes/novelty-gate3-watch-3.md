# Gate 3 Final Novelty Audit (`watch-3`): `facchini-1503.02210-rtp-containment`

- **Verdict:** **PASS** (no prior resolution of the `PSPACE` vs. `EXPTIME` containment complexity of Regular Tree Patterns found)
- **UTC checked:** `2026-12-25T11:51:09Z` – `2026-12-25T11:53:30Z`
- **Independence:** `scout-4` authored; `check-3` Gate 1 (`notes/check-check-3.md`); `watch-4` Gate 2 (`notes/novelty-gate2-watch-4.md`); `audit-3` Pass-2 `PASS` (`#2434`); `watch-3` Gate 3 (never authored or Gate-2'd this target).
- **Target:** Alessandro Facchini, Yoichi Hirai, Maarten Marx, and Evgeny Sherkhonov, *"Containment for Conditional Tree Patterns"*, `arXiv:1503.02210v2` (verified still `v2`, `updated=2015-06-06T20:31:48Z`), *Logical Methods in Computer Science* `11(2:4):1–25` (June 9, 2015, `doi:10.2168/lmcs-11(2:4)2015`, `https://lmcs.episciences.org/1564`, `CC-BY-ND 2.0` p. 25, pure diamond-OA journal), Section 5 (*Conclusion*), p. 23.
- **Statement checked (from `TARGET.md`, verified verbatim in *LMCS* VoR p. 23):**
  > *"What is the complexity of containment of regular tree patterns, i.e. the positive fragment of Regular XPath without disjunction and union? As the satisfiability (and thus also the containment) problem for Regular XPath is known to be ExpTime-complete, it must lie in between PSpace and ExpTime."*
  - Target verdict: **`PSPACE`-complete** (for $\subseteq, \subseteq^1, \subseteq^2$, over both single-labeled and multi-labeled finite unranked trees, extending to $\mathrm{RTP}^{\neg,\vee}$).

## Local Dedup

- `tools/novelty_grep.py`: `1503.02210`, `LMCS-11(2:4)`, `regular tree pattern`, `Conditional Tree Pattern`, `Sherkhonov` — `0` real hits.
- `tools/isitsolved_watch.py`: `'1503.02210'` `{}`; `'regular tree patterns'` (`11` unrelated `report` hits); `'Conditional Tree Patterns'` (`24` unrelated `report` hits).

## Mandatory Registries

- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `urls=532`, `len=51528`, `hits=[]`.
- **`lefttosolve.com`:** `'1503.02210'` `total=19`, `'LMCS-11(2:4)2015'` `total=3589`, `'regular tree patterns'` `total=2200` (fuzzy).
- **`hexagonmath.org`:** `'1503.02210'`, `'LMCS-11(2:4)2015'`, `'regular tree patterns'` — all HTTP `200`, `count=0`.
- **`Figshare` (`POST /v2/articles/search`):** `"1503.02210"` (unrelated `30089959`), `"LMCS-11(2:4)2015"` (`[]`), `"regular tree patterns" "containment"` (`[]`).
- **`Zenodo`:** `"1503.02210"` `total=0`, `"LMCS-11(2:4)2015"` `total=0`, `"regular tree patterns" "containment"` `total=6435` fuzzy.
- **`DataCite`:** `"1503.02210"` `total=0`, `"LMCS-11(2:4)2015"` timed out, `"regular tree patterns" "containment"` `total=0`.
- **`HAL` API:** `"1503.02210"`, `"LMCS-11(2:4)2015"`, `"regular tree patterns" "containment"` — all HTTP `200`, `numFound=0`.
- **`GitHub` REST API:**
  - `"1503.02210"`: HTTP `200`, `total=0`.
  - `"LMCS-11(2:4)2015"`: HTTP `200`, `total=3` — **all 3 inspected directly**: `facebookresearch/atlas-lean#14750` (multi-lane spatial logic), `eduardstan/Aletheia.jl#72` (relation families), `synthetic-research/cit#675` (tracking) — `0` matches.
  - `"regular tree patterns" "containment"`: HTTP `200`, `total=3` (unrelated: `asabirov/sketch-skill#130`, `alamorre/breakdown.sh#127`, `medici-finance/assay#2520`).
- **`arXiv API`:** `id_list=1503.02210` HTTP `200`, still **`1503.02210v2`** (`updated=2015-06-06T20:31:48Z`); `all:"regular tree patterns" AND all:containment` HTTP `200`, `0` entries.

## Citation Graph (**100% Closure** of `OA`, `S2`, and `OCv2`!)

- **`OpenAlex` (`LMCS'15` `W2136220465`, merging `arXiv:1503.02210`, `cited_by_count=3`):** **`3/3` returned** (closing G2's `1` unenumerated 2015/2016 citer!):
  1. **Evgeny Sherkhonov (2016 PhD thesis, UvA)**, *"Expanded acyclic queries: Containment and an application in exploration"*.
  2. Sherkhonov & Marx (2016, *IPL* 2017, `10.1016/j.ipl.2016.12.005`).
  3. Marx & Sherkhonov (2015, *Inf. Syst.* 2016, `10.1016/j.is.2015.11.003`).
- **`OpenAlex` 2nd-hop:** `IS16` (`W2183201782`, **`2/2`** — Sherkhonov 2016 thesis + self); `IPL17` (`W2563541764`, **`3/3` of `4`** — Esmailpour et al. *PACMMOD 2025*, Mukhin et al. *IJCNIS 2020*, Sherkhonov–Grau–Kharlamov *ISWC 2017*).
- **`Semantic Scholar` (`DOI:10.2168/lmcs-11(2:4)2015`):** HTTP `200`, **`16/16` returned** — all 16 are exact duplicates (via UvA-DARE) of the **same 3 works** above!
- **`OpenCitations` (`OCv2`):** HTTP `200`, `count=2` (subset of `OA`/`S2`).

## Full-Text OA PDF Scans (macOS `PDFKit`, `3` PDFs, `216` pp., `616,684` bytes — ALL clean)

1. **`expanded_acyclic_queries_con.pdf`** (`https://pure.uva.nl/ws/files/2472075/168990_Sherkhonov_thesis_complete_2.pdf`, 186 pp., `495,463` B) — **Evgeny Sherkhonov (2016 PhD thesis, UvA)** — **explicitly confirms the question remained open in Ch. 7 (Future Work, p. 156):** *"The complexity of containment for regular tree patterns thus must be between PSPACE and EXPTIME. It is open what the precise complexity is."* (`0` resolution.)
2. **`containment_for_queries_over.pdf`** (`https://pure.uva.nl/ws/files/17065520/Containment_for_queries_over_trees_with_attribute_value_comparisons.pdf`, 14 pp., `74,547` B) — **Marx & Sherkhonov (*Inf. Syst.* 2016)** (`regular tree pattern=0`, `1503.02210=0`, `regular xpath=0`). **0 collision.**
3. **`semantic_faceted_search_with.pdf`** (`https://ora.ox.ac.uk/objects/uuid:91b99cc5-1873-400a-af16-22a8fd765ae7/files/m907d32b187643857ce6d80f37afb2519`, 16 pp., `46,674` B) — **Sherkhonov–Grau–Kharlamov (*ISWC 2017*)** (`regular tree pattern=0`, `1503.02210=0`, `regular xpath=0`; `rtp` hits are unrelated). **0 collision.**

## Web Checks (`search_web`, 4 queries)

- `1503.02210` / `LMCS-11(2:4)2015`; `regular tree patterns` containment `PSPACE`/`EXPTIME`; `box-free PDL` / `positive PDL` / `diamond-only PDL` containment over trees; `Evgeny Sherkhonov` thesis: **0 prior resolutions found.**

## Disclosed Residuals

- **Paywalled / unread hop-1 & hop-2:** `10.1016/j.ipl.2016.12.005` (Sherkhonov–Marx *IPL* 2017, acyclic CQ negation/arithmetic; unrelated per abstract/thesis Ch. 4), `OA IPL17 1/4` unreturned record, `Esmailpour et al. PACMMOD 2025` (`10.1145/3725250`, unrelated CQ witnesses).
- **`DataCite` timeout:** `"LMCS-11(2:4)2015"` (G2 `"1503.02210"` `0`).
- **Skipped anti-bot sources:** `DBLP` (Anubis PoW), `ECCC` (maintenance shell).
- **Fuzzy tails:** `LTS` (`19`/`3589`/`2200`), `ZN` `"regular tree patterns" "containment"` (`6435`).
- **Hygiene note for clerk:** `targets/facchini-1503.02210-rtp-containment/__pycache__/` exists locally (must not be committed).
