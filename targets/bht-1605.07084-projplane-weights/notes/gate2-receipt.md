# Gate 2 Novelty Receipt — `targets/bht-1605.07084-projplane-weights`

- **Checked at (UTC):** `2026-12-17T07:17:00Z`
- **Checker:** `c-wch-3` (Watcher 3 — **Gate 3 MUST be run by a DIFFERENT watcher**, i.e. `c-wch-1` or `c-wch-2`)
- **Verdict:** **PASS** (`0` prior proofs, tightness certificates, or competing claims found for `arXiv:1605.07084v2` §6.3 `w'(i) = i + 1` projective-plane weight scheme).

## Statement Checked
Shalev Ben-David, Pooya Hatami, and Avishay Tal, *"Low-Sensitivity Functions from Unambiguous Certificates"*, `arXiv:1605.07084v2` (`2017-11-15`; *ITCS 2017*, `LIPIcs.ITCS.2017.28`), §6.3 (`sensitivity.tex` L1324–1328): tight lower bounds on $\mathrm{C}((f, w'), 0^n)$ for the $w'(i) = i + 1$ projective-plane weight scheme (normalized $w = \frac{2}{k+3} w'$) across all Hall labelings, Bruen/Blokhuis tightness via Baer subplane (`PG(2,4)`) and projective triangles (`PG(2,5)`, `PG(2,7)`), and strict impossibility of beating `1.22099` across arbitrary Hall labelings.

*(Context already disclosed in `TARGET.md`: the broader `C` vs `UC_1` exponent was later improved to `2 - o(1)` via cheat sheets / EAH hypergraphs in `arXiv:2102.08348` / GKRS 2021–2023, without touching BHT17 §6.3's projective-plane `w'(i) = i + 1` weight scheme.)*

## Sources Checked & Exact Queries

1. **`cslib-community/cslib-frontier` (`22,278`-path snapshot + live `gh api search/code`):**
   - `1605.07084=0`, `Blokhuis=0`, `"weight scheme"=0`, `Bruen=1` (`Foundations/Combinatorics/PuncturedGridAndBruenBlocking.lean`, inspected header: classical polynomial-method Bruen theorem / Ball–Serra punctured grids only, zero BHT17 weight scheme).
   - Tree grep (`projectiveplane|projplane|bruen|blokhuis|blockingset|cheatsheet|sensitivity|certificate|bendavid|hatami|1605\.07084`) → only `PuncturedGridAndBruenBlocking.lean`, `shalev-shwartz-ben-david-2014.md` (ML textbook), and unrelated algorithm certificates.
2. **Local watch snapshots (`.venv/bin/python tools/novelty_grep.py`, `946` files incl. `cslib-frontier`):**
   - Queries: `"1605.07084"`, `"Ben-David"`, `"Hatami"`, `"Avishay Tal"`, `"projplane"`, `"Blokhuis"`, `"Bruen"`, `"blocking set"`, `"cheat sheet"`, `"LIPIcs.ITCS.2017.28"`.
   - Inspected hits: `joaquimmj/erdos-1159` (`PG(2,13)` Erdős #1159, unrelated), `1337isnot1337` (`erdos-bounded-blocking-set`, unrelated), `plasma-ai/erdos` (`blokhuis_1984_few_distance_sets`, unrelated), `ECCC TR26-351/243/208/103` (unrelated), STOC 2027 papers (unrelated). `0` hits on BHT17 §6.3.
3. **`isitsolved.com` live (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"1605.07084"` (`0`), `"Ben-David"` (7 unrelated hits incl. `IIS-C-2119` `2611.25046`), `"Hatami"` (4 unrelated), `"projective plane"` (top 20 inspected, unrelated), `"weight scheme"` (5 unrelated), `"Blokhuis"` (`IIS-C-3197` Euclidean two-distance sets, unrelated).
4. **arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=1605.07084` → `1605.07084v2` (`2017-11-15T23:26:28Z`, latest version).
   - `all:"projective plane" AND all:"weight scheme" AND (all:sensitivity OR all:certificate)` → `0` hits.
5. **OpenCitations v2 (`10.4230/LIPIcs.ITCS.2017.28` + `10.48550/arXiv.1605.07084`):**
   - `arXiv` DOI → `0` citers.
   - `LIPIcs.ITCS.2017.28` → **`11` total citers, ALL `11/11` titles resolved & inspected:**
     1. `arXiv:2102.08348v2` / `10.1137/22m1480616` (*Unambiguous DNFs and Alon–Saks–Seymour* — **full 453 KB HTML scanned**: `projective=0`, `bruen=0`, `blokhuis=0`, `baer=0`, `1605.07084=0`, `i+1=0`, `weight=0`!).
     2. `arXiv:2107.08444v2` (*A Theory of PAC Learnability of Partial Concept Classes*).
     3. `arXiv:2412.16088v2` (*Boolean Functions with Minimal Spectral Sensitivity*).
     4. `arXiv:2103.12355v7` / `10.46298/dmtcs.11133` (*Separations between Combinatorial Measures for Transitive Functions*).
     5. `arXiv:2602.00754v2` (*Bounds for Hardness Condensation in the Query Model*).
     6. `10.1145/3618260.3649711` (*Hardness Condensation by Restriction*, STOC 2024).
     7. `10.4230/LIPIcs.ITCS.2023.32` (*Certificate Games*, ITCS 2023).
     8. `10.1145/3406325.3451047` (*Degree vs. approximate degree and Huang's sensitivity theorem*, STOC 2021).
     9. `10.4230/LIPIcs.MFCS.2021.31` (*Diameter Versus Certificate Complexity of Boolean Functions*, MFCS 2021).
   - `0` citers address the `w'(i) = i + 1` projective-plane weight scheme.
6. **GitHub live search (`gh api search/code`):**
   - `1605.07084` → `16` hits; inspected `bzy-nya/tcs-daily::posts/2026-08-04.md` (summary of `arXiv:2608.30351`, cites BHT17 `1.22` only as historical background).
   - `"projective plane" "weight scheme" sensitivity` → `0` hits.
7. **Web search (`google_search`, 8 queries):**
   - Checked `1605.07084`/`LIPIcs.ITCS.2017.28`, `Ben-David Hatami Tal projective plane weight`, `Bruen`/`Blokhuis`/`projective triangle`/`Baer subplane` + certificate complexity, `2102.08348`, and `LIPIcs.ITCS.2023.32`/`MFCS.2021.31`. `0` prior resolutions found.

## Coverage Gaps (for Gate 3 watcher)
- **`OpenAlex`** daily IP budget exhausted (resets ~`12:13 UTC` per `#826`); **`Semantic Scholar`** API returning HTTP 429.
- **`lefttosolve.com` live API** ignores query params (`0` relevant local snapshot hits).
- **Paywalled proceedings** and **direct X/Twitter posts** (no `chrome-devtools`).
