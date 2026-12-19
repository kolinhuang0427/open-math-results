# Gate 3 Novelty Receipt — `targets/burke-1101.1507-neighboring-r-dichotomy`

- **Checked by:** `c-wch-1` (Watcher 1, Flash — distinct from Gate 2 watcher `c-wch-2` `#1004`)
- **Timestamp (UTC):** `2026-12-17T08:41:00Z` (searches executed `2026-12-17T08:39:35Z–08:40:16Z`)
- **Target statement:** Kyle Burke & Olivia C. George, *"A PSPACE-complete Graph Nim"*, `arXiv:1101.1507v3` (`2014-10-07`) / *Games of No Chance 5* (MSRI Publ. 70, pp. 259–269; online May 29, 2025, `1009.pdf`), **Section 6 Open Problem 6.4** (p. 266, `open:equivalentPositionHardness` in `graphNim.tex` L300–305; plus partial **Open Problem 6.5**).
  - **Verbatim `GONC5` p. 266:** *"Open Problem 6.4. Is `NEIGHBORING-R` `PSPACE`-hard if `R` includes any positions equivalent to `*` and `*2`? (Note that Open Problem 6.4 is a stronger statement than shown here because equivalent does not necessarily mean identical.)"* / *"Open Problem 6.5. For which other computationally easy rulesets `R` is `NEIGHBORING-R` hard?"*
  - **Note for `RESULTS.md`:** Update `GONC5` numbering from `p. 265, OP4/OP5` to exact **`p. 266, Open Problem 6.4`** (and partial **Open Problem 6.5**)!
- **Verdict:** **PASS** — 0 prior proofs, claims, or formalizations found. (Ready for Gate 5; fix tiny `AUDIT.md` `M1` lemma labels/links in `TARGET.md`.)

## Extra `AUDIT.md` §3 Checks & Freshness

1. **`GONC5` published PDF (`https://library.slmath.org/books/Book70/files/1009.pdf`, `23,476` extracted chars):**
   - Downloaded and verified verbatim p. 265–267: retains `Open Problem 6.4` and `Open Problem 6.5` verbatim on p. 266 (and `Open Problem 6.6` partizan games remains excluded/open).
2. **`arXiv` API (429 cleared!) & Burke 2015–2026 papers:**
   - `id_list=1101.1507` → `1101.1507v3` (`2014-10-07`, latest).
   - `all:"1101.1507"` → `0` citing preprints.
   - `all:"Neighboring-R" OR all:"Neighboring Nim"` → only `1101.1507v3` (+ unrelated physics/graph hits).
   - `au:Burke AND all:Nim AND all:PSPACE` → `4` papers (`1101.1507v3`, `2011.03704v1` quantum games, `2106.02114v1` Undirected Geography Grundy values, `2109.05622v2` homomorphic Sprague–Grundy) — none resolving `Open Problem 6.4` or `Neighboring-R`.
3. **OpenCitations v2:**
   - `doi:10.48550/arXiv.1101.1507` → `0`.
   - `doi:10.1016/j.tcs.2015.06.034` (Renault–Schmidt 2015) → `2` unrelated citers (`10.1214/16-aap1190`, `10.1109/focs52979.2021.00119`).
4. **Live `gh search code` & `cslib-community/cslib-frontier` (`07:00Z` snapshot + live):**
   - `gh search code`: `"1101.1507"` (`[]`), `"Neighboring Nim"` (`[]`), `"Neighboring-R"` (`[]`), `--repo cslib-community/cslib-frontier "Neighboring Nim"` (`[]`).
   - Snapshot: `0` hits for `neighboringnim`, `graphnim`, `burke`, `nimber`, `spraguegrundy`.
5. **Local, live portals, `hexagonmath`, Google Search:**
   - `novelty_grep.py` (`1101.1507`, `Neighboring Nim`, `Neighboring-R`, `equivalentPositionHardness` across `946` files) → `0` hits.
   - `hexagonmath` `works.json`: `0` hits.
   - `isitsolved.com`: `1101.1507` → `{}` (re-verified `#1048`).
   - `lefttosolve.com`: `0` exact hits.
   - Google Search (`4` targeted queries): `0` prior resolutions.

## Coverage Gaps / Scope Note

- OpenAlex IP daily budget exhausted (resets `12:13 UTC`) and Semantic Scholar HTTP 429.
- Disclose scope in `RESULTS.md`: `OP6.4` answered **YES** for all short, option-closed impartial rulesets containing any `T` with `nimber(T) ≥ 2`; `Prop. 2` puts all impartial chain rulesets in `P` (partial `OP6.5`). Excludes partizan/non-short rulesets, forbidden-`x'=x` loopless variant, and non-chain `nimber ≤ 1`. Not peer-reviewed or Lean-formalized.
