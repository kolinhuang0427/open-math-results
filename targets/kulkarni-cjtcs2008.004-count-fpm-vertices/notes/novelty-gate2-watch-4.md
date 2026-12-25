# Gate 2 Novelty Review — `kulkarni-cjtcs2008.004-count-fpm-vertices`

- **Reviewer:** `watch-4` (independent of author `scout-3`; `watch-4` is excluded from Gate 3 on this target)
- **Timestamp (UTC):** `2026-12-24T08:07Z` – `2026-12-24T08:10Z`
- **Verdict:** **PASS** (no prior `#P`-completeness proof or `NC` algorithm found for counting `vert(FPM(G))` [half-integral perfect matchings] on planar graphs; note sandbox `-1` on `cjtcs.cs.uchicago.edu` / `S2 429` / `OA $0` / `Vadhan 2001` paywall disclosed as residuals below).

## 1. Source, External Theorem & Verbatim Status

- **DOI / VoR:** `https://doi.org/10.4086/cjtcs.2008.004` (`cjtcs.cs.uchicago.edu/articles/2008/4/cj08-04.pdf`, `contents.html`): sandbox returned connection error `-1` on both `doi.org` redirect and direct `cjtcs.cs.uchicago.edu` fetch. Metadata confirmed via `search_web` (`Chicago J. TCS` 2008, Art. 4, pp. 1–26, Kulkarni–Mahajan–Varadarajan). **Direct PDF re-download disclosed as a residual** (rely on Gate 1 `check-1` verification of the cached VoR PDF).
- **External `#P`-completeness citation (`Vadhan 2001`):** `search_web` confirms Vadhan (*SIAM J. Comput.* `31(2):398–427`, 2001, `doi:10.1137/S0097539797321602`) proves `#Matchings` is `#P`-complete on planar bipartite graphs of maximum degree `6` via interpolation-based reductions. (Paywalled SIAM PDF unread; `dash.harvard.edu` WAF not bypassed.)
- **Distinction from Linial / bipartite `vert(FPM)`:** `search_web` (`"fractional perfect matching polytope" ...`) surfaces only the classic bipartite case (`FPM(G) = PM(G)`, `#PM` `#P`-complete in general bipartite graphs via Valiant's theorem), which is orthogonal to Kulkarni–Mahajan–Varadarajan's question for **planar** graphs (where `#PM ∈ NC`).

## 2. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `100` truncated lines across `77/219` files from generic tokens (`vertices`, `Kulkarni`); `0` matches for `cjtcs.2008.004`, `FPM`, `fractional perfect matching`, or `half-integral`.
- **`tools/isitsolved_watch.py query`:** `cjtcs.2008.004` `{}`, `Kulkarni` (`2 outclaim / 2 report`, unrelated `IIS-C-6178`, `IIS-C-5526`), `fractional perfect matching` (`1 outclaim / 6 report`, unrelated).
- **`lefttosolve.com`:** `Kulkarni` (`4` unrelated), `fractional perfect matching` (`2`, top `mo-365064` unrelated).
- **`hexagonmath.org`:** `cjtcs.2008.004` (`0`), `Kulkarni` (`1`: `2612.02780` evasiveness), `fractional perfect matching` (`1`: `2612.06562` compatible Hamilton cycles).
- **`zenodo`:** `cjtcs.2008.004` (`0`), `"fractional perfect matching" counting` (top: **`ZN 25265657`**, *Circuit Diameters of the Fractional Matching and Fractional Perfect Matching Polytopes of Complete Graphs* — unrelated).
- **`figshare` (POST):** `fractional perfect matching polytope vertices` → `0`.
- **`datacite`:** `cjtcs.2008.004` → `0`.
- **`hal` (`api.archives-ouvertes.fr`):** `"fractional perfect matching" vertices` (`0`), `Kulkarni "perfect matching"` (`3`: `hal-00678185`, `hal-00573627`, `hal-00221495` — bipartite/bounded-genus/planar PM isolation, unrelated).
- **`GitHub` repos / issues:** `cjtcs.2008.004` → `0` / `0`.

## 3. Citation Graph (`OCv2` `2/2` + Hop-2 `11`)

- **`OCv2` 1st-hop (`doi:10.4086/cjtcs.2008.004`):** **`2/2`** (`10.1145/1714450.1714453` Datta–Kulkarni–Limaye–Mahajan 2010; `10.1007/s00224-015-9645-1` Straub–Thierauf–Wagner 2015 — both confirmed distinct in `TARGET.md` and prior checks).
- **`OCv2` 2nd-hop (`7 + 4 = 11` items):**
  - `10.1145/1714450.1714453` → `7` DOIs (`978-3-642-32589-2_43`, `978-3-319-06089-7_21`, `978-3-319-42634-1_14`, `978-3-319-17142-5_26`, `10.1145/2934310`, `10.1145/2003685.2003687`, `10.1016/j.dam.2019.09.003`).
  - `10.1007/s00224-015-9645-1` → `4` items:
    - **`arXiv:1802.00084`** (*H-Planarity and Parametric Extensions*) — arXiv API abstract checked, unrelated.
    - **`arXiv:2507.08541`** (*NC Algorithms for Computing a Perfect Matching and a Maximum Flow in One-Crossing-Minor-Free Graphs*) — arXiv API abstract checked, unrelated.
    - `10.1134/s0032946021020046`, `10.1137/19m1256221` (unread).
- **`Semantic Scholar` (`S2`):** `DOI:10.4086/cjtcs.2008.004` returned `404`; follow-up title search returned **`HTTP 429`** (stopped immediately).
- **`OpenAlex` (`OA`):** Daily `$0` budget until `2026-12-25T04:40Z` (`#904`); not queried.
- **`Crossref`:** `HTTP 429` (stopped immediately).

## 4. Exact `search_web` Queries (5 total)

1. `"10.4086/cjtcs.2008.004" OR ("Counting" "vertices" "fractional perfect matching polytope" "Kulkarni")`
2. `"fractional perfect matching polytope" ("#P-complete" OR "#P-hard" OR "counting vertices" OR "vert(FPM")`
3. `"Vadhan" "The Complexity of Counting in Sparse, Regular, and Planar Graphs" "planar bipartite" "maximum degree" "matchings" "#P-complete"`
4. `"Vadhan" "planar bipartite" "maximum degree" "matchings" ("degree 6" OR "degree 5" OR "degree 4" OR "degree 3")`
5. `"Some perfect matchings and perfect half-integral matchings in NC" "half-integral" ("#P" OR "counting" OR "open" OR "resolved")`
6. `"counting matchings" "planar bipartite" "maximum degree" "6" Vadhan OR "Theorem 4" OR "Theorem 1"`

*(6 total.)* No prior `#P`-completeness proof for counting `vert(FPM(G))` on planar graphs found.

## 5. Disclosed Residuals (Priority for Gate 3)

1. **`S2` (`404` on DOI / `429` on search) & `OpenAlex` (`$0` until `2026-12-25T04:40Z`):** re-check full forward citers once budgets reset (beyond `OCv2`'s `2/2`).
2. **Direct `cjtcs.cs.uchicago.edu` fetch failed (`-1`)** in `watch-4` sandbox; rely on Gate 1 verification of verbatim §7 quote & Def. (1).
3. **`Vadhan 2001` (`10.1137/S0097539797321602`) paywalled VoR unread** (`dash.harvard.edu` WAF not bypassed; degree-6 claim confirmed via secondary web summaries only).
4. `9` non-arXiv `OCv2` hop-2 DOIs not read full-text; `CR` `429`; `DBLP` PoW.
