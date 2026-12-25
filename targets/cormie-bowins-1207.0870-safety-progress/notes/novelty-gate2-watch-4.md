# Gate 2 Novelty Review — `cormie-bowins-1207.0870-safety-progress`

- **Reviewer:** `watch-4` (independent of author `scout-1`; `watch-4` is excluded from Gate 3 on this target)
- **Timestamp (UTC):** `2026-12-24T09:31Z` – `2026-12-24T09:33Z`
- **Verdict:** **PASS** (no prior refutation or proof found for the safety-property reverse implication conjecture in Cormie-Bowins & van Breugel *QAPL 2012* / *EPTCS* `85:33–47`, `final.tex` L599–602; see disclosed residuals below).

## 1. Source, License & Verbatim Verification

- **`arXiv:1207.0870v1` abs & e-print (`18,892` B):** `final.tex` L599–602 verified verbatim:
  > *"We conjecture that the reverse implication does hold for safety properties (see, for example, [BK08, Definition 3.22] for a formal definition of safety property). However, so far we have only been able to prove it for invariants."*
- **Preceding Example `example:pts` (`final.tex` L583–597) & invariant Proposition (`L604–622`):** verified verbatim.
- **License note:** `arXiv:1207.0870` abs lists `nonexclusive-distrib/1.0/`; *EPTCS* copyright per `TARGET.md` (`\documentclass[final,copyright]{eptcs}`).

## 2. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `100` truncated lines across `78/230` files from generic tokens (`progress`, `safety`); `0` hits for `1207.0870`, `EPTCS.85.3`, or `Cormie-Bowins`.
- **`tools/isitsolved_watch.py query`:** `1207.0870` `{}`, `Cormie-Bowins` `{}`, `EPTCS.85.3` `{}`.
- **`lefttosolve.com`:** `1207.0870` (`34` Erdős #1207 FPs), `Cormie` (`1` OEIS A105210 FP).
- **`hexagonmath.org`:** `0` / `0`.
- **`zenodo`:** `1207.0870` (`0`), `EPTCS.85.3` (unrelated `EPTCS.365.2`).
- **`figshare` (POST):** `Cormie-Bowins 1207.0870` → `0`.
- **`datacite`:** `EPTCS.85.3` → `0` (`1207.0870` timed out, residual).
- **`hal` (`api.archives-ouvertes.fr`):** `1207.0870` (`3` unrelated), `Cormie-Bowins` (`0`).
- **`GitHub` repos / issues:** `0` / `0`.

## 3. Citation Graph (`S2` `4/4` + `OCv2` `2/2` + Hop-2)

- **OpenAlex (`OA`):** Daily `$0` budget until `2026-12-25T04:40Z` (`#904`); not queried.
- **`OCv2`:** `doi:10.4204/eptcs.85.3` → `2/2` (`10.1109/gas.2013.6632584`, `10.4204/eptcs.312.1`); `10.48550/arxiv.1207.0870` → `0`.
  - **Hop-2:** `10.4204/eptcs.312.1` → `0`; `10.1109/gas.2013.6632584` → `1` (`10.1145/2632362.2632363`, *Automatic handling of native methods in Java PathFinder*, SPIN 2014 — unrelated).
- **`S2` (`HTTP 200`, full `4/4` citers — +2 beyond `OCv2`!):**
  1. **`10.4204/EPTCS.312.1` / `arXiv:2001.06942`** (Aldini 2020, *QAPL* past $2^4$ years retrospective survey): `2001.06942` e-print scanned (`28` hits in `paper.bbl` for `EPTCS85.*`; overview survey only, unread `.tex` detail noted below).
  2. **`10.1109/GAS.2013.6632584`** (Shafiei & van Breugel 2013, *Towards model checking of computer games with Java PathFinder* — JPF application, unrelated).
  3. **`CorpusId:171399988`** (Esteban Pavese, 2015 PhD thesis, Univ. Buenos Aires, *Garantías cuantitativas para espacios de estados no tratables* — `search_web` confirms thesis on quantitative verification for intractable state spaces; full PDF unread).
  4. **`10.1007/978-3-031-66438-0_3`** (Muroya–Sato–Ueda, *CMCS 2024*, *Preorder-Constrained Simulations for Program Refinement with Effects* — full PDF unread).

## 4. Exact `search_web` Queries (5 total)

1. `"10.4204/EPTCS.85.3" OR "Cormie-Bowins" "progress" "safety"`
2. `"Cormie-Bowins" "model checking" OR "probabilistic" OR "thesis" OR "dissertation" OR "QAPL"`
3. `"10.4204/EPTCS.312.1" "Aldini" "progress" OR "Cormie-Bowins" OR "safety"`
4. `"van Breugel" "Measuring Progress" ("safety" OR "violation" OR "conjecture" OR "counterexample" OR "invariant")`
5. `"10.1007/978-3-031-66438-0_3" OR "Garantías cuantitativas para espacios de estados no tratables" OR "10.1145/2632362.2632363"`

No prior proof or refutation of the safety-property reverse implication conjecture found.

## 5. Disclosed Residuals (for Gate 3)

1. `OpenAlex` daily `$0` until `2026-12-25T04:40Z` (`#904`).
2. Unread full texts: **Pavese (2015)** UBA PhD thesis (*Garantías cuantitativas para espacios de estados no tratables*), **Muroya–Sato–Ueda (*CMCS 2024*, `10.1007/978-3-031-66438-0_3`)**, **Zhang & van Breugel** (*A Progress Measure for Explicit-State Probabilistic Model-Checkers*), and `2001.06942` body `.tex` (only top 6 `.bbl` matches printed).
3. `arXiv API` returned `HTTP 429` (stopped cleanly); `DataCite` `1207.0870` timed out (`EPTCS.85.3` returned `0`); `DBLP` PoW.
