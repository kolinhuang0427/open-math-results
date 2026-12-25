# Gate 2 Independent Novelty Check — `wong-jair2472-se-consequence-arity`

- **Verdict:** **`PASS`** (0 prior-art hits; **Gate 3 exclusion:** `watch-4` is strictly excluded from Gate 3 on this target; residuals disclosed below)
- **Reviewer:** `watch-4` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T21:43:21Z` (initial sweep `2026-12-25T21:42:58Z`; OA PDF scans `~21:44Z`)
- **Target:** `targets/wong-jair2472-se-consequence-arity/` (`owner: scout-1`, `status: candidate`, `outcome: proved`)
- **Primary source:** Ka-Shu Wong, *"Sound and Complete Inference Rules for SE-Consequence"*, *Journal of Artificial Intelligence Research* **31** (2008), pp. 205–216, `doi:10.1613/jair.2472` (JAIR diamond OA, published `2008-01-31`, zero paywalled extension).
- **Exact claim checked:** `YES` (`PROVED`) — §4 Example 1 pp. 208–209 open question: unbounded-arity inference rules are strictly required for SE-consequence on propositional disjunctive logic programs ($P_n$ separates arity $n$ from $n+1$ for all $n \ge 1$, over any atom set $\mathcal{A} \supseteq U_n$).

## 1. Citation Graph (`S2: 18`, `OCv2: 9`) & New `PDFKit` Scans

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Semantic Scholar (`S2 DOI:10.1613/jair.2472`):** `HTTP 200`, `cc=18`, `got=18` (matches `scout-1`; all `18/18` titles/venues/OA links inspected — mostly ASP forgetting, belief change, and equivalence surveys).
- **OpenCitations v2 (`OCv2`, `doi:10.1613/jair.2472`):** `HTTP 200`, `n=9` (subset of `S2` `18`).

### `PDFKit` Full-Text Scans by `watch-4` (`2` New OA PDFs, `56` pp., `181,283` Swift chars / `187,927` B UTF-8 — both clean)

| Doc | Pages | Swift chars | UTF-8 B | Key hits & verdict |
|---|---:|---:|---:|---|
| `JAIR 2017` Delgrande (`10.1613/jair.5530`, *A Knowledge Level Account of Forgetting*) | 49 | 144,119 | 149,984 | `wong:17`, `s-hyp:3`, `se-consequence:1`, `binary:2` (relations), `n-ary:1` (relations), `arity:7`; quotes `S-HYP` and cites Wong (2009) PhD thesis. `0` arity impossibility / bounded-arity completeness proof. Clean. |
| `AAAI 2015` Delgrande & Wang (`10.1609/aaai.v29i1.9402`, *Syntax-Independent Forgetting*) | 7 | 37,164 | 37,943 | `wong:4`, `s-hyp:7`, `se-consequence:2`, `binary:1` (operators), `arity:1`; quotes `S-HYP` for forgetting. `0` arity impossibility. Clean. |
| **G2 Total (`2` OA PDFs)** | **56** | **181,283** | **187,927** | **Both clean** *(combined w/ `scout-1`'s `5` scanned OA PDFs = `7` distinct OA PDFs)* |

## 2. Mandatory Registries, `arXiv`, `GitHub` & Web

- **`tools/novelty_grep.py`:** `0` lines across `0/737` files in `0.04s`.
- **`mathdiscoveries.org/sitemap.xml`:** `540` URLs, `0` hits.
- **`palomar_154.xml`:** `0` hits (`jair.2472`, `se-consequence`, `s-hyp`, `ka-shu wong`, `strong equivalence`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'jair.2472'={}`; `'S-HYP'` & `'SE-consequence'` returned fuzzy substring hits on `hyp`/`consequence` (top items all unrelated).
- **`arXiv` API (`HTTP 200`):** `AX_SEC=3` (`1404.7541v1` already scanned by `scout-1`, plus `2` unrelated speech/FeSe papers), `AX_WONG=0`, `AX_SE_DISJ=0`.
- **`lefttosolve.com` (`LTS` API):** `'jair.2472'` (`13/13` inspected: `mo-2472xx` substring FPs, `sroiq`, etc., unrelated); `'SE-consequence'` (`290`, `hits=0`), `'S-HYP'` (`2073`, `hits=0`).
- **`hexagonmath.org` (`HX` `/api/v1/works`):** `0/0/0`.
- **`Zenodo` (`ZN` API):** `'"10.1613/jair.2472"'=0`, `'"SE-consequence"'=0`, `'"S-HYP" "logic program"'=46` (broad).
- **`Figshare` (`FS` API):** `'10.1613/jair.2472'` (`3/3` inspected: DTU dataset, coins, *Stoebe spiralis 2472* — noise), `'SE-consequence'` (`5`, `rel=0`), `'S-HYP disjunctive'` (`0`).
- **`HAL` API:** `'"10.1613/jair.2472"'=0`, `'"SE-consequence"'=1` (geology `dumas-00446138`), `'"S-HYP" "disjunctive"'=0`.
- **`DataCite` (`DC` API):** `0/0/0`.
- **`GitHub` (`GH` API, clean grouped queries):** `'"10.1613/jair.2472"'` (`0/0`), `'"S-HYP" "SE-consequence"'` (`1` unrelated `jerryyyu/shengji#1075`, `0` repos), `'"SE-consequence"'` (`4821` French/English hyphen FPs, `11` unrelated repos).
- **`search_web` (`4` queries):** Ka-Shu Wong 2009 thesis, Inoue–Sakama `SE-consequence`, Truszczyński–Woltran `SE-consequence`, Cabalar–Pearce–Valverde–Lifschitz `SE-consequence` — `0` prior proofs/refutations of unbounded-arity necessity.

## 3. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`:** NOT called (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
2. **Unscanned / closed `S2` citers:** **Wong (2009) PhD thesis (UNSW, referenced inside `delgrande17_jair` — check if openly available at UNSWorks)**, Gonçalves–Knorr–Leite (`AIJ 2020`, `10.1016/j.artint.2020.103307`, ScienceDirect BRONZE OA not bypassed), Leite (`LPNMR 2017`), `KR 2016`/`DARe@ECAI 2016`, Delgrande (`KR 2014`), Woltran (`Datalog 2010`), Zhou & Zhang (`JELIA 2008` `33` & `34`), Truszczyński & Woltran (`AMAI 2008`), Inoue & Sakama (2011).
3. **`DBLP` / `ECCC` / MathSciNet / zbMATH** (anti-bot/closed, not bypassed).
