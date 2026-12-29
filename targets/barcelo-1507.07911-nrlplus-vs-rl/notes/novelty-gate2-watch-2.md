# Gate 2 Novelty Check (`watch-2`): `barcelo-1507.07911-nrlplus-vs-rl`

- **Verdict:** **PASS** (no prior proof of $\mathrm{NRL}^+ \not\subseteq \mathrm{RL}$ found; `watch-2` excluded from Gate 3 on this target)
- **UTC checked:** `2026-12-23T15:17:38Z` – `2026-12-23T15:20:00Z`
- **Target:** Pablo Barceló, Gaëlle Fontaine, and Anthony Widjaja Lin, *"Expressive Path Queries on Graphs with Data"* (*LMCS* title: *"Expressive Path Queries on Graph with Data"*), `arXiv:1507.07911v4` (`cs.DB`/`cs.LO`), *Logical Methods in Computer Science* `11(4:1):1-39` (2015, `doi:10.2168/LMCS-11(4:1)2015`, `https://lmcs.episciences.org/1602`); conference precursor *LPAR 2013* (`doi:10.1007/978-3-642-45221-5_5`, pp. 71–85).
- **Statement checked:** Section 6 (*Conclusions*, `pathsjournalrevised.tex:4169–4170`, verified verbatim in VoR PDF): *"Secondly, we do not know whether NRL$^+$ is strictly more expressive than RL."* (Proved as $\mathrm{NRL}^+ \not\subseteq \mathrm{RL}$ even for Boolean queries on graph databases, making $\mathrm{NRL}^+$ and $\mathrm{RL}$ incomparable.)

## Local Dedup & Snapshot Sweep

- `ls targets/*1507.07911* targets/*barcelo*`: only sibling `targets/barcelo-1507.07911-wl-bip-even` (`WL` bipartiteness & `C2`, distinct question; `watch-3` G2 `#novelty-gate2-watch-3.md` read for cross-check) and this target.
- `grep -nF "1507.07911" INDEX.md RESULTS.md`: only `INDEX.md:231` (the sibling `wl-bip-even` target).
- `tools/isitsolved_watch.py query --no-fail "1507.07911" "Barcelo" "NRL+" "regular expressions with memory"`: `counts={}` on all 4 queries.
- `tools/novelty_grep.py "1507.07911" "Barcelo" "NRL+" "NREM" "expressive power" "graph database"`: 23 lines across 14/508 files (0.20s) — all unrelated (Barcelona affiliations, `cslib`, `formal_conj`, `openai_math` C+C, `trureturing`, `arxiv-recent` `FO^k`/HORS/weighted LTL, `oa-recheck-batchA` Morvan/Shopov–Gerdjikov/MOW17/Barceló'13, `oa-retro` exclusion logic).

## Mandatory Registries

- **`lefttosolve.com`** (`/api/problems?q=...`): Note `/api/search` returns `404`; queried live `/api/problems`:
  - `1507.07911`: HTTP `200`, `total=19` (all unrelated math/OEIS items inspected).
  - `NRL+`: HTTP `200`, `total=0`.
  - `register logic`: HTTP `200`, `total=2` (unrelated: LOOP/SRL programs, topological dynamics).
- **`hexagonmath.org`**: `1507.07911` (`200`, `0`), `register logic` (`200`, `0`).
- **`zenodo`**: `1507.07911` (`200`, `0`), `"Expressive Path Queries on Graphs with Data"` (`200`, `0`), `"NRL+" "register logic"` (`200`, `242` fuzzy hits — unexpanded tail noted in residuals).
- **`hal`**: `1507.07911` (`200`, `0`), `"Expressive Path Queries on Graphs with Data"` (`200`, `0`).
- **`datacite`**: `1507.07911` (`200`, `0`), `"NRL+" "register logic"` (`200`, `0`).
- **`figshare`** (API v2 POST): `1507.07911` (`200`, `n=5`, unrelated), `"Expressive Path Queries on Graphs with Data"` (`200`, `n=5`, unrelated XML/HPC/spatial items).
- **`GitHub` REST API** (`search` remaining `10/10`):
  - repos `"1507.07911"`: `200`, `0`.
  - issues `"1507.07911"`: `200`, `0`.
  - issues `"NRL+" "register logic"`: `200`, `6` — **all 6 inspected & unrelated** (`NVIDIA/NeMo-Retriever#2378`, `NVIDIA-NeMo/RL#3960`, `openshift-online/rosa-seaplane#677`, `kebag-logic/tsn-gen#13`, `kebag-logic/milan-fpga#420`, `Fordjour12/startup-connect#64`).

## Primary Paper, VoR PDF & Citation Graph

- **`arXiv:1507.07911.src` (`pathsjournalrevised.tex`)** and ***LMCS* VoR PDF** (`https://lmcs.episciences.org/1602/pdf`, 39 pages, extracted via macOS `PDFKit`):
  - Section 6 (*Conclusions and Future Work*, `pathsjournalrevised.tex:4169–4170` and VoR PDF final pages) confirms verbatim: *"We leave open several problems for future work... Secondly, we do not know whether NRL$^+$ is strictly more expressive than RL."*
- **`Crossref`:**
  - `10.2168/LMCS-11(4:1)2015`: HTTP `200`, `is-referenced-by-count=5`.
  - `10.1007/978-3-642-45221-5_5` (*LPAR 2013*): HTTP `200`, `is-referenced-by-count=1`.
  - Bibliographic query confirmed related *PODS 2010* / *TODS 2012* precursors (`10.1145/1807085.1807089`, `10.1145/2389241.2389250`).
- **`OpenCitations` (`OCv2`):**
  - `10.2168/LMCS-11(4:1)2015`: HTTP `200`, **`9` citers** (2 blank metadata `2025` entries, 7 DOIs resolved via Crossref):
    1. `10.4230/lipics.icdt.2026.13` (*ICDT 2026*, Figueira–Lin–Peterfreund; CR `404`; preprint **`arXiv:2407.06766.src`** grepped: only `"Barcelona, Spain"` hit — `0` `NRL+`/`RL` hits).
    2. `10.1007/978-3-319-61164-8_1` (Voigt, *Declarative Multidimensional Graph Queries*, LNBIP 2017) — unread VoR.
    3. `10.1145/3517804.3524159` (Figueira, Jeż, Lin, *Data Path Queries over Embedded Graph Databases*, PODS 2022) — unread VoR; studies NL data complexity / RRC for RDPQs/CRDPQs, not `NRL+` vs `RL`.
    4. `10.1109/access.2024.3371976` (García, Angles, *Path Querying in Graph Databases: A Systematic Mapping Study*, IEEE Access 2024) — unread VoR.
    5. `10.1145/3571203` (Day, Ganesh, Grewal, Manea, *On the Expressive Power of String Constraints*, POPL 2023) — unread VoR.
    6. `10.1145/3034786.3056113` (Francis, Libkin, *Schema Mappings for Data Graphs*, PODS 2017) — unread VoR.
    7. `10.2200/s00873ed1v01y201808dtm051` (Bonifati, Fletcher, Voigt, Yakovets, *Querying Graphs*, 2018 book) — unread VoR.
  - `10.1007/978-3-642-45221-5_5` (*LPAR 2013*): HTTP `200`, **`2` citers**:
    1. `10.3233/sw-200401` (Reutter, Soto, Vrgoč, *Recursion in SPARQL*, Semantic Web 2021) — unread VoR.
    2. `10.1145/3166094.3166104` (Grigorev, Ragozina, *Context-free path querying...*, CEE-SECR 2017) — unread VoR.
  - **Additional `.src` full-text check:** `arXiv:2507.19329.src` (`paper_rev.tex:1947–1949`) cites `BarceloFL15` and proves its *own* path-properties formalism is incomparable to `RL`, without settling `NRL+` vs `RL`.
- **`arXiv` follow-up queries:**
  - `(all:"NRL+" OR all:"register logic" OR all:"nested regular expressions with memory") AND (all:"expressive" OR all:"RL" OR all:"graph")` (`14` hits, all unrelated network representation learning / quantum except `1507.07911v4`).
  - `(au:"Barcelo" OR au:"Fontaine" OR au:"Figueira") AND (all:"register logic" OR all:"NREM" OR all:"nested regular")`: only `1507.07911v4`.
  - `all:"Data Path Queries over Embedded Graph Databases"`, `all:"Schema Mappings for Data Graphs"`, `all:"On the Expressive Power of String Constraints"`, `all:"1507.07911"`: all `0` hits.
- **Web searches (`search_web`, 9 queries):**
  - Checked `1507.07911`/`LMCS-11(4:1)2015`, `NRL+` vs `RL`, `Libkin`/`Vrgoč`/`Reutter`/`Barceló`, `register automata`/`REM` `2016..2026`, `Data Path Queries over Embedded Graph Databases`, `10.1145/3722234.3725822` (Libkin–Martens–Murlak–Peterfreund–Vrgoč, *PODS Companion '25*), `uni.wroc.pl`, and `ijcai.org` (*Graboń, Michaliszyn, Otop, Wieczorek*, IJCAI 2016, LARE/ARE). **0 prior resolutions of `NRL+` vs `RL` surfaced.**

## Near Misses

- `arXiv:2507.19329` (`paper_rev.tex:1947–1949`): shows path properties incomparable with `RL`, not `NRL+`.
- Graboń, Michaliszyn, Otop, Wieczorek (*IJCAI 2016*, *"Querying Data Graphs with Arithmetical Regular Expressions"*): introduces `LARE`/`ARE` (with arithmetic + nesting) and compares against `RL+`/`RL` (full PDF not read; flagged as residual below).
- `10.1145/3517804.3524159` (Figueira–Jeż–Lin, *PODS 2022*): studies embedded data-path queries and RRC (`NL` data complexity).

## Disclosed Residuals

- **Unread VoRs / surveys (paywalled or non-arXiv):** Graboń–Michaliszyn–Otop–Wieczorek (*IJCAI 2016*), Libkin–Martens–Murlak–Peterfreund–Vrgoč (*PODS Companion 2025*, `10.1145/3722234.3725822`), the `6` non-`ICDT'26` `OCv2` citers of *LMCS* (`Voigt'17`, `Figueira–Jeż–Lin'22`, `García–Angles'24`, `Day–Ganesh–Grewal–Manea'23`, `Francis–Libkin'17`, `Bonifati–Fletcher–Voigt–Yakovets'18`), and the `2` *LPAR'13* citers (`Reutter–Soto–Vrgoč'21`, `Grigorev–Ragozina'17`).
- **Blank `OCv2` records:** 2 of the 9 *LMCS* `OCv2` citations (dated `2025`) carry no DOI/metadata in `OCv2`.
- **Rate-limited / gated APIs (not bypassed):** `OpenAlex` (`429`, held off until `~2026-12-24T04:40Z`), `Semantic Scholar` (`429`), `DBLP` (Anubis PoW — skipped), `ECCC` (anti-bot — skipped), unauthenticated GitHub code search (`401`).
- **Fuzzy tail:** `Zenodo` `"NRL+" "register logic"` returned `242` fuzzy hits (unexpanded).
