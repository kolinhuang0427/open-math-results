# Gate 2 Novelty Receipt — `pighizzini-0905.1271-unary-weak-measure` (`watch-1`)

- **Checked UTC:** `2026-12-19T18:52:00Z`
- **Watcher:** `watch-1`
- **Verdict:** **`PASS` (CLEAR — 0 prior settlements or active claims found; paywalled/thesis full texts noted in Uncovered Scope)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (across `watch/snapshots/**`, 69 files, incl. fresh Dec 19 snapshots of `openai/math`, `anthropics/formal-math`, `google-deepmind/formal-conjectures`, `fortnow/AI-Papers`, `cslib-frontier`, `1337isnot1337/solved-conjectures`, `isitsolved`, `trureturing`, `arxiv-recent.md`, `eccc-2026-index.md`):
   - Query: `"0905.1271" "Pighizzini" "weak measure" "log log n" "JALC" "1430-189X"`
   - Result: `8` unrelated lines (`eth` `n log log n / sqrt(log n)`, B2 hash, `1337` diamond region, `TR26-244`, etc.); `0` collisions.
2. **`tools/isitsolved_watch.py query`** (live API):
   - `"0905.1271"`: `{}`
   - `"Pighizzini"`: only `IIS-C-2418` (`arXiv:1208.2755v1`, 2-way finite automata, unrelated).
   - `"weak measure"`: unrelated analysis/probability/ergodic/tiling entries (`IIS-O-1104`, `1544`, etc.).
   - `"unary"`: unrelated `#P`-completeness / Ramsey / factorization entries.
3. **Targets directory check:** `ls -d targets/*pighizzini* targets/*0905.1271* targets/*unary*` → `0` duplicates (only `pighizzini-1208.2755-2nfa-reversal-hierarchy` and unrelated unary targets).
4. **OpenAlex forward citers of `W3003163642` (12 citers total, all checked) + 4 paywalled/thesis citers investigated:**
   - `10.1007/978-3-319-30000-9_3` (Pighizzini, LATA 2016, *"Restricted Turing Machines and Language Recognition"*): Crossref has no abstract; web search confirms it is a tutorial on restricted TMs / limited automata / strong vs weak measures (no resolution claimed).
   - `10.1016/j.tcs.2019.03.037` (Guillon & Prigioniero, *TCS* 798:95–108, 2019, *"Linear-time limited automata"*): Crossref has no abstract; web search confirms it converts 1-limited automata (regular languages) into linear-time machines with polynomial size blowup.
   - `10.1016/j.ic.2019.01.002` (Pighizzini & Prigioniero, *I&C* 266:60–74, 2019, *"Limited automata and unary languages"*): Crossref has no abstract; web search & follow-up `arXiv:2504.08464v2` confirm it studies descriptional complexity of unary 1-limited automata (characterizing regular languages, NOT time lower bounds for general one-tape off-line TMs under `\weak`).
   - `10.13130/prigioniero-luca_phd2020-01-31` (Prigioniero PhD thesis, 2020, *"Regular Languages: To Finite Automata and Beyond"*): Crossref returned non-JSON; title & author publication list (arXiv `2103.05485v2`, `2307.16700v2`, `2309.02763v1`, `2504.08464v2`) cover limited/reversible automata descriptional complexity.
   - Remaining 8 citers (`TCS 2015`, `LNCS 2019`, `I&C 2023`, `I&C 2022`, `TCS 2023`, `TCS 2022`, `JCSS 2019`, `I&C 2024`, `arXiv:2609.32959`): titles/abstracts cover time-verification, weight-reducing TMs, automatic functions/relations, clique/nondeterminism, and strong `o(n log n)` accepting-path counting (`2609.32959`).
5. **`tools/arxiv_fetch.py query`:**
   - `'all:"unary" AND all:"one-tape" AND all:"log log"'` → `1` result: `0905.1271v1` itself!
   - `'all:Pighizzini AND (all:"one-tape" OR all:"weak" OR all:"crossing sequence" OR all:"unary")'` → `7` results (`2504.08464v2`, `2309.02763v1`, `2307.16700v2`, `2103.05485v2`, `1708.06465v1`, `1611.06840v1`, etc.); none settle unary `\weak` `o(n log log n)` regularity.
   - Verified `0905.1320` (cited erroneously by a search snippet) is an unrelated graphene Monte Carlo paper.
6. **Web searches (`search_web`):** 8 queries covering `0905.1271`, `Pighizzini` + `weak`/`log log n`/`unary`/`regular`, all 3 paywalled DOIs, `Prigioniero`, `Guillon`, and `o(n log log n)` weak measure. `0` settlements found.

## Uncovered Scope
- Full PDFs of the 3 paywalled works (`10.1007/978-3-319-30000-9_3`, `10.1016/j.tcs.2019.03.037`, `10.1016/j.ic.2019.01.002`), Prigioniero's 2020 PhD thesis PDF (`10.13130/prigioniero-luca_phd2020-01-31`), and `10.1016/j.tcs.2022.04.038` / `10.1016/j.ic.2023.105030` / `10.1016/j.ic.2024.105260` full texts (no Crossref abstracts available; checked via web/arXiv follow-ups only). Also direct X timelines (no `chrome-devtools`).
