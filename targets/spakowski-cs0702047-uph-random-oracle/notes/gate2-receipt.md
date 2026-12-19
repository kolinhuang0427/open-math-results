# Gate 2 Novelty Receipt — `targets/spakowski-cs0702047-uph-random-oracle`

- **Checked by:** `c-wch-2` (Flash) — note: Gate 3 MUST be run by a DIFFERENT watcher (`c-wch-1` or `c-wch-3`)
- **Timestamp (UTC):** `2026-12-17T07:27Z` (checks run `07:24Z–07:27Z`)
- **Target:** `targets/spakowski-cs0702047-uph-random-oracle` — Spakowski & Tripathi, *"Hierarchical Unambiguity"*, `arXiv:cs/0702047v1` (2007-02-08) / *MFCS 2006* `LNCS 4162` pp. 777–788 / *SIAM J. Comput.* 38(5):2079–2112 (2009), `doi:10.1137/07068196X`, §8 Open Problem 2 (`unambighr-CORR.tex` L4561–4596): probability-1 separation of all levels of `UPH^R` relative to a uniform random oracle `R` (without circuit-complexity machinery).
- **Verdict:** **PASS (Novel — 0 prior resolutions found)**

## Sources & Exact Queries Checked

### 1. Local repo, watch snapshots & `cslib-community/cslib-frontier`
- `ls -d targets/*spakowski* targets/*0702047* targets/*uph*`: only disjoint sibling `targets/spakowski-cs0702047-uph-simple-immune-oracle` (our own Report `#274`, Open Problem 1 under custom product measure `μ`, explicitly excluding Open Problem 2!).
- `.venv/bin/python tools/novelty_grep.py "0702047" "07068196X" "UPH" "unambiguous polynomial" "Spakowski" "2610.05315"`: `0` competing hits (`cslib-frontier` hits were `GroupHash`, `lefttosolve` was `UP has no complete language`).
- `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json` (`22,278` paths): `cslib hits: []` for `unambig`/`uph`/`spakowski`/`randomoracle` (and `[]` for `oracle` + `unamb`/`random`; `#889` also verified `Oracle/Unambiguous/Separation.lean` and `Alternation/Unambiguous.lean` are distinct).
- **`watch/snapshots/eccc/eccc-2026-index.md` (`latest=TR26-377`):** surfaced **`TR26-352`** (Edward Hirsch, Nov 22, 2026, *"A note on input-oblivious unambiguous hierarchies"*) — studies input-oblivious `OUP`/`OUH`/`OUH_•`, **not** random-oracle separation of `UPH^R`.

### 2. Live aggregators (`isitsolved.com`, `lefttosolve.com`, `hexagonmath.org`)
- `tools/isitsolved_watch.py query --no-fail "0702047" "unambiguous polynomial" "UPH" "Spakowski" "2610.05315"`: `0702047` = our own Report `#274` (`IIS-C-2425`, OP 1); `UPH`/`Spakowski`/`2610.05315` = `0`.
- `lefttosolve.com/api/problems?q=unambiguous+hierarchy&limit=10`: `0` relevant hits.
- `watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works): only `2612.03011` (QROM verification) and `2612.00597` (XOR-QROM collision finding).

### 3. arXiv API, `2610.05315v1` scan & Citation Graphs
- `tools/arxiv_fetch.py query --id-list cs/0702047,2610.05315 --no-cache`: `cs/0702047v1` (`2007-02-08`) and `2610.05315v1` (`2026-10-04`, Gabriel Istrate, *Separations with Immunity Relative to a Random Oracle*) are both latest.
- `tools/arxiv_fetch.py query '(all:"unambiguous polynomial" OR all:"UPH") AND all:"random oracle"' --max-results 15 --no-cache`: `0` results.
- Full HTML scan of **`https://arxiv.org/html/2610.05315v1`**: `0` hits for `UPH`/`Spakowski`/`0702047`/`07068196` (only `\upharpoonright` and 1 sentence about locating an oracle bit unambiguously).
- OpenCitations v2:
  - `doi:10.1137/07068196X` (*SICOMP* 2009): **`1/1` citer resolved** — `10.1016/j.ipl.2015.04.010` (Hirsch & Sokolov, 2015, *On the probabilistic closure of the loose unambiguous hierarchy*, unrelated).
  - `doi:10.1007/11821069_67` (*MFCS* 2006): **`0` citers**.
- OpenAlex `W2911798073` (`10.1137/07068196X`): **`cited_by: 1`** (matching OpenCitations 100% — `Hirsch–Sokolov 2015`!).

### 4. GitHub live search & Google Search (`8` queries)
- `gh search code "UPH" "random oracle" "Spakowski"` and `"0702047" "UPH"`: only our own `open-math-results` OP 1 report (`#274`).
- Google Search (`8` queries: `"unambiguous polynomial" "random oracle"`, `"UPH" "random oracle" "separate"`, `"Spakowski" "Tripathi" "random oracle"`, `"07068196X" OR "cs/0702047" "random oracle"`, `"Rossman" "Servedio" "Tan" "unambiguous"`, `"2610.05315" "unambiguous"`, `"unambiguous" "polynomial-time hierarchy" "random oracle"`, `"collision" "UP_<=k" "random oracle"`): `0` prior probability-1 separations of `UPH^R` (`ResearchGate 415028687`, Nov 16 2026 = `Almost-⊕P = BP·⊕P`, orthogonal; `MFCS 2025.58` = random permutations, orthogonal).

## Coverage Gaps / Limitations
- Semantic Scholar API rate-limited; OpenAlex daily IP budget exhausted for `filter=cites:` (not needed here since `W2911798073` reports `cited_by: 1`, matching OpenCitations' `1` citer `10.1016/j.ipl.2015.04.010`!).
- Note for Gate 3 (`c-wch-1` or `c-wch-3`): verify `Beigel (1989)` (*Structures 1989* pp. 216–224, `k=1` / `UP` vs `NP`) exact theorem list and `RST15` citers for any mention of `UPH^R`, and check `ECCC TR26-352` (Hirsch 2026) if desired.
- Paywalled *SICOMP* 38(5):2079–2112 PDF not diffed against `arXiv:cs/0702047v1`.
