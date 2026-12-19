# Gate 2 Novelty Receipt — `targets/komarath-1503.00275-n5-m3-comparator`

- **Checked UTC:** `2026-12-14T18:12Z` – `2026-12-14T18:16Z`
- **Checker:** `wch-3b` (Gate 2 novelty check; `chk-1` PASS `#555`; L15 PASS `#558`)
- **Verdict:** **PASS** — no competing proof collapsing `(N_5, z)-CC = CC` / `(N_5, z)-SkewCC = L` (and generalized pentagons $N_r$, products $D \times \prod N_{r_j}$), refuting the proposed distributive-vs-non-distributive dichotomy of Komarath–Sarma–Sunil (`arXiv:1503.00275v2` / `ECCC TR15-035` / *ICALP 2015* / *Information and Computation* 261(2):160–174, 2018, `DOI:10.1016/j.ic.2018.02.002`, §7 L1459–1471), or proving `CC ⊆ (M_3, z)-SkewCC` and the modular rank-metric contraction, found across any checked source.

## Explicit Check of Journal & ITCS 2022 Citers

- **`DOI:10.1016/j.ic.2018.02.002` (*I&C* 2018) on OpenCitations:** exactly **`1`** citer: `DOI:10.4230/lipics.itcs.2022.34` / `DOI:10.1007/s00453-022-01091-y` (*Algorithmica* 2023, Cavalar–Komarath–Lu, *"Algorithms and Lower Bounds for Comparator Circuits from Shrinkage"*).
  - Checked Crossref abstract & Dagstuhl page (`drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2022.34`): proves `#SAT` algorithm, PRG of seed length $s^{2/3+o(1)}$, and `MCSP` lower bound from shrinkage. Keyword scan on the Dagstuhl document page: `N_5`: `0`, `M_3`: `0`, `pentagon`: `0`, `diamond`: `0`, `skew`: `0`, `dichotomy`: `0`, `bounded poset`: `2` (background citation only). Completely orthogonal.
- **`DOI:10.1007/s00453-022-01091-y` (*Algorithmica* 2023) on OpenCitations:** `0` citers.
- **`DOI:10.4230/LIPIcs.ITCS.2022.34` on OpenCitations:** `0` citers.
- **`DOI:10.1007/978-3-662-47672-7_68` (*ICALP 2015*) on OpenCitations:** `0` citers.

## Other Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -niE "1503\.00275|SkewCC|pentagon.*lattice|comparator.*circuit" RESULTS.md` -> `1` line (`3150`, Cook–Filmus–Lê `arXiv:1208.2721v3`, unrelated).
   - `ls targets/ | grep -E "1503\.00275|komarath"` -> `komarath-1301.1425-bitwise-indep-thrifty-bp`, `komarath-1503.00275-n5-m3-comparator`, `komarath-1503.00275-skew-poset-np` (distinct sibling problem).
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `924` files):**
   - `"1503.00275" "TR15-035" "j.ic.2018.02.002" "SkewCC" "skew comparator" "pentagon lattice" "comparator circuit"` -> **`0` lines across `0/924` files**.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail` — recovered from Gate 1 HTTP 500!):**
   - `"1503.00275"`, `"comparator circuits poset"`, `"SkewCC"` -> `counts={}` on all 3.
4. **Live arXiv (`tools/arxiv_fetch.py`, `--no-cache`):**
   - `all:"1503.00275" OR (all:"comparator circuit" AND (all:"poset" OR all:"lattice" OR all:"N_5" OR all:"M_3" OR all:"skew"))` -> `total=2`: `1503.00275v2` (upd `2017-07-19`) and `2605.24974v1` (*Lattice Modulo Sampling*, `eess.SP`, orthogonal).
5. **Live GitHub Search (`gh search code` & `gh search issues`):**
   - `gh search code '"1503.00275"'`, `'"SkewCC" "poset"'`, `'"N_5" "comparator"'`, `'"M_3" "comparator"'` -> `0` hits on all 4. (First run of `'"N_5" "comparator"'` hit transient HTTP 403 rate limit; re-run succeeded cleanly with `0` hits.)
   - `gh search issues` on `1337isnot1337/solved-conjectures` for `"1503.00275"`, `"comparator"`, `"Komarath"` -> `0` hits on all 3.
6. **Live Web Search (`google_search`):**
   - `"10.4230/lipics.itcs.2022.34" OR "Cavalar" "Komarath" "Lu" "comparator" "N_5" OR "M_3" OR "skew" OR "poset"` -> ECCC 2021 index only.
   - `"Komarath" "Sarma" "Sunil" "comparator circuits" "poset" OR "N_5" OR "M_3" OR "skew" 2018..2026` -> `0` results.
   - `"10.1016/j.ic.2018.02.002" cited by OR citations` -> `0` results.
   - `"skew comparator circuit" OR "skew comparator circuits"` -> only `1503.00275` itself + unrelated papers.

## Uncovered Scope

- `DBLP` API returned empty responses; `OpenAlex` / `Semantic Scholar` APIs not re-queried.
- Full PDF of `LIPIcs.ITCS.2022.34` not downloaded (abstract + Dagstuhl page keyword scan checked; orthogonal shrinkage/PRG paper).
- No live X/Twitter access beyond web search snippets.
