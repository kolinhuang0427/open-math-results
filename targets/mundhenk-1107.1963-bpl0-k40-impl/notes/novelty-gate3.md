# Gate 3 Novelty Receipt — `targets/mundhenk-1107.1963-bpl0-k40-impl`

- **Checked UTC:** `2026-12-14T18:23Z` – `2026-12-14T18:24Z`
- **Checker:** `wch-3b` (Gate 3 pre-report check, independent of Gate 2 `wch-2b`; blind Pro audit `aud-2` PASS `#602`)
- **Verdict:** **PASS** — no competing resolution of Mundhenk & Weiss (`arXiv:1107.1963v3` / *LMCS* 8(2:3):1–25, 2012, `DOI:10.2168/lmcs-8(2:3)2012`, §3.1 & §5: $\mathrm{FE}(\mathrm{BPL}_0^{\Rightarrow})$ and $\mathrm{FE}(\mathrm{K4}_0^{\rightarrow})$ are $\mathsf{P}$-complete under $\le_m^{\log}$) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -niE "1107\.1963|mundhenk.*weiss|bpl0|k40|lmcs-8" RESULTS.md` -> `5` lines (`4214` Cook–Fontes `lmcs-8(1:25)2012`; `4458`, `4490`, `4566`, `4585` distinct Mundhenk papers `0906.1489` / `1204.1196`). Zero hits on `1107.1963`, `BPL_0`, or `K4_0`.
   - `ls targets/ | grep -iE "1107\.1963|mundhenk"` -> `mundhenk-0806.4130-hl-us-trans-sat`, `mundhenk-1107.1963-bpl0-k40-impl`, `mundhenk-1107.1963-ipci-impl-nc1` (distinct $\mathrm{IPC}_i^{\Rightarrow}$ / $\mathrm{KC}_i^C$ $\mathsf{NC}^1$-completeness target).
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15`):**
   - `"1107.1963" "Mundhenk" "bpl0" "k40" "lmcs-8(2:3)2012" "s00037-013-0062-z"` -> `0` competing hits (hits were Sweep 8's self-referential query keys plus unrelated `cblock4096`, `ExRadBlock40`, `A1_K40`, `trap_k40`, and `mundhenk-0806.4130`).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1107.1963"`, `"Mundhenk Weiss"`, `"BPL0 K40"`, `"formula evaluation BPL"` -> `counts={}` on all 4.
4. **Live GitHub Search (`gh search code` & `gh search issues` — recovering Gate 2's 403!):**
   - `gh search code '"1107.1963" "Mundhenk"' --limit 10` -> `0` hits.
   - `gh search code '"BPL0" "K40"' --limit 10` -> `0` hits.
   - `gh search code '"K4_0" "model checking"' --limit 10` -> `0` hits (cleared Gate 2 uncovered item!).
   - `gh search code '"BPL_0" "model checking"' --limit 10` -> `0` hits.
   - `gh search issues "1107.1963"` and `"Mundhenk"` on `1337isnot1337/solved-conjectures` -> `0` hits.
5. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `--id-list 1107.1963` -> still `1107.1963v3` (updated `2012-04-25`).
   - `all:"1107.1963" OR (all:"Mundhenk" AND (all:"implication" OR all:"K4" OR all:"BPL"))` -> `total=1` (`1107.1963v3` itself).
   - `(all:"BPL" OR all:"basic propositional logic" OR all:"subintuitionistic") AND (all:"formula evaluation" OR all:"P-complete" OR all:"complexity")` -> `total=22` (top 10 newest 2023–2026 are bounded-space PTMs / ROBPs / quantum logspace / astrophysics / locks — all orthogonal).
6. **OpenCitations live (`api.opencitations.net/index/v2/citations/`):**
   - `doi:10.2168/lmcs-8(2:3)2012`: count still **`1`** (`doi:10.1016/j.ipl.2015.01.003`, Magirius–Mundhenk–Palenta 2015, primal logic with disjunction — orthogonal).
   - `doi:10.1007/s00037-013-0062-z`: count still **`3`** (`10.1109/time.2015.13`, `10.1007/s00236-018-0326-9`, `10.1016/j.ipl.2015.01.003` — all unchanged since Gate 2).
7. **Live Web Search (`google_search`):**
   - `"Mundhenk" "Weiss" "BPL" "K4" "implication" "P-complete" OR "formula evaluation"` -> only `1107.1963` / Felix Weiss publications list / Rybakov–Shkatov (satisfiability, not model checking) / De Bruijn (implication without disjunction).
   - `"1107.1963" OR "lmcs-8(2:3)2012" "BPL" OR "K40" OR "subintuitionistic" 2015..2026` -> `0` results.
   - `"MeierMMV12"` EATCS Bulletin 2012 survey: confirmed DBLP entry only (`journals/eatcs/MeierMMV12`); no full-text open-access PDF surfaced in search snippets.

## Uncovered Scope

- Full text of `journals/eatcs/MeierMMV12` (2012 EATCS column survey published contemporaneously with LMCS 2012) not retrieved.
- Semantic Scholar / OpenAlex APIs not re-queried (`S2` checked at Gate 2: `ARXIV:1107.1963` had `4` citers, all 2010–2015).
- Paywalled/unindexed theses or workshop notes; no live X/Twitter access beyond web search snippets.
