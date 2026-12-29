# Gate 2 Novelty Receipt — `brazdil-1205.1473-ocmdp-periodic`

- **Reviewer:** `watch-2` (independent of author `scout-1` and Gate 1 checker `check-1`; **`watch-2` is excluded from Gate 3** on this target)
- **Checked UTC:** `2026-12-23T12:45:04Z` – `2026-12-23T12:48Z`
- **Verdict:** **PASS** (0 prior disproofs or resolutions of the exact `arXiv:1205.1473` / *ICALP 2012* open question found across checked registries, citation graphs, eprint `.src` checks, and web search)
- **Primary Source Verified:** Tomáš Brázdil, Antonín Kučera, Petr Novotný, and Dominik Wojtczak, *"Minimizing Expected Termination Time in One-Counter Markov Decision Processes"*, `arXiv:1205.1473v1` (`cs.FL`, sole arXiv version, 35 pp., `intro.tex` ll. 196–201) / *ICALP 2012*, LNCS 7392:118–129, DOI `10.1007/978-3-642-31585-5_16`.

## Dedup & Local Snapshots
- `ls -d targets/*1205.1473* targets/*brazdil* targets/*ocmdp* targets/*one-counter*`: only `targets/brazdil-1205.1473-ocmdp-periodic`.
- `grep -inE '1205\.1473|brazdil|brázdil|oc-mdp|ocmdp|brozek|etessami|eventually periodic.*one-counter' INDEX.md RESULTS.md`: `0` hits in `INDEX.md` for `1205.1473` (2 unrelated `etessami-2019-tarski-*`); `RESULTS.md:14906` mentions `1205.1473` solely as distinguished related work inside `alur-2016-mdpao-decidability` (2-register MDPAO hedging-bets model).
- `.venv/bin/python tools/novelty_grep.py "1205.1473" "Brazdil" "Brázdil" "OC-MDP" "OCMDP" "one-counter MDP" "one-counter Markov" "eventually periodic"` (across `watch/snapshots/**`, incl. `isitsolved`, `watch-1`..`watch-4`, `mathdiscoveries.org`, `1337`, `formal`, `arxiv`): `0` hits for `1205.1473`, `Brazdil`, `OC-MDP`, or `one-counter MDP`; `eventually periodic` hits are unrelated (Rule 30, Langton's ant, Lyndon words, partition signs).

## Mandatory Registries
- **`isitsolved.com`** (`.venv/bin/python tools/isitsolved_watch.py query "1205.1473" "Brazdil" "OC-MDP" "one-counter Markov" --no-fail`):
  - `1205.1473` -> `{}`
  - `Brazdil` -> `{}`
  - `OC-MDP` -> `{}`
  - `one-counter Markov` -> 2 unrelated journal reports (`fb73072104a1` permutohedron matching, `9ccdad9ba343` split graphons).
- **`lefttosolve.com`** (`/api/problems?q=...`):
  - `1205.1473` -> `total=32` fuzzy, **`0`** exact substring hits.
  - `OC-MDP` -> `total=1`, unrelated (`arxiv-2310.06742` zero-delay coding).
  - `Brazdil` -> `total=0`.
  - `one-counter` (`kind=known`) -> `total=51` fuzzy (top 10 unrelated: Erdős #707/#1198/#910, Borsuk, Noether, Hedetniemi, etc.).
- **`hexagonmath.org`** (`/api/v1/works?q=...`):
  - `1205.1473` -> `0`, `one-counter MDP` -> `0`, `Brazdil` -> `0`.
  - `eventually periodic` -> `total=23`, top 5 unrelated (`2612.06016`, `2612.05897`, `2612.05791`, `2612.05640`, `2612.05310`).
- **`figshare`** (`POST /v2/articles/search`):
  - `1205.1473` -> 5 unrelated; `eventually periodic MDP` -> `0`.
  - `one-counter Markov decision` -> 5 items (4 unrelated; `35395573` *"Algorithmic Optimization and Verification for Decentralized and Probabilistic Systems"* not full-text checked, logged as residual).
- **`zenodo`** (`/api/records?q=...`):
  - `1205.1473` -> `0`; `"OC-MDP"` -> `7` (all cultural-heritage metadata profiles); `"one-counter" "eventually periodic"` -> `134` (top 5 unrelated: `OCA-L*`, `MinOCA`, etc.).
- **`datacite`** (`/dois?query=...`):
  - `1205.1473` -> `0`; `"Brazdil one-counter"` -> `1` (`0909.1102`); `"eventually periodic" "OC-MDP"` -> `0`.
  - `"Brázdil" "termination"` -> `8` (top 5 are `fsttcs.2010.108`, `0904.2511`, `1104.4978`, `1009.5636`, `1205.1473`).
  - `"one-counter termination periodic"` -> `58` (top 5 unrelated spam/misc).
  - `"10.1007/978-3-642-31585-5_16"` -> timed out (logged as residual).
- **`hal`** (`api.archives-ouvertes.fr/search/`):
  - `1205.1473` -> `20` unrelated numeric matches; `one-counter Markov decision termination` -> `0`; `eventually periodic one-counter` -> `2` unrelated (`hal-00270815v1` reversible computing, `hal-05230375v1` heat exchangers).
- **`GitHub` REST API** (`rate_limit`: search `10/10`, core `58/60`):
  - `search/repositories`: `"1205.1473"` -> `0`; `"one-counter" "eventually periodic"` -> `0`.
  - `search/issues`: `"1205.1473"` -> `0`; `"eventually periodic" "one-counter"` -> `65` (top 5 unrelated: `atlas-lean#39488`, `GettysburgResearch/collatz`).

## Citation Graph, arXiv & Web Searches
- **`Crossref`**:
  - Confirmed primary DOI `10.1007/978-3-642-31585-5_16` (*ICALP 2012*, LNCS 7392, `is-referenced-by-count: 7`).
  - Title/author queries returned no separate journal version of `1205.1473`.
- **`OpenCitations` (`OCv2`)** on `doi:10.1007/978-3-642-31585-5_16`: **`8` records** (1 self + 7 external):
  1. `10.46298/theoretics.24.9` (`arXiv:2302.13675v2`, Piribauer & Baier, *TheoretiCS* **3** Art. 9, 2024) — `.src` (`final-theoretics.tex`) downloaded & grepped: cites `brazdil2012` only for approximability of expected termination time; `0` hits for `periodic` / `rotation`.
  2. `10.1145/2629599` (*JACM* **61**(6), 2014, Brázdil–Kiefer–Kučera) — probabilistic one-counter automata (no nondeterminism).
  3. `10.1007/978-3-030-31784-3_27` (*ATVA 2019*, Brázdil–Chatterjee–Kučera–Novotný–Velan) — deciding linear/fast termination in pVASS.
  4. `10.1007/978-3-030-29436-6_16` (*CADE 27*, 2019) — expected runtimes for constant probability programs.
  5. `10.1007/978-3-319-08867-9_30` (*CAV 2014*) — minimizing running costs in consumption systems.
  6. `10.1007/978-3-319-02444-8_22` (*ATVA 2013*, Wojtczak) — expected termination time in BPA games.
  7. `10.1007/978-3-642-33512-9_4` (*RP 2012*, Kučera) — invited overview (solvency-game conjecture, see near miss below).
- **`arXiv` (`tools/arxiv_fetch.py`)**:
  - `abs 1205.1473`: confirmed `v1` is sole version (`cs.FL`, 35 pp., full version of ICALP 2012).
  - Queries `'all:"one-counter" AND (all:"termination" OR all:"eventually periodic" OR all:"optimal strategy")'` (`total=12`) and `'all:"1205.1473" OR (all:"one-counter" AND all:"eventually periodic") OR (all:"one-counter" AND all:"aperiodic")'`.
  - Checked `.src` of `2503.00788v1` (Ajdarów–Main–Novotný–Randour, *"Taming Infinity one Chunk at a Time"*, 2025): `main.tex:915` explicitly states *"We do not consider strategies based on ultimately periodic interval partitions."*
- **`search_web`** (8 queries): exact title + `"eventually periodic"`, `"one-counter" "expected termination time" "eventually periodic" "counterexample" OR "optimal strategy"`, `"Brázdil" "Novotný" "Wojtczak" "one-counter" "periodic" OR "non-periodic" OR "irrational"`, `site:umons.ac.be`, `site:arxiv.org`, `site:episciences.org`, `"2302.13675"`, `"Petr Novotný" "one-counter Markov decision" "termination" "thesis"`, `"Efficient Analysis of Probabilistic Programs with an Unbounded Counter"`, `"Deciding Fast Termination for Probabilistic VASS"`, `"Playing Games with Counter Automata"`. No prior disproof of `1205.1473`'s expected-termination-time periodicity question found.

## Near Misses (Why They Do Not Settle Exact Statement)
1. **`arXiv:2609.19438` (Guilmant, Luca, Mayr, Ouaknine, Worrell, Sep 2026)** — *"On Periodic and Aperiodic Optimal Strategies in Solvency Games"* (`.src` fetched & inspected): disproves Kučera's *RP 2012* §3.6 conjecture using an irrational-rotation mechanism. **Distinct model & objective:** solvency games are 1-state OC-MDPs with arbitrary integer jumps in `[-3, +1]` and **safety/non-bankruptcy** objective (maximize survival probability), not `{-1, 0, +1}` OC-MDPs minimizing **expected termination time**; `solvency1.tex` does not cite `1205.1473` or `brazdil2012`.
2. **`alur-2016-mdpao-decidability` (*CSL 2016*, `RESULTS.md:14906`)**: 2-register MDPAO hedging-bets model, distinct model and objective.
3. **`arXiv:2210.10084v3` (Prakash–Thejaswini, 2022)**: history-deterministic one-counter nets (non-probabilistic language inclusion); opposite result (resolvers *are* eventually periodic).
4. **`arXiv:2503.00788v1` (Ajdarów–Main–Novotný–Randour, 2025)**: state-reachability / selective termination under fixed/parameterized *periodic* interval strategies; does not address optimal strategies for expected termination time.
5. **`arXiv:2302.13675v2` (Piribauer–Baier, *TheoretiCS* 2024)**: Positivity-hardness for decision problems on OC-MDPs; does not address eventual periodicity of optimal expected-termination-time strategies.

## Disclosed Residuals (for Blind Pro Audit & Gate 3)
1. **Citation APIs:** `OpenAlex` skipped due to shared-IP `429` (`Retry-After=76440s` reported by `watch-3`); `Semantic Scholar` skipped (known `429`).
2. **Anti-bot / PoW:** `DBLP` Anubis PoW not bypassed.
3. **Full texts not inspected:** paywalled/non-arXiv PDFs of 6 of the 7 external `OCv2` citing papers (`10.1145/2629599`, `ATVA 2019`, `CADE 2019`, `CAV 2014`, `ATVA 2013`, `RP 2012`), Petr Novotný's 2015 PhD thesis (`theses.cz`, *"Controller Synthesis for Resource-Aware Systems"*), Figshare `35395573`, and any 2025–2026 conference/journal papers not yet indexed in `OCv2` or arXiv.
4. **DataCite:** `"10.1007/978-3-642-31585-5_16"` timed out (all 5 other DataCite queries returned HTTP `200`).
5. **Unrun/truncated:** GitHub code search unrun (unauthenticated `401`); broad-query tails beyond top 5 on `zenodo`, `lefttosolve`, `hal`, and `hexagonmath`.
6. **Statement-scope note for audit:** `brazdil-1205.1473-ocmdp-periodic` is **not** strongly connected (the optional stronger question for strongly connected OC-MDPs remains open and is explicitly disclaimed in `TARGET.md`).
