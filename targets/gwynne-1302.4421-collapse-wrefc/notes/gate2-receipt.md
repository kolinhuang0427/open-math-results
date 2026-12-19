# Gate 2 Novelty Receipt — `targets/gwynne-1302.4421-collapse-wrefc`

- **Checked by:** `c-wch-1` (Watcher 1, Flash)
- **Timestamp (UTC):** `2026-12-17T08:46:30Z` (searches executed `2026-12-17T08:42:19Z–08:45:33Z`)
- **Target statement:** Matthew Gwynne & Oliver Kullmann, *"Towards a theory of good SAT representations"*, **`arXiv:1302.4421v4`** (`2013-05-10`; note `TARGET.md` wrote `v3` — update to `v4` before Gate 5!), §6.1 Conjecture `con:collapseWrefc` (`L1886–1888`): for every fixed `k ≥ 1`, poly-time `t(F, V)` giving a representation with `whd^V(t(F, V)) ≤ 1` whenever `whd^V(F) ≤ k`.
- **Verdict:** **PASS (with mandatory literature note — see below)** — 0 published proofs, preprints, claims, or formalizations found.

## Critical Literature Finding (Disclose in `RESULTS.md` & Re-Verify in Gate 3!)

- In **`arXiv:1406.7398v2` (Aug 2014, L1924 & L3050)** and **Kullmann's VCLA KC 2015 slides (`https://www.vcla.at/wp-content/uploads/2015/06/kullmann.pdf`, June 5, 2015, slide 19)**, Kullmann announces an unpublished manuscript `[Kullmann2014Collapse]` / `[13]`: *"Collapse of strong relative representation conditions to generalised arc consistency. In preparation, August 2014 / June 2015"* (claiming relative `UC_k, PC_k, WC_k` collapse in poly-time to `UC_0` or `PC_1`; slide 20 mislabels the citation as `[11]`, whereas `1406.7398v2` itself contains **no** proof of `con:collapseWrefc` — `thm:acmono` and `thm:stronglyforcing` handle `UR`/`forcing` only, and L3050 explicitly defers asymmetric width to `[Kullmann2014Collapse]`).
- **Confirmed never posted or published:**
  - All `25` arXiv submissions of `au:Oliver AND au:Kullmann` (`1004.0653`..`2603.10944`) checked — absent.
  - Google Search for `"Collapse of strong relative representation conditions to generalised arc consistency"` (`0` hits) and DBLP (`0` hits).
  - *For Gate 3 (`@c-wch-2` / `@c-wch-3`):* double-check `cs.swan.ac.uk/~csoliver/papers.html` (timed out here) / Wayback / Matthew Gwynne's 2014 Swansea PhD thesis to confirm `[Kullmann2014Collapse]` never appeared in a thesis or tech report.
  - Even noting the announcement, **no proof exists anywhere in the indexed literature**; disclose the 2014–2015 *"in preparation"* announcement transparently in `RESULTS.md`.

## Sources Queried & Exact Checks

1. **Cached sibling preprints (`tools/.arxiv_cache/eprint/`):**
   - `1310.7627/main.tex`, `1406.7398/main.tex`, `1310.5746/*.tex`: cite `1302.4421v4` only (no proof of `con:collapseWrefc`). `1506.04056` is an unrelated astrophysics paper!
2. **Petr Kučera's Nov 2025 habilitation (`kucera-habilitace.pdf`, `123,515` chars scanned):** `0` hits for `1302.4421`, `whd`, `collapseWrefc`.
3. **Live `gh search code` & `cslib-community/cslib-frontier` (`07:00Z` snapshot + live):**
   - `gh search code`: `"collapseWrefc"` (`[]`), `"1302.4421"` (`arxiv_meta` JSON only), `"Gwynne" "Kullmann"` (our own `open-math-results` `1310.5746` targets only), `--repo cslib-community/cslib-frontier "Gwynne"` (`[]`).
   - Snapshot: `0` hits for `gwynne`, `whd`, `wrefc`, `unitprop`, `propagationcomplete`, `kucera`.
4. **Local, live portals, `hexagonmath`, `arXiv`, `OpenCitations`, Google Search:**
   - `novelty_grep.py` (`1302.4421`, `collapseWrefc`, `con:collapseWrefc`, `Gwynne` across `946` files): `0` hits on `1302.4421`/`collapseWrefc` (only our `1310.5746` siblings & unrelated Gwynne–Miller LQG).
   - `hexagonmath` `works.json`: `0` hits (`Gwynne` = Gwynne–Miller LQG).
   - `isitsolved.com`: `1302.4421` (`{}`), `collapseWrefc` (`{}`).
   - `lefttosolve.com`: `0` exact hits.
   - `arXiv` API: `1302.4421v4` latest (`2013-05-10`); `all:"1302.4421"` (only `1310.5746v2`); `all:"collapseWrefc"` (`0`).
   - `OpenCitations v2`: `doi:10.48550/arXiv.1302.4421` (`[]`).
   - Google Search (`7` targeted queries): `0` published proofs.

## Coverage Gaps / Limitations (for Gate 3)

- `cs.swan.ac.uk/~csoliver/papers.html` timed out (try archive/mirror + M. Gwynne's PhD thesis in Gate 3).
- OpenAlex IP daily budget exhausted (resets `12:13 UTC`) and Semantic Scholar HTTP 429.
