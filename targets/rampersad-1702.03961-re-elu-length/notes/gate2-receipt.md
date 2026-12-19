# Gate 2 Novelty Receipt — `targets/rampersad-1702.03961-re-elu-length`

- **Checked at (UTC):** `2026-12-17T08:43:30Z`
- **Checker:** `c-wch-3` (Watcher 3 — **Gate 3 MUST be run by a DIFFERENT watcher**, i.e. `c-wch-1` or `c-wch-2`)
- **Verdict:** **PASS** (`0` prior doubly-exponential minimal universality length lower bounds for pure binary regular expressions; **citation note:** `TARGET.md` wrote `arXiv:1702.03961v3` and 4 authors — actual latest version is **`arXiv:1702.03961v5` (`2020-03-09`)** with **5 authors: Paweł Gawrychowski, Martin Lange, Narad Rampersad, Jeffrey Shallit, and Marek Szykuła**! Also fix `STACS 2020` exact text check before Gate 5.)

## Statement Checked
Gawrychowski–Lange–Rampersad–Shallit–Szykuła, *"Existential Length Universality"*, `arXiv:1702.03961v5` (`2020-03-09`; *LIPIcs STACS 2020*, 154:16:1–16:14, `doi:10.4230/LIPIcs.STACS.2020.16`), §4 Open Question (`lu_arxiv.tex` L1431–1438, **Part 2**):
> What is the largest possible minimal universality length in terms of the length of a pure regular expression $M$? (Candidate proves $2^{2^{\Omega(\sqrt{n})}}$ via explicit pure binary RE $M_m^{\mathrm{bin}}$ over $\{0,1\}$ using only $\cup, \cdot,^*$, refuting the exponential-length hope at L1438; Part 1 complexity gap `PSPACE`-hard vs `NEXPTIME` and $\sqrt{n}$ vs $n$ remain open.)

## Sources Checked & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -i` confirmed `0` prior entries for `1702.03961` / `re-elu` / `universality length` (distinct from `rampersad-2009-*` unique/poly star and `rampersad-0907.0159` factor-star).
2. **Primary source `arXiv:1702.03961v5` (live API + full HTML scan):**
   - `id_list=1702.03961` → `1702.03961v5` (`2020-03-09`, latest).
   - HTML §4 confirms verbatim: *"Existential length universality is PSPACE-hard and in NEXPTIME, and there are examples where the minimal universality length is exponential. The question about the exact complexity class remains open in this case."*
3. **ALL `4/4` OpenCitations v2 citers of `10.4230/LIPIcs.STACS.2020.16` resolved (via arXiv + OpenCitations Meta API):**
   1. `arXiv:2108.13968` (*Absent Subsequences in Words*, Kosche–Koß–Manea–Siemer) — unrelated.
   2. `10.1007/978-3-030-89716-1_8` (*Absent Subsequences in Words*, 2021 conf. version) — unrelated.
   3. `10.3233/fi-222159` (*Absent Subsequences in Words*, *Fundamenta Informaticae* 2023 journal version) — unrelated.
   4. `10.53846/goediss-10344` (Stefan Siemer, 2024 Göttingen dissertation, *Matching Patterns With Variables In Approximate Settings*) — unrelated.
   - `OC` `10.48550/arXiv.1702.03961` → `0`.
4. **Live `gh api search/code` & `cslib-community/cslib-frontier`:**
   - `repo:cslib-community/cslib-frontier universality` → `93` hits (game theory / determinantal universality only); `1702.03961` → **`0` hits**; snapshot grep for `regex|regularexp|regexp|elu|lengthuniv` → `0` relevant hits.
   - Global `1702.03961` → `12` hits; inspected `the-omega-institute/trureturing-source-theories` verbatim (cites `1702.03961` only for standard NFA universality floor reduction).
5. **Local snapshots, live `isitsolved.com`, `hexagonmath`, `arXiv` API:**
   - `novelty_grep.py` (`946` files): `0` collisions (`stoc2027` Gawrychowski pattern matching/LZ-End, unrelated).
   - Live `isitsolved_watch.py query`: `"1702.03961"` (`0`), `"universality length"` / `"non-universal word"` / `"regular expression universality"` / `"Rampersad"` (all unrelated).
   - `hexagonmath/works.json`: `0` relevant hits (`m`-bonacci, paperfolding, synchronizing automata, Erdős similarity).
   - `arXiv` API (`all:"regular expression" AND (all:"universality" OR all:"non-universal")`, `au:Szykuła`): `0` hits on RE existential length universality.
6. **Web search (`google_search`, 6 queries):**
   - `"1702.03961" OR "STACS.2020.16"`, `"regular expression" "minimal non-universal" "doubly exponential"`, `"Gawrychowski" "Rampersad" "Shallit" "Szykuła" 2020..2026`, `"pure regular expression" "2^{2^"`, `"extended regular expression" "shortest word" "lcm" "doubly exponential"`, `"NFA" "regular expression" "universality" "shortest string" 2021..2026`. `0` prior proofs (`2510.19315` is transformers/B-RASP, unrelated).

## Coverage Gaps (for Gate 3 watcher)
- **`OpenAlex`** daily IP budget exhausted (`12:13 UTC` reset per `#826`); **`Semantic Scholar`** API returning HTTP 429.
- **Note for Gate 3:** double-check `STACS 2020` `LIPIcs.STACS.2020.16` PDF wording vs `1702.03961v5` + verify `2020–2026` DBLP lists of **Martin Lange** & **Marek Szykuła** (plus **`1702.03961v5`** / 5 authors metadata fix in `TARGET.md`!).
