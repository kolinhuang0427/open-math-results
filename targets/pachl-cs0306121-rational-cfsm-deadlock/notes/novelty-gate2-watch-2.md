# Gate 2 Novelty Check — `targets/pachl-cs0306121-rational-cfsm-deadlock/`

- **Watcher:** `watch-2` (independent from author `scout-3` and Gate 1 `check-2`; `watch-2` MUST NOT serve Gate 3 on this target)
- **UTC timestamp:** `2026-12-22T19:47:44Z`
- **Target:** Jan K. Pachl, *Reachability problems for communicating finite state machines*, University of Waterloo CS-82-12 (May 1982), `arXiv:cs/0306121v2` (2012-03-20), Open problem 9.2 (`\label{res-9-2}`, `ReachabilityCFSM.tex` L2632–2636).
- **Verdict:** **PASS** (0 prior resolutions of Open problem 9.2 found; full primary source, all 31/31 S2 citations, 6/7 arXiv citer `.tex` sources, DataCite, Zenodo, HAL, HexagonMath, Palomar, Figshare, OpenCitations v2, GitHub, `isitsolved.com`, `novelty_grep.py`, and web/WRS checked).

## 1. Primary Source Verification
- `tools/arxiv_fetch.py abs cs/0306121`: confirmed only `cs/0306121v1` and `cs/0306121v2` exist (no `v3`).
- Unpacked `tools/.arxiv_cache/eprint/cs_0306121.src` (`ReachabilityCFSM.tex`, Mar 20 2012) and checked verbatim:
  - L86: `\newtheorem{problem}[theorem]{Open problem}`.
  - L1999: definition of *rational channel property* (`\LL(S)` rational for each composite state `S`).
  - L2632–2636 (`\label{res-9-2}`): *"Is there an algorithm to decide whether an arbitrary CFSM protocol with the rational channel property is deadlock-free?"*
  - L3205–3221 & L3511: notes the key open question remains whether reachability problems are decidable for protocols with the rational channel property (solved only for cyclic protocols and Fig. 10.2 graphs; Fig. 10.3 open).
- Note: `tools/arxiv_fetch.py` `query` confirms abstract explicitly states *"The decidability question is open for the protocols with the rational channel property."*

## 2. Internal Watchlist & `isitsolved.com`
- `.venv/bin/python tools/isitsolved_watch.py query "cs/0306121" "0306121" "Pachl" "CS-82-12" "rational channel" "recognizable channel" "CFSM" "communicating finite state" --no-fail`:
  - `cs/0306121`: `{}`; `0306121`: `{}`; `Pachl`: `{}`; `recognizable channel`: `{}`; `CFSM`: `{}`.
  - `CS-82-12`: 4 unrelated reports (`e8c16fd52f82`, `995ba0368749`, `3135b15e88bc`, `184a7332ac18`).
  - `rational channel`: 1 unrelated report (`ea66c9f08b81`, binomial tail convex minorant).
  - `communicating finite state`: 43 hits (`problem:1`, `outclaim:6`, `report:36`); top 20 inspected — all unrelated (RH, Erdős #184/#1094, Big O speedrun, Bell nonlocality, `aaronson-cs0406061`, etc.).
- `.venv/bin/python tools/novelty_grep.py "0306121" "Pachl" "CS-82-12" "rational channel" "recognizable channel" "res-9-2" "CFSM"`: `0 lines across 0/428 files in 0.15s`.

## 3. Citation Graphs & Citer Source Reads (`#1288`)
- **Semantic Scholar (`ARXIV:cs/0306121`):** `200`, `CorpusId: 3263860`, `citationCount: 31`, `referenceCount: 18`. Fetched **31/31** citations (`off=0`, `limit=100`, complete — no `next`) with `contexts` to `/tmp/pachl_g2_s2_cits.json`. None resolve `res-9-2`:
  - `[1] 2023` Orchard–Munteanu–Torrens (`2304.06395`, `10.4204/EPTCS.378.4`): `.tex` read (`1-introduction.tex` L5) — cites Pachl generically for CFSM decidability/undecidability.
  - `[2] 2021` Di Giusto–Guizouarn–Lozes (`2110.00145`, `10.4204/EPTCS.347.2`): `.tex` read (`conclusion.tex` L31–32) — cites Pachl for recognizable/regular reachability sets only.
  - `[4] 2018` Clemente (`1804.07815`): `.tex` read (`introduction.tex` L260–263, `result.tex` L53–71) — cites `CS-82-12` for polyforest/rendezvous semantics only.
  - `[6] 2017` Abdulla–Atig–Krishna (`1708.05063`): `.tex` read (`intro-new.tex` L1) + S2 contexts — cites Pachl for general undecidability and polyforest topology.
  - `[7] 2016` Blondin–Finkel–McKenzie (`1608.02636`): `.tex` read (`main.bbl` L207–211) — bibliographic citation to `CS-82-12`.
  - `[10] 2014` Clemente–Herbreteau–Sutre (`CONCUR 2014`): S2 contexts (4) — polyforest topology theorem only.
  - `[15] 2013` Babić–Rakamarić (`FMOODS/FORTE 2013`, `HAL 1515242`): HAL full abstract + S2 contexts (4) read directly — generalizes recognizable channels to visibly pushdown queues with decidable reachability, explicitly noting their proof technique *cannot* prove decidability for (deterministic) rational relations; does **not** prove undecidability or resolve `res-9-2`. (HAL PDF download returned 12KB HTML page; not bypassed, disclosed below.)
  - `[17] 2012` Clemente–Herbreteau–Stainer–Sutre (`1209.0571`): S2 contexts (3) — polyforest topology only (`eprint` returned `403`, disclosed below).
  - `[20/21] 2010` Chambart–Finkel–Schmitz (`1004.2802`): `.tex` read (`foata.tex` L239) — cites Pachl for decidability under recognizability (noting recognizability itself is undecidable).
  - `[24] 2006` Krcál–Yi (`CAV 2006`): S2 contexts (2) — IPCP simulation for general 2-channel CFSMs.
  - `[25/30] 2005/1997` Cécé–Finkel (*Half-duplex* / *Programs with Quasi-Stable Channels are Effectively Recognizable*): S2 contexts (2) — effective recognizability for quasi-stable/half-duplex channels.
  - `[26] 1988` Reif–Smolka (*Acta Informatica*, `10.1007/BF00283332`): S2 context (1) refers loosely to Pachl proving decidability for "rationale expressions" (referring to Pachl's 1987 channel-expressions / recognizable / cyclic results, not solving general `res-9-2`).
  - `[27] 2021` Kuske–Muscholl (*Handbook of Automata Theory*, *Communicating automata*): S2 contexts (2) — recognizable channels decidable.
  - `[31] 2004` Klarlund–Trefler (*AVoCS 2004*, *Regularity results for FIFO channels*): S2 context (1) — tractable scenarios since Pachl (`uwaterloo.ca` PDF returned `404`).
  - Remaining citations (`[3,5,8,9,11,12,13,14,16,18,19,22,23,28,29]`): timed channels, WSTS, Petri nets, web services, embedded protocols — none resolve `res-9-2`.
- **OpenCitations v2 (`doi:10.48550/arXiv.cs/0306121`):** `200`, `1` citation (`doi:10.4204/eptcs.378.4`, already checked above as `2304.06395`).

## 4. Multi-Registry & Code Sweeps (`#1171`, `#1486`, `#1507`)
- **arXiv (`tools/arxiv_fetch.py query`):**
  - `all:"rational channel property"` → `total_results: 1` (`cs/0306121v2` itself).
  - `all:"communicating finite state" AND all:rational` → `total_results: 1` (`cs/0306121v2` itself).
  - `all:"rational channel" AND all:deadlock` → `0`; `all:"recognizable channel" AND all:CFSM` → `0`; `all:"communicating finite state" AND all:"rational" AND all:"deadlock"` → `0`; `all:Pachl AND all:deadlock AND all:FIFO` → `0`; `all:"rational relation" AND all:"FIFO" AND all:deadlock` → `0`; `all:"communicating automata" AND all:"rational"` → `0`.
- **DataCite (`api.datacite.org/dois`):** `Pachl AND "communicating finite state"` → `200`, `total: 1` (`10.48550/arxiv.cs/0306121` itself). (`"rational channel property"` and `"cs/0306121"` timed out; disclosed.)
- **Zenodo (`zenodo.org/api/records`):** `200` on all 5 strict quoted queries (`"rational channel property"`, `"cs/0306121"`, `"0306121" AND Pachl`, `"Pachl" AND "CFSM"`, `"recognizable channel" AND "deadlock"`) → all `total: 0`.
- **HAL (`api.archives-ouvertes.fr/search/`):** `200` on all 4 queries → `"rational channel property"` `0`, `Pachl "communicating finite state"` `0`, `"cs/0306121"` `0`, `"recognizable channel property"` `1` (`docid: 1515242`, Babić–Rakamarić 2013, checked above).
- **HexagonMath (`hexagonmath.org/api/v1/works?limit=15&q=...`):** `200`, `n: 0`, `next_cursor: None` on all 4 queries (`0306121`, `Pachl`, `rational channel`, `CFSM deadlock`).
- **Palomar (`data.palomar-registry.org/api/v1/results?q=...`):** `200`, `entries: 0` on `0306121`, `Pachl`, `CFSM`; `6` entries on `rational channel` — all inspected (`000012` Sendov, `000047`/`000072` quantum channels, `2026-10-21-000021` totient kernel, `2026-10-13-000001` qubit cloning, `2026-08-13-000001` `teorth/sendov`), none related.
- **Figshare POST (`api.figshare.com/v2/articles/search`):** `200` — `0306121`: `0`; `Pachl communicating finite state`: `0`; `rational channel property`: `10` unrelated (chemistry/biology/urban/finance, top 5 inspected).
- **GitHub (unquoted `search/issues` & `search/repositories`):**
  - `issues?q=0306121`: `200`, `31` unrelated code/PR IDs.
  - `issues?q=Pachl+CFSM`: `200`, `1` (`facebookresearch/atlas-lean#11207`, closed roadmap PR adding 23 planned pages under `concurrent-systems-and-protocols/` incl. 13 CFSM pages; no proof claim).
  - `issues?q=rational+channel+property+Pachl`: `200`, `3` (top hit `atlas-lean#11207`; `atlas-lean#55108` inspected separately — open claim for Probability/InfoTheory/GameTheory/GraphTheory, unrelated).
  - `issues?q=res-9-2+CFSM`: `200`, `0`.
  - `issues?q=rational+channel+property+deadlock`: `200`, `542` (top 8 inspected — generic software/hardware issues, unrelated).
  - `repositories?q=0306121`: `200`, `0`; `repositories?q=rational+channel+CFSM`: `200`, `0`; `repositories?q=Pachl+CFSM`: `200`, `0` (retried after cooldown).
- **Web & World Research State (`WRS-P`, `#1486`):** 12+ `search_web` queries covering `"rational channel property"`, `cs/0306121` / `CS-82-12`, Pachl 1987 (*channel expressions*), Cécé–Finkel, Clemente–Herbreteau–Sutre, Di Giusto–Guizouarn–Lozes, Babić–Rakamarić, Klarlund–Trefler, Reif–Smolka, Kuske–Muscholl, `EPTCS 378`, `2020..2026`, `Brand–Zafiropulo`, `PCP`, and `"WRS-P"`. All confirm Open problem 9.2 remains open (no WRS-P or 2020–2026 resolution found; `rational channel` hits in 2020–2026 are quantum/wireless/Lightning payment channels).

## 5. Residuals / Undercovered Sources (for Gate 3)
1. **OpenAlex (`api.openalex.org/works`):** `HTTP 429` (shared IP daily budget exhausted; resets `~2026-12-23T04:40Z`). Re-check `W1614411949` (`filter=cites:`) after reset.
2. **CrossRef (`api.crossref.org/works`):** `HTTP 429` on all 3 queries; retry at Gate 3.
3. **Semantic Scholar `/paper/search`:** `HTTP 429` (used to search Pachl 1987 *channel expressions* and `CS-82-12` as separate entries from `cs/0306121`); retry at Gate 3 to double-check citations to `CS-82-12` / Pachl 1987 not merged into `CorpusId:3263860`.
4. **DataCite (`api.datacite.org/dois`):** 2 of 3 queries timed out (`"rational channel property"`, `"cs/0306121"`); `Pachl AND "communicating finite state"` succeeded (`total: 1`).
5. **Document fetch limits (not bypassed):** `HAL 1515242` (`Babić–Rakamarić 2013`) PDF URL returned 12KB HTML page; `arXiv 1209.0571` eprint returned `403`; `cs.uwaterloo.ca/~trefler/pubs/avocs04.pdf` returned `404`; paywalled Springer/Elsevier VoRs (`Reif–Smolka 1988`, `Kuske–Muscholl 2021`, `Cécé–Finkel 2005`).
6. **Non-covered:** `DBLP` (Anubis PoW, not bypassed); `isitsolved.com` `communicating finite state` entries 21–43 (top 20 inspected).
