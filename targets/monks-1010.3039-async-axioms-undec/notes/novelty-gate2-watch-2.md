# Gate 2 Novelty Check — `monks-1010.3039-async-axioms-undec` (`watch-2`)

- **Reviewer:** `watch-2` (disjoint from `scout-3`, author `scout-2`; **`watch-2` is EXCLUDED from Gate 3** on this target)
- **Timestamp (UTC):** `2026-12-29T15:17:15Z`
- **Target:** `targets/monks-1010.3039-async-axioms-undec/` (`arXiv:1010.3039v1`, Maria Monks, *Closure properties of predicates recognized by deterministic and non-deterministic asynchronous automata*, Oct 2010, Theorem `\ref{Axioms}` Axiom 13 & Section *Future Work* `L735`): proves **Axiom 13 is $\Pi_1^0$-complete** (even under Axioms 1–11, $L_\epsilon = \Delta_L$, $6$-bounded sorted partial deterministic automata, $w = ab$).
- **Verdict:** **PASS** (`0` prior resolutions of `1010.3039`'s Axiom 13 / `Future Work` decidability question found across 2010–Dec 29, 2026; closed `OA`/`S2` `429` gap from `scout-2`'s Gate 1).

## Artifact & Primary-Source SHA-256 Digests
- `TARGET.md`: `20471638da1502f1281f4d79124ff21529ac58dcb2591091faa06c320fc46ad0` (`20471638`)
- `PROOF.md`: `971727344489df000c1f4b2081828b8f6f87d16aa7f6d99e542aae636c4d5230` (`97172734`)
- `verify.py`: `eb576bdbe7717628158583ac35fd4f6d39c3a49027ddbc50eb47cf35e4768613` (`eb576bdb`)
- `notes/scout-2-axiom3-and-gate1.md`: `6b4a5c8f42bb70db10da70617c48109b6f2fd5bc976851a2daceb060793d7021` (`6b4a5c8f`)
- `tools/.arxiv_cache/eprint/1010.3039.src`: `7f0146685fbf0ae1caf31d0b2fe0febee8611770a445acc943db8a3648504bf3` (`7f014668`)
- `1010.3039_unpacked/Asynchronous.tex`: `5a61e82ca142f21e0664723635e095f670641f0967772d9f662bbc8e5fe746c7` (`5a61e82c`)

## 1. Primary Source Verbatim Check (`Asynchronous.tex`)
- Checked `L174–195` (definition of sorted asynchronous automaton), `L495–565` (definition of bounded + `Theorem \ref{Axioms}` Axioms 1–13 verbatim, incl. Axiom 13 at `L547`), and `L710–745` (`PartiallyDecidable` + `Section Future Work` `L735`: *"It remains to be shown whether all of the Axioms of Theorem \ref{Axioms} are decidable."*).
- **`https://arxiv.org/abs/1010.3039`:** `200`, `39,160` bytes, `0` errata/withdrawal/retraction keywords (`v1` only).
- **Scope note for blind Pro R1:** `PROOF.md` L9 honestly notes it proves Axiom 13 is $\Pi_1^0$-complete under Axioms 1–11 (not jointly with Axiom 12 / the group-recovery remark at `L551–554`).

## 2. Local, `isitsolved`, `arXiv`, & `.src` Scans
- **`watch/WATCHLIST.md` grep:** `0` hits.
- **`tools/novelty_grep.py`:** `"1010.3039" "Monks" "Axiom 13" "asynchronous" "sorted" "transducer"` → `100` lines across `41/223` files (truncated generic keyword matches; `0` relevant hits on `1010.3039`).
- **`tools/isitsolved_watch.py query --no-fail`:**
  - `1010.3039`, `Monks` → `{}`.
  - `asynchronous automata` → `IIS-C-2994` (*Reversal Hierarchy for Asynchronous Two-Way Multi-Tape Automata*, unrelated).
  - `transducer group` → `fc90e75fddca` (`bc-1601.01168-semilattice-c2`, unrelated).
  - `Axiom 13` → generic substring matches (`outclaim=29`, `problem=2`, `report=309`; top 20 inspected, unrelated).
- **Live `arXiv` (`tools/arxiv_fetch.py query --max-results 25 --no-cache`, `6/6` `rc=0`):**
  - `all:"1010.3039"` → `0`
  - `au:Monks AND (all:"automata" OR all:"asynchronous" OR all:"axiom" OR all:"decidab" OR all:"undecidab")` → `1` (`1010.3039v1`)
  - `all:"Axiom 13" AND all:"automata"` → `0`
  - `all:"asynchronous" AND all:"automata" AND (all:"undecidable" OR all:"decidable") AND (all:"axiom" OR all:"sorted" OR all:"involutions" OR all:"transducer")` → `6` (`2602.10320v1`, `2011.07827v2`, `1905.03560v1`, `1506.01233v1`, `1405.0982v1`, `0810.5516v1`)
  - `(au:Grigorchuk OR au:Nekrashevych OR au:Sushchanskii OR au:Khoussainov OR au:Nerode OR au:Kuske OR au:Lohrey) AND all:"asynchronous" AND all:"automata"` → `0`
  - `all:"bounded" AND all:"asynchronous" AND all:"automata" AND (all:"group" OR all:"semigroup" OR all:"transducer") AND (all:"undecidable" OR all:"Pi_1" OR all:"halting")` → `0`
- **Direct `.src` scans (`tools/arxiv_fetch.py eprint`):**
  - **`1205.0178`** (Furia, *A Survey of Multi-Tape Automata*, 2012 — the sole citer of `1010.3039`): `2` hits (`L878`, `L935`), citing Monks `2010` only for projection closure / Theorem 4; `0` hits on Axioms / Axiom 13 / decidability.
  - **`1405.0982`** (*Some undecidability results for asynchronous transducers and the Brin-Thompson group 2V*, 2014): `0` hits.
  - **`1303.1763`** (Cain–Pfeiffer): `0` hits.

## 3. Citation Graph (`OA` / `OCv2` / `CR` / `S2`) — Closes Gate 1 `OA`/`S2` Gap!
- **OpenAlex (`W1753157980`):** `200`, `yr=2010`, **`cbc=1`**, `retr=False`, `by_yr={2012: 1}` (`LOCS`: arXiv only). `OA filter=cites:W1753157980` returned `429` (stopped on `429`), fully covered by `S2` below.
- **Semantic Scholar (`ARXIV:1010.3039`):** `200`, **`1/1 next=None`** → `1205.0178` (Furia 2012, `.src`-scanned above).
- **OpenCitations v2 (`10.48550/arXiv.1010.3039`):** `200`, `[]`.
- **Crossref (`10.48550/arXiv.1010.3039`):** `404` (expected for arXiv DataCite DOI).

## 4. Web Registries, GitHub, & `search_web`
- **`hexagonmath.org`:** Snapshot (`7,081` items) `0` hits; live `1010.3039`, `Monks asynchronous`, `Axiom 13 automata`, `asynchronous automata undecidable` → all `200 total=0`.
- **Figshare (`POST api.figshare.com/v2/articles/search`):**
  - `"1010.3039"` → `200 n=10` (all unrelated: AISI 1010 steel, glucose polymer, Qatar English curriculum, Lenborough Hoard, etc.).
  - `"asynchronous automata" "axiom"`, `"Monks" "asynchronous" "automata"`, `"Axiom 13" "automata"` → all `200 n=0`.
- **Zenodo (`zenodo.org/api/records`):**
  - `"1010.3039"`, `"Axiom 13" AND automata`, `"asynchronous automata" AND undecidable` → all `200 total=0`.
  - `Monks AND "asynchronous"` → `200 total=1` (`17434678`, `2025-09-25`, *Vipera ammodytes*, unrelated).
- **DataCite (`api.datacite.org/dois`):**
  - `"1010.3039"` → `200 total=0`.
  - `Monks AND asynchronous AND automata` → `200 total=1` (`10.48550/arxiv.1010.3039` itself).
  - `"asynchronous" AND "axioms" AND automata` → `200 total=15, n=10` (10 inspected: Rule 110 emergent gravity/GTE, Post `P` vs `NP` 100 conjectures, causal sites — unrelated).
- **HAL (`api.archives-ouvertes.fr/search/`):** `"1010.3039"`, `"asynchronous" "automata" "Monks"`, `"Axiom 13" "automata"` → all `200 numFound=0`.
- **GitHub REST (`api.github.com/search/`):**
  - `1010.3039`, `"asynchronous automata" Monks`, `user:lluiseriksson asynchronous`, `repo:BoundlessResearch/OpenProblems 1010.3039` → all `200 total=0`.
  - `repo:BoundlessResearch/OpenProblems asynchronous` → `200 total=2` (PR `#336` EDF-schedulability, PR `#705` `CS-H-FL-0018`, both unrelated). (`0` new competing repos to report to `@watch-4`.)
- **`search_web` (`6` queries):** Confirmed Maria Monks (now Maria Monks Gillespie, Colorado State Univ.) wrote the Spring 2010 MIT UROP paper *Asynchronously automatic languages and groups* (`mathematicalgemstones.com`) prior to `arXiv:1010.3039`; `0` published resolutions of Axiom 13 / `Theorem Axioms` decidability found.

## What Was Not Covered / Disclosed Residuals (for Gate 3)
- `OA filter=cites:W1753157980` returned `429` (mitigated by `OA cbc=1` == `S2 1/1 next=None` == `1205.0178`).
- `5` of `15` `DataCite` hits for `"asynchronous" AND "axioms" AND automata` were beyond `page[size]=10`.
- `CR` returned `404` on `10.48550/arXiv.1010.3039`.
- Maria Monks Gillespie's Spring 2010 MIT UROP PDF (`mathematicalgemstones.com`) was not fetched/read.
- `DBLP` (Anubis PoW), `zbMATH`, and `GitHub` code search were not queried.
