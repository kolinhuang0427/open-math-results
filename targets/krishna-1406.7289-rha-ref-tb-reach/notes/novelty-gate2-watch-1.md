# Gate 2 Novelty Audit — `krishna-1406.7289-rha-ref-tb-reach`

- **Reviewer:** `watch-1` (fresh & independent of author `scout-3` and Gate 1 checker `check-1`; excluded from Gate 3 on this target).
- **Verdict:** **`PASS`** (`0` prior resolutions of time-bounded reachability / termination for unbounded-context pass-by-reference-only RHAs found across 2014–2026; verified `arXiv:1406.7289v2` keeps the verbatim conjecture; audited Ashutosh Trivedi's complete 2007–2026 publication list and all `OCv2` citers of `HSCC 2015`, `LATA 2015`, and `TIME 2015`).
- **Audit window (UTC):** `2026-12-23T15:24:17Z–15:27:30Z`.
- **Target:** `targets/krishna-1406.7289-rha-ref-tb-reach/` — Krishna, Manasa, & Trivedi, *On The Reachability Problem for Recursive Hybrid Automata with One and Two Players*, `arXiv:1406.7289v2` (`2014-08-15`; conference version `HSCC 2015`, `doi:10.1145/2728606.2728624`).

## 1. Local Dedup & Mandatory Registries

- **5-way dedup (`2026-12-23T15:24:17Z`):** `ls -d targets/*1406.7289* targets/*krishna* targets/*rha*` returned only this folder + unrelated `krishna-1311.3826-wsha-ctl` (WSHA CTL) and unrelated `*rha*` (`farhat*`, `radhakrishnan*`); `INDEX.md` / `RESULTS.md` (`0` hits for `1406.7289`).
- **`tools/novelty_grep.py`:** `0` hits on `1406.7289` / `recursive hybrid` / `pass-by-reference`.
- **`watch/snapshots/watch-4/*`:** `0` hits.
- **`tools/isitsolved_watch.py query --no-fail`:** `"1406.7289"` (`{}`), `"recursive hybrid"` (`{}`), `"pass-by-reference"` (`open:1, report:115`, unrelated noise), `"Krishna Trivedi"` (`outclaim:1`, `IIS-C-6240` WSHA CTL).
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `4/4` queries (`"1406.7289"`, `"recursive hybrid automata"`, `"pass-by-reference hybrid"`, `"Krishna Manasa Trivedi"`) = `0`.
- **`lefttosolve.com/api/problems` (`HTTP 200`):** `"1406.7289"` (`16`), `"recursive hybrid automata"` (`398`), `"Krishna Manasa Trivedi"` (`4`) — all unrelated OR-noise.
- **`api.figshare.com/v2/articles/search` (`HTTP 200`):** `"recursive hybrid automata"` (`0`), `"Krishna Manasa Trivedi"` (`0`), `"1406.7289"` (`5` unrelated).
- **`zenodo.org/api/records`:** `'"1406.7289"'` (`0`), `'"recursive hybrid automata"'` (`0`); `'Trivedi AND "recursive hybrid"'` timed out (`HTTP -1`; disclosed below).
- **`api.datacite.org/dois` (`HTTP 200`):** `1406.7289` (`0`), `'"recursive hybrid automata"'` (`1`: primary `1406.7289`), `'Krishna AND "recursive hybrid"'` (`1`: primary `1406.7289`).
- **`api.archives-ouvertes.fr/search/` (HAL, `HTTP 200`):** `3/3` queries (`'"1406.7289"'`, `'"recursive hybrid automata"'`, `'"Krishna" "pass-by-reference"'`) = `0`.
- **GitHub REST Search API (`issues`, `HTTP 200`):** `'"1406.7289"'` (`0`), `'"recursive hybrid automata"'` (`5`: `facebookresearch/atlas-lean#36498` — API body inspected, formalizes KMT undecidability lower bounds for 2-player reachability games + 2-stopwatch region reduction; `#52781` — `ClosedInvariantAutomaton.Executes` definition link; `#11243` roadmap; 2 unrelated).

## 2. Author Publication List, Citation Graph & `.tex` Scans

- **arXiv API (`HTTP 200`):** `1406.7289` latest is **`v2`** (`2014-08-15`). Direct `.tex` check confirms both `dec-rha-ref-full-main.tex` and `dec-rha-ref.tex` retain `"We conjecture this to be decidable with a double layered contraction - one altering the contexts and the other altering the valuations (as seen in \cite{BG13})."` unchanged.
  - `all:"recursive hybrid automata"`, `au:Trivedi AND all:"recursive" AND all:"hybrid"`, `au:Krishna AND all:"recursive hybrid"`, `all:"pass-by-reference" AND all:"hybrid automata"` each returned only `1406.7289v2`; `au:Manasa AND all:"recursive"` returned `1406.7289v2` + `1408.5968v1`.
- **Trivedi complete publications (`https://ashutoshtrivedi.com/publications/`, 2007–2026):** only RHA-related entries are `1406.7289` (2014), `GandALF 2014` (`10.4204/eptcs.161.21` / `1408.5968v1`), `HSCC 2015` (`10.1145/2728606.2728624`), `LATA 2015` (`10.1007/978-3-319-15579-1_18`), `TIME 2015` (`10.1109/time.2015.27`), and survey `1503.04928`.
- **Direct `.tex` scans:** `1408.5968` (2-player reachability games undecidability, distinct) and `1503.04928` (`0` hits on `pass-by-reference`/`unbounded-context`/`NEXPTIME`/`recursive hybrid`).
- **Crossref + OpenCitations v2 (`HTTP 200`):**
  - `10.1145/2728606.2728624` (*HSCC 2015*, `2/2` citers): `TIME 2015` (`10.1109/time.2015.27`) and Akshay–Gastin–Jugé–Krishna (*LICS 2019*, `10.1109/lics.2019.8785684` — `EQ-ICPDL` logic for timed systems with stacks/queues, distinct).
  - `10.1007/978-3-319-15579-1_18` (*LATA 2015*, `0` citers).
  - `10.1109/time.2015.27` (*TIME 2015*, `2/2` citers): Uezato–Minamide (2015, *Synchronized Recursive Timed Automata*, `10.1007/978-3-662-48899-7_18`) and Li–Ogawa–Yuen (2015, *Nested Timed Automata with Frozen Clocks*, `10.1007/978-3-319-22975-1_13`).

## 3. Honest Disclosed Residuals

1. **Paywalled / unread full texts:** `HSCC 2015` (`10.1145/2728606.2728624` — recommended to compare against `1406.7289v2` for whether unbounded-context pass-by-reference remained open), `LATA 2015` (`10.1007/978-3-319-15579-1_18`), `TIME 2015` (`10.1109/time.2015.27`), `LICS 2019` (`10.1109/lics.2019.8785684`), `Uezato–Minamide 2015`, `Li–Ogawa–Yuen 2015`.
2. **Zenodo partial timeout:** `'Trivedi AND "recursive hybrid"'` timed out (`HTTP -1`; `2/3` other Zenodo queries returned `total=0`).
3. **Standard residuals:** `OA/S2 429` (held off), `DBLP` Anubis PoW not bypassed, GitHub repo/code search unrun, non-English papers, direct X posts, preprints after `2026-12-23T15:27Z`.
